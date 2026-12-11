"""TG15 Grupo D · Misión 1: noticias de varias fuentes y su calidad por activo (11_noticias_calidad.json).

Lee la recolección más reciente del grupo en TG15/datos/ (la hace TG15/herramientas/recolectar_noticias_grupoD.py;
recolectar en Actions todos los días repetiría consultas a fuentes que ya limitan la frecuencia).
  (a) fuente nueva: Mining.com RSS (y Nasdaq RSS, que no respondió); el registro guarda cada fuente que falla.
  (b) deduplicación de casi duplicados: coseno > 0,9 sobre TF-IDF SIN min_df, dentro de cada activo, comparada con la
      regla de título normalizado de la guía.
  (c) calidad por activo: documentos, fuentes, % de repetición, % de los últimos 7 días y «baja confianza» si < 20."""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from . import ACTIVOS_GRUPO, AVISO
from .comun import r

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "TG15" / "datos"
UMBRAL_COSENO = 0.9
MINIMO_DOCS = 20
DIAS_RECIENTES = 7
FUENTES_NUEVAS = ["Mining.com RSS", "Nasdaq RSS"]


def ultimo(patron):
    archivos = sorted(DATOS.glob(patron))
    if not archivos:
        raise FileNotFoundError(f"No hay {patron} en TG15/datos: corre la recolección del grupo")
    return archivos[-1]


def titulo_normalizado(t):
    return re.sub(r"[^a-z0-9]+", " ", str(t).lower()).strip()[:120]


def casi_duplicados(df):
    """Marca como duplicado cada documento cuyo coseno con uno ANTERIOR del mismo activo supera el umbral."""
    duplicado = np.zeros(len(df), dtype=bool)
    ejemplos = []
    for _, g in df.groupby("ticker"):
        textos = (g["titulo"].fillna("") + " " + g["resumen"].fillna("")).str.strip().tolist()
        if len(textos) < 2:
            continue
        X = TfidfVectorizer().fit_transform(textos)  # sin min_df, como pide la especificación
        S = cosine_similarity(X)
        pos = g.index.to_numpy()
        for i in range(1, len(textos)):
            j = int(np.argmax(S[i, :i]))
            if S[i, j] > UMBRAL_COSENO:
                duplicado[df.index.get_loc(pos[i])] = True
                a, b = df.loc[pos[j]], df.loc[pos[i]]
                if titulo_normalizado(a["titulo"]) != titulo_normalizado(b["titulo"]):
                    ejemplos.append({"ticker": a["ticker"], "a": str(a["titulo"])[:160], "fuente_a": a["fuente"],
                                     "b": str(b["titulo"])[:160], "fuente_b": b["fuente"], "coseno": r(S[i, j], 3)})
    return duplicado, ejemplos


def generar(ctx):
    crudos_csv = ultimo("*_noticias_crudas_grupoD.csv")
    meta_json = ultimo("*_noticias_meta_grupoD.json")
    fecha_recoleccion = crudos_csv.name[:10]
    crudos = pd.read_csv(crudos_csv, encoding="utf-8-sig").fillna("")
    crudos = crudos[crudos["ticker"].isin(ACTIVOS_GRUPO) & (crudos["titulo"].str.len() > 0)].reset_index(drop=True)
    meta = json.loads(meta_json.read_text(encoding="utf-8"))

    # Regla de la guía: (activo, título normalizado)
    clave = crudos["ticker"] + "|" + crudos["titulo"].map(titulo_normalizado)
    dup_titulo = clave.duplicated().to_numpy()
    # Regla del grupo: casi duplicados por coseno
    dup_coseno, ejemplos = casi_duplicados(crudos)
    solo_coseno = int((dup_coseno & ~dup_titulo).sum())
    unicos = crudos[~(dup_titulo | dup_coseno)].copy()

    # Fechas: varias fuentes usan formatos distintos; lo que no se puede leer queda sin fecha (no cuenta como reciente)
    unicos["fecha"] = pd.to_datetime(unicos["fecha_utc"], errors="coerce", utc=True, format="mixed")
    referencia = pd.Timestamp(fecha_recoleccion, tz="UTC") + pd.Timedelta(days=1)
    unicos["reciente"] = unicos["fecha"] >= referencia - pd.Timedelta(days=DIAS_RECIENTES)

    calidad = []
    for t in ACTIVOS_GRUPO:
        g = unicos[unicos["ticker"] == t]
        c = crudos[crudos["ticker"] == t]
        rec = g[g["reciente"]]
        principal = rec["fuente"].value_counts()
        calidad.append({
            "ticker": t, "documentos": int(len(g)), "fuentes": int(g["fuente"].nunique()),
            "pct_repeticion": r(100 * (1 - len(g) / len(c)), 1) if len(c) else None,
            "pct_ultimos_7_dias": r(100 * len(rec) / len(g), 1) if len(g) else None,
            "fuente_principal_7d": principal.index[0] if len(principal) else None,
            "pct_fuente_principal_7d": r(100 * principal.iloc[0] / len(rec), 1) if len(rec) else None,
            "sin_fecha": int(g["fecha"].isna().sum()),
            "baja_confianza": bool(len(g) < MINIMO_DOCS),
        })

    # Estado de cada fuente desde el registro de la recolección
    estado = {}
    for fuente, _, resultado in meta["registro"]:
        e = estado.setdefault(fuente, {"consultas": 0, "fallas": 0, "errores": []})
        e["consultas"] += 1
        if str(resultado).startswith(("ERROR", "HTTP")):
            e["fallas"] += 1
            if len(e["errores"]) < 2:
                e["errores"].append(str(resultado)[:90])
    por_fuente = unicos["fuente"].value_counts().to_dict()
    fuentes = []
    for f, e in estado.items():
        docs = int(por_fuente.get(f, 0))
        fuentes.append({"fuente": f, "documentos": docs, "consultas": e["consultas"], "fallas": e["fallas"],
                        "estado": "falló" if e["fallas"] == e["consultas"] else "parcial" if e["fallas"] else "ok",
                        "nueva_del_grupo": f in FUENTES_NUEVAS, "errores": e["errores"]})
    fuentes.sort(key=lambda x: -x["documentos"])
    rec = unicos[unicos["reciente"]]
    vc = rec["fuente"].value_counts()
    return {
        "fecha_recoleccion": fecha_recoleccion,
        "archivos": {"crudos": crudos_csv.name, "meta": meta_json.name},
        "user_agent": meta.get("user_agent"),
        "fuentes": fuentes,
        "robots_fuentes_nuevas": meta.get("robots_fuentes_nuevas", {}),
        "deduplicacion": {
            "crudos": int(len(crudos)), "unicos_titulo": int((~dup_titulo).sum()), "unicos_coseno": int((~dup_coseno).sum()),
            "unicos_ambas": int(len(unicos)), "eliminados_solo_por_coseno": solo_coseno, "umbral_coseno": UMBRAL_COSENO,
            "ejemplos": ejemplos[:4],
        },
        "calidad_por_activo": calidad,
        "ultimos_7_dias": {"documentos": int(len(rec)), "fuente_principal": vc.index[0] if len(vc) else None,
                           "pct_fuente_principal": r(100 * vc.iloc[0] / len(rec), 1) if len(rec) else None},
        "minimo_documentos": MINIMO_DOCS,
        "aviso": AVISO,
    }
