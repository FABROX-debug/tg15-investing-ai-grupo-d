"""Prueba local de los módulos TG15 sin correr todo el pipeline (sin descargar ni entrenar los 36 modelos).

Arma el contexto desde lo que ya está publicado en data_real/ (precios, 04, 05, 06, 07, 08, 10), corre los siete
módulos en una carpeta temporal y aplica el validador TG15.
Uso (desde la raíz del repo): python -m TG15.herramientas.probar_tg15  [--guardar]   (--guardar copia el resultado a TG15/salida_local/)"""
import json
import shutil
import sys
import tempfile
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from pipeline.tg15.orquestador import generar_todo  # noqa: E402
from tools.validar_tg15 import validar_tg15  # noqa: E402

NOMBRES = {p.name[:2]: p.name for p in (RAIZ / "data").glob("*.json")}


def leer(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def contexto(staging):
    dr = RAIZ / "data_real"
    universo = leer(dr / NOMBRES["01"])
    ch = leer(dr / "cierres_historicos.json")
    panel = pd.DataFrame(ch["cierres"], index=pd.to_datetime(ch["fechas"]))
    datos = {}
    for t in panel:
        p = leer(dr / "precios" / f"{t}.json")
        datos[t] = pd.DataFrame({k: p[k] for k in "ohlcv"}, index=pd.to_datetime(p["fechas"]))
    # El pipeline descarga también el VIX (variable de los modelos); en local se baja con yfinance
    try:
        import yfinance as yf
        v = yf.download("^VIX", start=str(panel.index[0].date()), auto_adjust=True, progress=False)
        v.columns = [c[0].lower()[0] for c in v.columns]
        datos["^VIX"] = v.rename(columns={"o": "o"})
    except Exception as ex:
        print("sin VIX:", ex)
    salida = {n: leer(dr / NOMBRES[n]) for n in ["04", "05", "06", "07", "08", "10"]}
    corte = leer(dr / "meta.json")["fecha_corte"]
    return {"universo": universo, "datos": datos, "panel": panel, "corte": corte, "salida": salida,
            "staging": staging, "salida_anterior": dr}


def escribir(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        staging = Path(tmp)
        tiempos = generar_todo(contexto(staging), escribir)
        ts = [a["ticker"] for a in leer(RAIZ / "data_real" / NOMBRES["01"])]
        print("validados:", validar_tg15(staging, ts), "archivos ·", tiempos)
        for p in sorted(staging.glob("*.json")):
            print(f"  {p.name}: {p.stat().st_size / 1024:.1f} KB")
        if "--guardar" in sys.argv:
            destino = RAIZ / "TG15" / "salida_local"
            shutil.rmtree(destino, ignore_errors=True)
            shutil.copytree(staging, destino)
            print("copiado a", destino)
