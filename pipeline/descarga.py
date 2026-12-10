"""OHLCV ajustado y VIX, con caché identificada por corte y sin backfill."""
from datetime import datetime, timedelta, timezone
import json
import time
import numpy as np
import pandas as pd
import yfinance as yf
from .descarga_cierres import ROOT, CACHE, FUENTE, corte_cerrado


def descargar(corte=None, cache=True):
    cal, ultimo = corte_cerrado(datetime.now(timezone.utc))
    corte = corte or ultimo
    if corte > ultimo or not cal.is_session(corte):
        raise ValueError('Corte no cerrado')
    universo = json.loads((ROOT/'data/01_universo_tickers.json').read_text())
    tickers = [a['ticker'] for a in universo]
    CACHE.mkdir(exist_ok=True)
    yf.set_tz_cache_location(str(CACHE/'yfinance'))
    sesiones = cal.sessions_in_range('2010-01-04', corte).tz_localize(None)
    datos, rellenos = {}, {}
    for ticker in tickers + ['^VIX']:
        archivo = CACHE/f'ohlcv-{ticker.replace("^", "")}-{corte}.json'
        if cache and archivo.exists():
            raw = json.loads(archivo.read_text())
        else:
            for intento in range(4):
                try:
                    frame = yf.Ticker(ticker).history(start='2010-01-01', end=(datetime.fromisoformat(corte)+timedelta(days=1)).date().isoformat(), auto_adjust=True, actions=False, repair=False, keepna=True, timeout=30)
                    if frame.empty: raise ValueError('Respuesta vacía')
                    frame.index = pd.to_datetime(frame.index.date)
                    frame = frame.loc[:corte, ['Open','High','Low','Close','Volume']]
                    frame.columns = ['o','h','l','c','v']
                    raw = {'ticker':ticker, 'descargado_en':datetime.now(timezone.utc).isoformat(), 'fuente':FUENTE, 'fechas':frame.index.strftime('%Y-%m-%d').tolist(), **{k:[None if pd.isna(v) else float(v) for v in frame[k]] for k in frame}}
                    archivo.write_text(json.dumps(raw, allow_nan=False),encoding='utf-8')
                    break
                except Exception:
                    if intento == 3: raise
                    time.sleep([30,60,120][intento])
        frame = pd.DataFrame({k:raw[k] for k in ['o','h','l','c','v']}, index=pd.to_datetime(raw['fechas']))
        frame = frame.reindex(sesiones).loc[frame.index.min():]
        missing = frame.isna().any(axis=1)
        if missing.iloc[-1] or missing.groupby((~missing).cumsum()).sum().max()>2:
            raise ValueError(f'{ticker}: hueco no permitido')
        rellenos[ticker] = frame.index[missing].strftime('%Y-%m-%d').tolist()
        frame = frame.ffill(limit=2)
        if not np.isfinite(frame.to_numpy()).all() or (frame[['o','h','l','c']]<=0).any().any() or (frame.v<0).any():
            raise ValueError(f'{ticker}: OHLCV inválido')
        # TG15 Grupo D: Yahoo a veces publica una barra con el máximo por debajo de la apertura o el cierre (o el mínimo
        # por encima). Si el desfase es pequeño (< 2 % del cierre) se corrige ajustando h y l, y se registra; si es
        # mayor, se rechaza como antes.
        maximo, minimo = frame[['o','l','c']].max(axis=1), frame[['o','h','c']].min(axis=1)
        malas = (frame.h < maximo-1e-5) | (frame.l > minimo+1e-5)
        if malas.any():
            desfase = (np.maximum(maximo-frame.h, frame.l-minimo)/frame.c)[malas]
            if (desfase > 0.02).any():
                raise ValueError(f'{ticker}: OHLC incoherente')
            frame.loc[malas,'h'] = np.maximum(frame.h, maximo)[malas]
            frame.loc[malas,'l'] = np.minimum(frame.l, frame[['o','h','c']].min(axis=1))[malas]
            print(f'Corrección OHLC {ticker}: {int(malas.sum())} sesiones ajustadas ({", ".join(frame.index[malas].strftime("%Y-%m-%d"))})',flush=True)
        datos[ticker] = frame
        print(f'Descarga {ticker}: {len(frame)} sesiones hasta {corte}',flush=True)
    desde = max(d.index.min() for d in datos.values())
    panel = pd.DataFrame({t:datos[t].c.loc[desde:corte] for t in tickers})
    return universo, datos, panel, rellenos

if __name__ == '__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('--corte'); a=p.parse_args()
    descargar(a.corte)
