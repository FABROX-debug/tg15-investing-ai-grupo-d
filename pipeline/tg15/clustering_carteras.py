"""TG15 Grupo D · Misión 4: clustering de carteras (exportador de 13_clustering_carteras.json).

Mismo método que la Guía 5 y que js/lib/clustering_core.js (que calcula en el navegador): distancia sqrt(0,5 (1 - rho))
sobre 04_matriz_correlacion_covarianza.json, enlace promedio, corte por distancia y seis métricas, más la métrica del
grupo: peso de los 2 mayores grupos. Carteras: las 3 de niveles de riesgo (08), Markowitz de máximo Sharpe entre las
elegibles (07) y la quinta cartera del grupo: pesos iguales sobre los 26 activos.
La prueba tests/unit/clustering_carteras.test.mjs verifica que el JavaScript reproduce estas cifras."""
import numpy as np
from scipy.cluster.hierarchy import cophenet, fcluster, linkage
from scipy.spatial.distance import squareform
from sklearn.metrics import silhouette_score

from . import AVISO
from .comun import r

CORTE = 0.5
CORTES = [0.3, 0.5, 0.7]
QUINTA = "Pesos iguales (26 activos)"


def carteras_sistema(c07, c08, tickers):
    out = {}
    for nv in c08["niveles"]:
        out[nv["nivel"]] = {a["ticker"]: a["peso_pct"] / 100 for a in nv["detalle_activos"]}
    mk = max(c07["markowitz_elegibles"], key=lambda x: x["sharpe"])
    out["Markowitz (máx. Sharpe)"] = {k: v for k, v in mk["pesos"].items() if v > 1e-6}
    out[QUINTA] = {t: 1 / len(tickers) for t in tickers}
    return {k: normalizar(w) for k, w in out.items()}


def normalizar(w):
    w = {k: v for k, v in w.items() if v > 1e-9}
    s = sum(w.values())
    return {k: v / s for k, v in w.items()}


def reporte(c04, pesos, corte):
    pos = {t: i for i, t in enumerate(c04["tickers"])}
    tick = [t for t in pesos if t in pos]
    w = np.array([pesos[t] for t in tick]); w = w / w.sum()
    idx = [pos[t] for t in tick]
    R = np.array(c04["correlacion"])[np.ix_(idx, idx)]
    S = np.array(c04["covarianza_anual"])[np.ix_(idx, idx)]
    n = len(tick)
    D = np.sqrt(np.clip(0.5 * (1 - R), 0, None)); np.fill_diagonal(D, 0)
    Z = linkage(squareform(D, checks=False), method="average")
    etiquetas = fcluster(Z, corte, criterion="distance")
    k = len(set(etiquetas))
    pg = np.array([w[etiquetas == g].sum() for g in sorted(set(etiquetas))])
    sig = np.sqrt(np.diag(S)); sigma_p = float(np.sqrt(w @ S @ w))
    W2 = np.outer(w, w); np.fill_diagonal(W2, 0)
    sil = float(silhouette_score(D, etiquetas, metric="precomputed")) if 1 < k < n else None
    grupos = [[tick[i] for i in range(n) if etiquetas[i] == g] for g in sorted(set(etiquetas))]
    return {
        "activos": n, "grupos": k, "enc": float(1 / np.sum(pg ** 2)), "peso_mayor_grupo": float(pg.max()),
        "peso_2_mayores_grupos": float(np.sort(pg)[::-1][:2].sum()), "razon_diversificacion": float(w @ sig / sigma_p),
        "correlacion_media_ponderada": float((W2 * R).sum() / W2.sum()), "cofenetica": float(cophenet(Z, squareform(D, checks=False))[0]),
        "silueta": sil, "volatilidad_anual_pct": 100 * sigma_p, "composicion_grupos": grupos,
    }


def redondear(m):
    return {k: (r(v, 6) if isinstance(v, float) else v) for k, v in m.items()}


def generar(ctx):
    s = ctx["salida"]
    c04 = s["04"]
    cart = carteras_sistema(s["07"], s["08"], c04["tickers"])
    resultado = []
    for nombre, pesos in cart.items():
        principal = reporte(c04, pesos, CORTE)
        sens = {str(c): redondear({k: v for k, v in reporte(c04, pesos, c).items() if k in ("grupos", "enc", "peso_mayor_grupo", "peso_2_mayores_grupos", "silueta")})
                for c in CORTES}
        resultado.append({"nombre": nombre, "quinta_del_grupo": nombre == QUINTA, "pesos": {k: r(v, 6) for k, v in pesos.items()},
                          "metricas": redondear(principal), "sensibilidad": sens})
    sistema = [c for c in resultado if not c["quinta_del_grupo"]]
    menos = min(sistema, key=lambda c: c["metricas"]["enc"])
    # Las dos carteras más parecidas: menor distancia L1 entre sus pesos
    pares = []
    for i in range(len(sistema)):
        for j in range(i + 1, len(sistema)):
            a, b = sistema[i]["pesos"], sistema[j]["pesos"]
            pares.append((sum(abs(a.get(t, 0) - b.get(t, 0)) for t in set(a) | set(b)) / 2, sistema[i]["nombre"], sistema[j]["nombre"]))
    pares.sort()
    return {
        "fuente": "04_matriz_correlacion_covarianza.json, 07_optimizador_markowitz_nsga.json y 08_portafolios_3_niveles_riesgo.json",
        "metodo": {"distancia": "sqrt(0,5 (1 - rho))", "enlace": "promedio", "corte_principal": CORTE, "cortes_sensibilidad": CORTES,
                   "umbrales_lectura": "Guía 5: ENC >= 3 buena, >= 2 moderada; mayor grupo > 50 % concentración; DR >= 1,5; "
                                       "correlación media < 0,3 baja, < 0,6 media; cofenética > 0,7; silueta > 0,25 estructura, > 0,1 débil"},
        "carteras": resultado,
        "resumen": {"menos_diversificada": menos["nombre"], "enc_menos_diversificada": menos["metricas"]["enc"],
                    "par_mas_parecido": [pares[0][1], pares[0][2]], "distancia_pesos_par": r(pares[0][0], 4)},
        "aviso": AVISO,
    }
