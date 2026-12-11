"""TG15 Grupo D · Tema 9: clustering jerárquico y K-medias de los 26 activos.

Referencia ingenua: la agrupación por sector. El modelo «la supera» si sus grupos separan mejor a los activos que se
mueven juntos, medido con la silueta sobre la MISMA distancia de correlación. Si los grupos coinciden con los sectores
(índice de Rand ajustado cercano a 1), el modelo no aporta información nueva."""
import numpy as np
from scipy.cluster.hierarchy import dendrogram, fcluster, linkage
from scipy.spatial.distance import squareform
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

from . import ACTIVOS_GRUPO, AVISO, SEMILLA
from .comun import distancia_correlacion, r, rendimientos

# Ward: con d = sqrt(2 (1 - rho)) la distancia es euclidiana entre rendimientos estandarizados, así que Ward es válido.
# (El enlace promedio encadena: deja un activo atípico solo y los otros 25 en un grupo.) Se exigen al menos 3 grupos.
METODO = "ward"
K_CANDIDATOS = range(3, 9)


def silueta(dist, etiquetas):
    if len(set(etiquetas)) < 2 or len(set(etiquetas)) >= len(etiquetas):
        return None
    return float(silhouette_score(dist, etiquetas, metric="precomputed"))


def generar(ctx):
    universo = ctx["universo"]
    ts = [a["ticker"] for a in universo]
    ret = rendimientos(ctx["panel"][ts])
    corr = ret.corr().to_numpy()
    dist = distancia_correlacion(corr)
    np.fill_diagonal(dist, 0.0)

    # Jerárquico (enlace promedio) sobre la distancia de correlación; K elegido por silueta
    Z = linkage(squareform(dist, checks=False), method=METODO)
    siluetas = {k: silueta(dist, fcluster(Z, k, criterion="maxclust")) for k in K_CANDIDATOS}
    k = max(siluetas, key=lambda x: siluetas[x] if siluetas[x] is not None else -1)
    jer = fcluster(Z, k, criterion="maxclust")
    altura_corte = float((Z[-k, 2] + Z[-k + 1, 2]) / 2)

    # K-medias sobre los rendimientos estandarizados (cada activo es un vector de sesiones), mismo K
    x = ((ret - ret.mean()) / ret.std(ddof=0)).T.to_numpy()
    km = KMeans(n_clusters=k, n_init=20, random_state=SEMILLA).fit(x).labels_ + 1

    # Referencias ingenuas: sector (la de la especificación) y grupo del sistema (4 grupos)
    sectores = [a["sector"] for a in universo]
    grupos = [a["grupo"] for a in universo]
    s_jer, s_km = silueta(dist, jer), silueta(dist, km)
    s_sector, s_grupo = silueta(dist, sectores), silueta(dist, grupos)

    d = dendrogram(Z, labels=ts, no_plot=True)
    return {
        "metodo": {"distancia": "sqrt(2*(1-rho)) sobre rendimientos logarítmicos diarios", "sesiones": int(len(ret)),
                   "desde": str(ret.index[0].date()), "hasta": str(ret.index[-1].date()), "enlace": METODO,
                   "k_elegido": int(k), "criterio_k": "máxima silueta entre 3 y 8 grupos", "semilla": SEMILLA},
        "siluetas_por_k": {str(kk): r(v) for kk, v in siluetas.items()},
        "activos": [{"ticker": t, "sector": sectores[i], "grupo_sistema": grupos[i], "grupo_jerarquico": int(jer[i]),
                     "grupo_kmedias": int(km[i]), "del_grupo_d": t in ACTIVOS_GRUPO} for i, t in enumerate(ts)],
        "dendrograma": {"hojas": d["ivl"], "icoord": [[r(v, 2) for v in fila] for fila in d["icoord"]],
                        "dcoord": [[r(v, 4) for v in fila] for fila in d["dcoord"]], "altura_corte": r(altura_corte)},
        "metricas": {
            "silueta_jerarquico": r(s_jer), "silueta_kmedias": r(s_km),
            "ari_jerarquico_vs_kmedias": r(adjusted_rand_score(jer, km)),
            "ari_jerarquico_vs_sector": r(adjusted_rand_score(jer, sectores)),
            "ari_kmedias_vs_sector": r(adjusted_rand_score(km, sectores)),
            "ari_jerarquico_vs_grupo_sistema": r(adjusted_rand_score(jer, grupos)),
        },
        "referencia": {"nombre": "Agrupación por sector", "n_sectores": len(set(sectores)), "silueta_sector": r(s_sector),
                       "silueta_grupo_sistema": r(s_grupo),
                       "supera": bool(s_jer is not None and s_sector is not None and s_jer > s_sector),
                       "criterio": "el modelo supera a la referencia si su silueta (misma distancia) es mayor que la de los sectores"},
        "aviso": AVISO,
    }
