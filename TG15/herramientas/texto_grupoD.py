"""Misión 2 del Grupo D: cinco motores de sentimiento y señal de texto (se corre en local; deja el resultado en TG15/datos).

Basado en los notebooks de las Guías 3 y 4 del Lab 14 (E. Cancho-Rodríguez, CC BY 4.0), con los 10 activos del grupo.
Los modelos de Hugging Face (FinBERT, Qwen y RoBERTa) pesan cientos de MB: correrlos en GitHub Actions cada día no es
razonable, así que este script deja dos JSON con fecha que el pipeline lee (pipeline/tg15/texto_senal.py).

Mensajes etiquetados: los de StockTwits que recolectó el grupo (con etiqueta Bullish/Bearish del autor) más los de la
foto de respaldo del profesor (4-dic-2026) de los mismos 10 activos, porque StockTwits respondió 403 a casi todas
las consultas del grupo. Se quitan duplicados por id y por texto.

Modificaciones del grupo:
  (a) quinto motor: cardiffnlp/twitter-roberta-base-sentiment-latest (RoBERTa entrenado con tuits).
  (b) AUC sin las palabras que identifican al activo.
  (c) encogimiento con K = 3, 10 y 30, y qué activos cambian de lado respecto de la mediana 0,5.
Uso: python TG15/herramientas/texto_grupoD.py   (desde la raíz del repo)"""
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import torch  # primero (en Windows, después de scikit-learn falla la DLL)
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix, hstack
from sklearn.calibration import calibration_curve
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, brier_score_loss, roc_auc_score

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "TG15" / "datos"
RESPALDO = Path(sys.argv[1]) if len(sys.argv) > 1 else None  # CSV de StockTwits del profesor (opcional)
ACTIVOS = ["BVN", "SCCO", "BHP", "FSM", "B", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]
SEMILLA = 2026
HOY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
# Palabras que identifican a cada activo (nombre, productos, metal): modificación (b)
PALABRAS_ACTIVO = {
    "BVN": ["buenaventura", "bvn"], "SCCO": ["southern", "copper", "scco"], "BHP": ["bhp", "billiton"],
    "FSM": ["fortuna", "fsm", "silver"], "B": ["barrick", "gold"], "AAPL": ["apple", "aapl", "iphone", "ipad", "mac"],
    "MSFT": ["microsoft", "msft", "azure", "windows", "copilot", "openai"], "NVDA": ["nvidia", "nvda", "gpu", "gpus", "blackwell", "jensen"],
    "AMZN": ["amazon", "amzn", "aws", "prime", "bezos"], "GOOGL": ["google", "alphabet", "googl", "goog", "gemini", "youtube"],
}
np.random.seed(SEMILLA)
torch.manual_seed(SEMILLA)


def ultimo(patron):
    return sorted(DATOS.glob(patron))[-1]


# ───────────── Mensajes etiquetados ─────────────
propios = pd.read_csv(ultimo("*_stocktwits_grupoD.csv"), encoding="utf-8-sig").fillna("")
propios["origen"] = "grupo"
partes = [propios]
if RESPALDO is not None:
    resp = pd.read_csv(RESPALDO, encoding="utf-8-sig").fillna("")
    resp = resp[resp["ticker"].isin(ACTIVOS)].copy()
    resp["origen"] = "respaldo_profesor_2026-12-04"
    partes.append(resp)
st = pd.concat(partes, ignore_index=True)
st = st[st["ticker"].isin(ACTIVOS)].drop_duplicates("id")
ev = st[st["etiqueta"].isin(["Bullish", "Bearish"])].copy()
ev = ev[ev["texto"].str.len() >= 25].drop_duplicates("texto").copy()
ev["real"] = ev["etiqueta"].map({"Bullish": "positive", "Bearish": "negative"})
ev["y"] = (ev["etiqueta"] == "Bullish").astype(int)
ev["fecha"] = pd.to_datetime(ev["fecha_utc"], errors="coerce", utc=True)
ev = ev.sort_values("fecha").reset_index(drop=True)
print("Etiquetados:", len(ev), ev["origen"].value_counts().to_dict(), "| tasa base:", round(ev["y"].mean(), 3))

# ───────────── Guía 3: cinco motores ─────────────
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer  # noqa: E402
import pysentiment2 as ps  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline  # noqa: E402

vader, lm = SentimentIntensityAnalyzer(), ps.LM()
textos = ev["texto"].tolist()
tiempos = {}


def cronometrar(nombre, f):
    t0 = time.time()
    ev[nombre] = f()
    tiempos[nombre] = round(time.time() - t0, 2)
    print(f"{nombre}: {tiempos[nombre]} s", ev[nombre].value_counts().to_dict(), flush=True)


def clase(p, umbral):
    return "positive" if p >= umbral else "negative" if p <= -umbral else "neutral"


cronometrar("vader", lambda: [clase(vader.polarity_scores(t)["compound"], 0.05) for t in textos])
cronometrar("lm", lambda: [clase(lm.get_score(lm.tokenize(t))["Polarity"], 0.1 + 1e-12) for t in textos])
finbert = pipeline("sentiment-analysis", model="ProsusAI/finbert", device=-1, truncation=True, max_length=128)
cronometrar("finbert", lambda: [r["label"] for r in finbert(textos, batch_size=16)])

MODELO_LLM = "Qwen/Qwen2.5-0.5B-Instruct"
tok = AutoTokenizer.from_pretrained(MODELO_LLM)
llm = AutoModelForCausalLM.from_pretrained(MODELO_LLM, dtype=torch.float32).eval()
SISTEMA = "You classify financial headlines and investor posts. Answer with exactly one word: positive, negative or neutral."


def clase_llm(texto):
    msgs = [{"role": "system", "content": SISTEMA}, {"role": "user", "content": texto[:400]}]
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    with torch.no_grad():
        out = llm.generate(**ids, max_new_tokens=3, do_sample=False, pad_token_id=tok.eos_token_id)
    r = tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True).strip().lower()
    return next((c for c in ["positive", "negative", "neutral"] if r.startswith(c[:3])), "neutral")


cronometrar("llm", lambda: [clase_llm(t) for t in textos])
roberta = pipeline("sentiment-analysis", model="cardiffnlp/twitter-roberta-base-sentiment-latest", device=-1, truncation=True, max_length=128)
cronometrar("roberta", lambda: [r["label"].lower() for r in roberta(textos, batch_size=16)])

MOTORES = {"vader": "VADER", "lm": "Loughran-McDonald", "finbert": "FinBERT (ProsusAI)", "llm": "LLM libre (Qwen2.5-0.5B-Instruct)",
           "roberta": "Quinto motor: Twitter-RoBERTa (cardiffnlp)"}
tasa_base = float(ev["real"].value_counts(normalize=True).max())
tabla = []
for m, nombre in MOTORES.items():
    opina = ev[ev[m].isin(["positive", "negative"])]
    ba = balanced_accuracy_score(opina["real"], opina[m]) if opina["real"].nunique() > 1 else None
    tabla.append({"clave": m, "motor": nombre, "cobertura_pct": round(100 * len(opina) / len(ev), 1),
                  "exactitud": round(accuracy_score(opina["real"], opina[m]), 3) if len(opina) else None,
                  "exactitud_balanceada": round(ba, 3) if ba is not None else None,
                  "exactitud_sobre_todos": round(float((ev[m] == ev["real"]).mean()), 3),
                  "segundos": tiempos[m], "ms_por_mensaje": round(1000 * tiempos[m] / len(ev), 2),
                  "supera_tasa_base": bool(len(opina) and accuracy_score(opina["real"], opina[m]) > tasa_base),
                  "nuevo_del_grupo": m == "roberta"})
cols = list(MOTORES)
pos = (ev[cols] == "positive").sum(axis=1)
neg = (ev[cols] == "negative").sum(axis=1)
contradice = (pos >= 1) & (neg >= 1)
ejemplos = [{"ticker": r["ticker"], "autor": r["real"], **{m: r[m] for m in cols}, "texto": r["texto"][:160]}
            for _, r in ev[contradice].head(3).iterrows()]
# Recomendado: mayor exactitud balanceada entre los motores con al menos 50 % de cobertura
candidatos = [t for t in tabla if t["cobertura_pct"] >= 50 and t["exactitud_balanceada"] is not None]
recomendado = max(candidatos or tabla, key=lambda t: t["exactitud_balanceada"] or 0)
motores = {
    "fecha": HOY, "mensajes_etiquetados": int(len(ev)), "origen_mensajes": ev["origen"].value_counts().to_dict(),
    "tasa_base": round(tasa_base, 3), "clase_mayoritaria": ev["real"].value_counts().index[0],
    "tabla": tabla, "contradicciones": int(contradice.sum()), "ejemplos_contradiccion": ejemplos,
    "regla_contradicciones": "Cuando los motores se contradicen, el sistema usa solo el motor recomendado; la tabla de "
                             "contradicciones queda como advertencia de incertidumbre (no se promedian etiquetas opuestas).",
    "recomendado": recomendado["motor"], "criterio_recomendado": "mayor exactitud balanceada entre los motores con cobertura de al menos 50 %",
}

# ───────────── Guía 4: clasificador de texto y señal ─────────────
def limpiar(t, quitar=None):
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"\$([A-Za-z]{1,5})\b", " ", t)  # sin cashtag: el modelo aprende el ánimo, no el activo
    t = re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9' ]+", " ", t)).strip().lower()
    if quitar:
        t = " ".join(w for w in t.split() if w not in quitar)
    return t


def numericas(ts):
    return np.array([[vader.polarity_scores(t)["compound"], lm.get_score(lm.tokenize(t))["Polarity"]] for t in ts])


corte = int(len(ev) * 0.7)
tr, te = ev.iloc[:corte].copy(), ev.iloc[corte:].copy()
rng = np.random.default_rng(SEMILLA)


def auc_ic(y, p, B=1000):
    v = []
    for _ in range(B):
        i = rng.integers(0, len(y), len(y))
        if y[i].min() != y[i].max():
            v.append(roc_auc_score(y[i], p[i]))
    return [round(float(x), 3) for x in np.percentile(v, [2.5, 97.5])]


def ajustar(quitar=None):
    Ltr, Lte = tr["texto"].apply(lambda t: limpiar(t, quitar)), te["texto"].apply(lambda t: limpiar(t, quitar))
    tf = TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True).fit(Ltr)
    Ntr, Nte = numericas(tr["texto"]), numericas(te["texto"])
    res = {}
    for nombre, Xa, Xb in [("A · TF-IDF", tf.transform(Ltr), tf.transform(Lte)), ("B · léxicos (VADER + LM)", Ntr, Nte),
                           ("C · TF-IDF + léxicos", hstack([tf.transform(Ltr), csr_matrix(Ntr)]).tocsr(), hstack([tf.transform(Lte), csr_matrix(Nte)]).tocsr())]:
        m = LogisticRegression(C=1.0, max_iter=2000, class_weight="balanced", random_state=SEMILLA).fit(Xa, tr["y"])
        p = m.predict_proba(Xb)[:, 1]
        res[nombre] = {"p": p, "auc": float(roc_auc_score(te["y"], p)), "ba": float(balanced_accuracy_score(te["y"], p > 0.5)),
                       "brier": float(brier_score_loss(te["y"], p))}
    return res, tf


base, tfidf = ajustar()
mejor = max(base, key=lambda k: base[k]["auc"])
todas = sorted({w for ws in PALABRAS_ACTIVO.values() for w in ws})
sin, _ = ajustar(set(todas))
y_te = te["y"].to_numpy()
fr, mp = calibration_curve(y_te, base[mejor]["p"], n_bins=5, strategy="quantile")

# Modelo final con todos los etiquetados; se aplica a los titulares únicos que recolectó el grupo
Lall = ev["texto"].apply(limpiar)
tf_all = TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True).fit(Lall)


def matriz(ts, L):
    if mejor.startswith("A"):
        return tf_all.transform(L)
    if mejor.startswith("B"):
        return numericas(ts)
    return hstack([tf_all.transform(L), csr_matrix(numericas(ts))]).tocsr()


final = LogisticRegression(C=1.0, max_iter=2000, class_weight="balanced", random_state=SEMILLA).fit(matriz(ev["texto"], Lall), ev["y"])
docs = pd.read_csv(ultimo("*_noticias_grupoD.csv"), encoding="utf-8-sig").fillna("")
docs = docs[docs["ticker"].isin(ACTIVOS) & (docs["titulo"].str.len() >= 20)].drop_duplicates(["ticker", "titulo"]).copy()
docs["p"] = final.predict_proba(matriz(docs["titulo"], docs["titulo"].apply(limpiar)))[:, 1]
senal = []
for t in ACTIVOS:
    g = docs[docs["ticker"] == t]
    fila = {"ticker": t, "documentos": int(len(g)), "fuentes": int(g["fuente"].nunique()), "prob_cruda": round(float(g["p"].mean()), 4) if len(g) else None}
    for K in (3, 10, 30):
        fila[f"prob_k{K}"] = round(float((K * 0.5 + g["p"].sum()) / (K + len(g))), 4)
    fila["lado"] = "sobre la mediana" if fila["prob_k10"] > 0.5 else "bajo la mediana"
    senal.append(fila)
cambian = [s["ticker"] for s in senal if (s["prob_k3"] > 0.5) != (s["prob_k30"] > 0.5) or (s["prob_k3"] > 0.5) != (s["prob_k10"] > 0.5)]
resultado = {
    "fecha": HOY, "semilla": SEMILLA,
    "modelo": {"elegido": mejor, "division": "cronológica 70 / 30", "entrenamiento": int(len(tr)), "prueba": int(len(te)),
               "entrenamiento_fechas": [str(tr["fecha"].min().date()), str(tr["fecha"].max().date())],
               "prueba_fechas": [str(te["fecha"].min().date()), str(te["fecha"].max().date())],
               "tasa_base_entrenamiento": round(float(tr["y"].mean()), 3), "tasa_base_prueba": round(float(te["y"].mean()), 3),
               "comparacion": [{"modelo": k, "auc": round(v["auc"], 3), "exactitud_balanceada": round(v["ba"], 3), "brier": round(v["brier"], 3),
                                "auc_ic95": auc_ic(y_te, v["p"])} for k, v in base.items()],
               "auc": round(base[mejor]["auc"], 3), "auc_ic95": auc_ic(y_te, base[mejor]["p"]),
               "auc_sin_palabras_activo": round(sin[mejor]["auc"], 3), "caida_auc": round(base[mejor]["auc"] - sin[mejor]["auc"], 3),
               "palabras_quitadas": todas,
               "calibracion": [{"predicha": round(float(a), 3), "real": round(float(b), 3)} for a, b in zip(mp, fr)]},
    "senal_por_activo": senal, "k_principal": 10, "cambian_de_lado_k3_k30": cambian,
    "titulares_puntuados": int(len(docs)),
}
(DATOS / f"{HOY}_motores_grupoD.json").write_text(json.dumps(motores, ensure_ascii=False, indent=1), encoding="utf-8")
(DATOS / f"{HOY}_senal_grupoD.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"tabla": tabla, "contradicciones": motores["contradicciones"], "recomendado": motores["recomendado"]}, ensure_ascii=False, indent=1))
print(json.dumps({k: v for k, v in resultado["modelo"].items() if k != "palabras_quitadas"}, ensure_ascii=False))
print(json.dumps(senal, ensure_ascii=False))
print("cambian de lado:", cambian)
