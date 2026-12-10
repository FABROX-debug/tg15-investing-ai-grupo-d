"""TG15 Grupo D · Tema 11: grafo de correlación con centralidad.

Dos activos se unen si la correlación de sus rendimientos diarios (último año) es al menos UMBRAL.
Referencia ingenua: redes aleatorias Erdős–Rényi con el mismo número de nodos y aristas (misma densidad).
El grafo real «supera» a la referencia si su coeficiente de agrupamiento queda por encima del percentil 95 de las
redes aleatorias: los activos forman comunidades que el azar no explica."""
import networkx as nx
import numpy as np

from . import ACTIVOS_GRUPO, AVISO, SEMILLA
from .comun import r, rendimientos

UMBRAL = 0.5
REPETICIONES = 1000


def agrupamiento(g):
    return nx.average_clustering(g) if g.number_of_edges() else 0.0


def generar(ctx):
    universo = ctx["universo"]
    ts = [a["ticker"] for a in universo]
    sector = {a["ticker"]: a["sector"] for a in universo}
    ret = rendimientos(ctx["panel"][ts])
    corr = ret.corr()

    g = nx.Graph()
    g.add_nodes_from(ts)
    for i, a in enumerate(ts):
        for b in ts[i + 1:]:
            rho = float(corr.loc[a, b])
            if rho >= UMBRAL:
                g.add_edge(a, b, rho=rho)
    n, m = g.number_of_nodes(), g.number_of_edges()

    grado = nx.degree_centrality(g)
    inter = nx.betweenness_centrality(g)
    try:
        vector = nx.eigenvector_centrality_numpy(g) if m else {t: 0.0 for t in ts}
    except Exception:  # grafo muy desconectado: se usa PageRank, que siempre converge
        vector = nx.pagerank(g)
    componentes = sorted((len(c) for c in nx.connected_components(g)), reverse=True)

    # Referencia: redes aleatorias con la misma cantidad de nodos y aristas
    rng = np.random.default_rng(SEMILLA)
    ag_al, gmax_al, comp_al = [], [], []
    for _ in range(REPETICIONES):
        h = nx.gnm_random_graph(n, m, seed=int(rng.integers(0, 2**31 - 1)))
        ag_al.append(agrupamiento(h))
        gmax_al.append(max(dict(h.degree()).values()) / (n - 1) if m else 0.0)
        comp_al.append(max(len(c) for c in nx.connected_components(h)))
    ag_real = agrupamiento(g)
    p95 = float(np.percentile(ag_al, 95))

    pos = nx.spring_layout(g, seed=SEMILLA, weight="rho", k=1.2 / np.sqrt(n))
    xs = np.array([p[0] for p in pos.values()])
    ys = np.array([p[1] for p in pos.values()])

    def escala(v, lo, hi):
        return (v - lo) / (hi - lo) if hi > lo else 0.5

    nodos = [{"ticker": t, "sector": sector[t], "del_grupo_d": t in ACTIVOS_GRUPO, "grado": int(g.degree(t)),
              "centralidad_grado": r(grado[t]), "centralidad_intermediacion": r(inter[t]), "centralidad_vector": r(vector[t]),
              "x": r(escala(pos[t][0], xs.min(), xs.max()), 3), "y": r(escala(pos[t][1], ys.min(), ys.max()), 3)} for t in ts]
    return {
        "metodo": {"umbral_correlacion": UMBRAL, "sesiones": int(len(ret)), "desde": str(ret.index[0].date()),
                   "hasta": str(ret.index[-1].date()), "repeticiones_aleatorias": REPETICIONES, "semilla": SEMILLA,
                   "posiciones": "spring_layout de networkx con semilla, escaladas a [0, 1]"},
        "nodos": nodos,
        "aristas": [{"a": a, "b": b, "rho": r(d["rho"])} for a, b, d in g.edges(data=True)],
        "red": {"nodos": n, "aristas": m, "densidad": r(nx.density(g)), "agrupamiento_medio": r(ag_real),
                "componentes": componentes, "mayor_componente": componentes[0] if componentes else 0},
        "top_centralidad": [x["ticker"] for x in sorted(nodos, key=lambda x: -x["centralidad_grado"])[:5]],
        "referencia": {"nombre": "Red aleatoria con la misma densidad (Erdős–Rényi G(n, m))",
                       "agrupamiento_medio": r(float(np.mean(ag_al))), "agrupamiento_p95": r(p95),
                       "centralidad_grado_max_media": r(float(np.mean(gmax_al))),
                       "mayor_componente_media": r(float(np.mean(comp_al)), 2),
                       "supera": bool(ag_real > p95),
                       "criterio": "supera si el agrupamiento real está por encima del percentil 95 de las redes aleatorias"},
        "aviso": AVISO,
    }
