"""TG15 Grupo D · Tema 10: series de tiempo (ARIMA sobre el logaritmo del precio) para los 10 activos del grupo.

Pronóstico a 30 sesiones con banda del 80 %. Referencia ingenua: la persistencia (el último precio se repite).
Evaluación honesta con origen móvil: 4 orígenes en el último medio año, cada uno pronostica 30 sesiones con lo que se
sabía ese día; se compara el error absoluto medio relativo (MAE %) con el de la persistencia en las mismas sesiones.
Además compara con la regresión del Tema 12 (archivo 06), que ya trae su mejora frente a la persistencia."""
import warnings

import numpy as np
from statsmodels.tsa.arima.model import ARIMA

from . import ACTIVOS_GRUPO, AVISO, SEMILLA
from .comun import r

HORIZONTE = 30
HISTORIA = 756          # tres años de sesiones para ajustar
ORIGENES = [30, 60, 90, 120]  # sesiones antes del corte en que se hace cada pronóstico de prueba
ORDENES = [(p, 1, q) for p in range(3) for q in range(3)]
ALFA = 0.2              # banda del 80 %


def ajustar(y, orden):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return ARIMA(y, order=orden, trend="t" if orden[1] == 1 else "c").fit()


def elegir_orden(y):
    mejor, aic = (0, 1, 0), np.inf
    for o in ORDENES:
        try:
            m = ajustar(y, o)
            if m.aic < aic:
                mejor, aic = o, m.aic
        except Exception:
            continue
    return mejor, aic


def generar(ctx):
    np.random.seed(SEMILLA)
    panel = ctx["panel"]
    c06 = ctx["salida"]["06"]
    fechas_futuras = c06["fechas_pronostico"][:HORIZONTE]
    activos = []
    for t in ACTIVOS_GRUPO:
        precios = panel[t].dropna()
        logp = np.log(precios.to_numpy())
        # Orden elegido por AIC con datos ANTERIORES al primer origen de prueba (sin mirar la prueba)
        ultimo_origen = max(ORIGENES)
        orden, aic = elegir_orden(logp[-HISTORIA - ultimo_origen:-ultimo_origen])

        errores_mod, errores_per, cobertura = [], [], []
        for o in ORIGENES:
            entreno = logp[-HISTORIA - o:-o]
            real = precios.to_numpy()[-o:][:HORIZONTE]
            m = ajustar(entreno, orden)
            f = m.get_forecast(HORIZONTE)
            pred = np.exp(f.predicted_mean[:len(real)])
            banda = np.exp(f.conf_int(alpha=ALFA)[:len(real)])
            base = np.exp(entreno[-1])
            errores_mod.append(np.mean(np.abs(pred - real) / real))
            errores_per.append(np.mean(np.abs(base - real) / real))
            cobertura.append(np.mean((real >= banda[:, 0]) & (real <= banda[:, 1])))
        mae_mod, mae_per = 100 * float(np.mean(errores_mod)), 100 * float(np.mean(errores_per))

        final = ajustar(logp[-HISTORIA:], orden)
        f = final.get_forecast(HORIZONTE)
        banda = np.exp(f.conf_int(alpha=ALFA))
        hist = precios.iloc[-120:]
        activos.append({
            "ticker": t, "orden": list(orden), "aic": r(aic, 2),
            "historia": {"fechas": [str(d.date()) for d in hist.index], "precios": [r(v, 4) for v in hist]},
            "pronostico": [r(v, 4) for v in np.exp(f.predicted_mean)],
            "banda_inf": [r(v, 4) for v in banda[:, 0]], "banda_sup": [r(v, 4) for v in banda[:, 1]],
            "persistencia": r(float(precios.iloc[-1]), 4),
            "mae_pct_modelo": r(mae_mod, 3), "mae_pct_persistencia": r(mae_per, 3),
            "mejora_vs_persistencia_pct": r(100 * (mae_per - mae_mod) / mae_per, 2) if mae_per else None,
            "cobertura_banda_pct": r(100 * float(np.mean(cobertura)), 1),
            "supera_persistencia": bool(mae_mod < mae_per),
        })

    # Tema 12 (ya existe en el sistema): se compara, no se duplica
    t12 = [{"modelo": m["modelo"], "familia": m["familia"], "mejora_vs_persistencia_pct": r(m["mejora_vs_persistencia_pct"], 3),
            "r2_retornos_30d": r(m["r2_retornos_30d"], 4)} for m in c06["modelos"]]
    return {
        "metodo": {"modelo": "ARIMA(p, 1, q) con tendencia sobre log(precio)", "seleccion": "mínimo AIC entre p, q de 0 a 2",
                   "historia_sesiones": HISTORIA, "horizonte": HORIZONTE, "banda": "80 %",
                   "evaluacion": "origen móvil: 4 pronósticos de 30 sesiones hechos 30, 60, 90 y 120 sesiones antes del corte",
                   "metrica": "error absoluto medio relativo (MAE %) frente a la persistencia en las mismas sesiones",
                   "semilla": SEMILLA},
        "fechas_pronostico": fechas_futuras,
        "activos": activos,
        "resumen": {"activos": len(activos), "superan_persistencia": sum(a["supera_persistencia"] for a in activos),
                    "mejora_media_pct": r(float(np.mean([a["mejora_vs_persistencia_pct"] for a in activos])), 2)},
        "comparacion_t12": {"fuente": "06_regresores_precio_30d.json", "modelos": t12,
                            "superan_persistencia": sum((m["mejora_vs_persistencia_pct"] or 0) > 0 for m in t12),
                            "total": len(t12)},
        "referencia": {"nombre": "Persistencia (el último precio se repite 30 sesiones)"},
        "aviso": AVISO,
    }
