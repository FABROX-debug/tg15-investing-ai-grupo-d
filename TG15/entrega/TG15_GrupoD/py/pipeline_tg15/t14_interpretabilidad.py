"""TG15 Grupo D · Tema 14: interpretabilidad y semáforo de monitoreo (y comparación del Tema 13 con la tasa base).

1) Se entrena un bosque aleatorio SUBE/BAJA a 30 sesiones con las MISMAS variables y la MISMA partición temporal del
   sistema (pipeline/variables.py: entrenamiento, embargo de 30 sesiones y prueba de 252 sesiones).
2) Explicación del modelo: importancia propia del bosque (reducción media de impureza).
   Referencia ingenua: importancia por permutación en la prueba (cuánto cae el AUC al barajar cada variable).
   Si los dos rankings coinciden (Spearman alto), la explicación del modelo es confiable.
3) Semáforo de monitoreo: deriva de cada variable entre el entrenamiento y las últimas 60 sesiones (PSI).
4) Tema 13 (ya existe en el sistema): exactitud de cada clasificador frente a la tasa base y AUC frente a 0,5."""
import numpy as np
from scipy.stats import spearmanr
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import roc_auc_score

from . import AVISO, SEMILLA
from .comun import r
from ..variables import construir, filas, indices

RECIENTES = 60
UMBRAL_VIGILAR, UMBRAL_REVISAR = 0.10, 0.25  # umbrales habituales del PSI
MAX_FILAS = 20000


def psi(base, actual, cortes=10):
    q = np.unique(np.quantile(base, np.linspace(0, 1, cortes + 1)))
    if len(q) < 3:
        return 0.0
    b = np.histogram(np.clip(base, q[0], q[-1]), q)[0] / len(base)
    a = np.histogram(np.clip(actual, q[0], q[-1]), q)[0] / len(actual)
    b, a = np.clip(b, 1e-4, None), np.clip(a, 1e-4, None)
    return float(np.sum((a - b) * np.log(a / b)))


def generar(ctx):
    x, y, nombres = construir(ctx["universo"], ctx["datos"], ctx["panel"])
    entreno, prueba, dias, actual = indices(x, y)
    fe, fp = filas(entreno, x.shape[1]), filas(prueba, x.shape[1])
    rng = np.random.default_rng(SEMILLA)
    if len(fe) > MAX_FILAS:
        fe = fe[np.sort(rng.choice(len(fe), MAX_FILAS, replace=False))]
    xe, ye = x[fe[:, 0], fe[:, 1]], (y[fe[:, 0], fe[:, 1], -1] > 0).astype(int)
    xp, yp = x[fp[:, 0], fp[:, 1]], (y[fp[:, 0], fp[:, 1], -1] > 0).astype(int)

    modelo = RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=50, n_jobs=-1, random_state=SEMILLA)
    modelo.fit(xe, ye)
    auc = float(roc_auc_score(yp, modelo.predict_proba(xp)[:, 1]))
    propia = modelo.feature_importances_
    perm = permutation_importance(modelo, xp, yp, scoring="roc_auc", n_repeats=5, random_state=SEMILLA, n_jobs=1)
    rho = float(spearmanr(propia, perm.importances_mean).statistic)
    orden_p = list(np.argsort(-propia)); orden_m = list(np.argsort(-perm.importances_mean))
    top_p, top_m = [nombres[i] for i in orden_p[:5]], [nombres[i] for i in orden_m[:5]]

    # Semáforo: entrenamiento frente a las últimas RECIENTES sesiones de todos los activos
    recientes = np.arange(x.shape[0] - RECIENTES, x.shape[0])
    fr = filas(recientes, x.shape[1])
    xr = x[fr[:, 0], fr[:, 1]]
    semaforo = []
    for j, n in enumerate(nombres):
        if n.startswith("grupo_"):
            continue  # indicadoras fijas del grupo: no derivan
        base, act = xe[:, j], xr[:, j]
        base, act = base[np.isfinite(base)], act[np.isfinite(act)]
        v = psi(base, act)
        estado = "revisar" if v >= UMBRAL_REVISAR else "vigilar" if v >= UMBRAL_VIGILAR else "estable"
        semaforo.append({"variable": n, "psi": r(v), "estado": estado})
    conteo = {e: sum(s["estado"] == e for s in semaforo) for e in ["estable", "vigilar", "revisar"]}
    general = "revisar" if conteo["revisar"] >= 3 else "vigilar" if conteo["revisar"] + conteo["vigilar"] >= 3 else "estable"

    # Tema 13: clasificadores del sistema frente a la tasa base (archivo 05)
    c05 = ctx["salida"]["05"]
    tb = float(c05["tasa_base_sube"])
    t13 = [{"modelo": m["modelo"], "familia": m["familia"], "exactitud": r(m["exactitud"]), "auc": r(m["auc"]),
            "supera_tasa_base": bool(m["exactitud"] > max(tb, 1 - tb)), "auc_sobre_azar": bool(m["auc"] > 0.5)}
           for m in c05["modelos"]]
    fechas = ctx["panel"].index
    return {
        "modelo": {"tipo": "Bosque aleatorio (200 árboles, profundidad 8)", "objetivo": "SUBE si el precio a 30 sesiones es mayor",
                   "entrenamiento": [str(fechas[entreno[0]].date()), str(fechas[entreno[-1]].date())],
                   "prueba": [str(fechas[prueba[0]].date()), str(fechas[prueba[-1]].date())],
                   "filas_entrenamiento": int(len(fe)), "filas_prueba": int(len(fp)), "auc_prueba": r(auc),
                   "semilla": SEMILLA},
        "importancias": [{"variable": nombres[i], "propia": r(propia[i], 5), "permutacion": r(perm.importances_mean[i], 5),
                          "permutacion_de": r(perm.importances_std[i], 5)} for i in orden_p],
        "comparacion": {"spearman": r(rho), "top5_modelo": top_p, "top5_permutacion": top_m,
                        "coinciden_top5": len(set(top_p) & set(top_m)),
                        "supera": bool(rho >= 0.5),
                        "criterio": "la explicación del modelo es confiable si su ranking se parece al de la permutación (Spearman de al menos 0,5)"},
        "semaforo": {"variables": semaforo, "conteo": conteo, "general": general,
                     "umbrales": {"vigilar": UMBRAL_VIGILAR, "revisar": UMBRAL_REVISAR}, "sesiones_recientes": RECIENTES,
                     "metrica": "PSI (índice de estabilidad poblacional) entre entrenamiento y las últimas sesiones"},
        "referencia": {"nombre": "Importancia por permutación"},
        "t13": {"fuente": "05_clasificadores_binarios.json", "tasa_base_sube": r(tb), "modelos": t13,
                "superan_tasa_base": sum(m["supera_tasa_base"] for m in t13), "auc_sobre_azar": sum(m["auc_sobre_azar"] for m in t13),
                "total": len(t13)},
        "aviso": AVISO,
    }
