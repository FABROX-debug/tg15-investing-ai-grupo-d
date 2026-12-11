"""TG15 Grupo D · Misiones 2 y 3A: señal de texto e integración en la recomendación (12_senal_texto.json).

- Motores (Guía 3) y clasificador de texto (Guía 4): los calcula TG15/herramientas/texto_grupoD.py en local (FinBERT,
  Qwen y RoBERTa pesan cientos de MB) y deja dos JSON con fecha en TG15/datos/; aquí se leen los más recientes.
- Integración (Guía 5, sección 15.2.4): regla de cuatro señales, la misma que js/recomendaciones.js:
    clasificadores (05) · regresión (06) · tendencia (10) · texto (12, SUBE si la señal supera la mediana 0,5).
    SUBE con 3 o 4 votos, BAJA con 0 o 1; con 2 a 2 decide la señal de los clasificadores.
  Prueba de permutación con 2 000 barajadas: se baraja la señal de texto entre los activos del grupo y se cuenta cuántas
  recomendaciones cambian; el valor p es la fracción de barajadas que cambian al menos tantas como la señal real.
- Instantánea diaria: data_real/historial_senal/AAAA-MM-DD.json (la conserva pipeline/ejecutar.py entre corridas).
  Los días acumulados son la base de la validación prospectiva; hoy son pocos y así se informa."""
import json
from pathlib import Path

import numpy as np

from . import ACTIVOS_GRUPO, AVISO, HISTORIAL, SEMILLA
from .comun import r

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "TG15" / "datos"
BARAJADAS = 2000
MEDIANA = 0.5


def ultimo(patron):
    archivos = sorted(DATOS.glob(patron))
    if not archivos:
        raise FileNotFoundError(f"No hay {patron} en TG15/datos: corre TG15/herramientas/texto_grupoD.py")
    return json.loads(archivos[-1].read_text(encoding="utf-8"))


def senales_base(t, c05, c06, c10):
    """Las tres señales del sistema, con la misma regla que js/recomendaciones.js (None si falta el archivo)."""
    p = c05["predicciones"].get(t)
    clasif = None
    if p:
        clasif = "SUBE" if p["votos_sube"] > p["votos_baja"] else "BAJA" if p["votos_sube"] < p["votos_baja"] else ("SUBE" if p["prob_media"] >= 0.5 else "BAJA")
    q = c06["predicciones"].get(t)
    regr = ("SUBE" if q["ensamble_mediana"][-1] > q["precio_ultimo"] else "BAJA") if q else None
    a = next((x for x in c10 if x["ticker"] == t), None)
    tend = ("SUBE" if a["var_1m_pct"] > 0 else "BAJA") if a and a.get("var_1m_pct") is not None else None
    return {"clasificadores": clasif, "regresion": regr, "tendencia": tend}


def regla3(s):
    v = [x for x in s.values() if x]
    sube = v.count("SUBE")
    if len(v) < 2 or sube * 2 == len(v):
        return None
    return "SUBE" if sube * 2 > len(v) else "BAJA"


def regla4(s, texto):
    votos = [x for x in s.values() if x] + [texto]
    sube = votos.count("SUBE")
    if sube >= 3:
        return "SUBE", sube
    if sube <= 1:
        return "BAJA", len(votos) - sube
    return s["clasificadores"], 2  # 2 a 2: decide la señal de los clasificadores


def generar(ctx):
    motores = ultimo("*_motores_grupoD.json")
    sen = ultimo("*_senal_grupoD.json")
    s = ctx["salida"]
    c05, c06, c10 = s["05"], s["06"], s["10"]
    prob = {x["ticker"]: x["prob_k10"] for x in sen["senal_por_activo"]}

    filas, cambian = [], []
    for t in ACTIVOS_GRUPO:
        base = senales_base(t, c05, c06, c10)
        texto = "SUBE" if prob[t] > MEDIANA else "BAJA"
        antes = regla3(base)
        despues, fuerza = regla4(base, texto)
        if antes != despues:
            cambian.append(t)
        filas.append({"ticker": t, "senal_texto": r(prob[t]), "voto_texto": texto, **base,
                      "recomendacion_3_senales": antes, "recomendacion_4_senales": despues, "fuerza": fuerza, "de": 4})

    # Permutación: ¿la señal real cambia más recomendaciones que una señal barajada entre los mismos activos?
    rng = np.random.default_rng(SEMILLA)
    valores = np.array([prob[t] for t in ACTIVOS_GRUPO])
    bases = [senales_base(t, c05, c06, c10) for t in ACTIVOS_GRUPO]
    antes = [regla3(b) for b in bases]
    conteos = []
    for _ in range(BARAJADAS):
        v = rng.permutation(valores)
        conteos.append(sum(regla4(b, "SUBE" if x > MEDIANA else "BAJA")[0] != a for b, x, a in zip(bases, v, antes)))
    conteos = np.array(conteos)
    observado = len(cambian)
    valor_p = float((conteos >= observado).mean())

    # Instantánea diaria (validación prospectiva): una por fecha de corte
    carpeta = ctx["staging"] / HISTORIAL
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / f"{ctx['corte']}.json").write_text(json.dumps({
        "fecha_corte": ctx["corte"], "senal": {t: prob[t] for t in ACTIVOS_GRUPO},
        "recomendacion": {f["ticker"]: f["recomendacion_4_senales"] for f in filas},
        "precio": {t: r(float(ctx["panel"][t].iloc[-1]), 4) for t in ACTIVOS_GRUPO},
        "fuente_senal": sen["fecha"]}, ensure_ascii=False) + "\n", encoding="utf-8")
    dias = sorted(p.stem for p in carpeta.glob("*.json"))

    modelo = dict(sen["modelo"])
    modelo["dias_historial_prospectivo"] = len(dias)
    modelo["historial_desde"] = dias[0] if dias else None
    return {
        "fecha_senal": sen["fecha"], "referencia_mediana": MEDIANA,
        "modelo": modelo,
        "senal_por_activo": sen["senal_por_activo"], "k_principal": sen["k_principal"],
        "cambian_de_lado_k3_k30": sen["cambian_de_lado_k3_k30"], "titulares_puntuados": sen["titulares_puntuados"],
        "motores": motores,
        "integracion": {
            "regla": "SUBE con 3 o 4 votos, BAJA con 0 o 1; con 2 a 2 decide la señal de los clasificadores",
            "activos": filas, "cambian_con_texto": cambian, "cambian_con_texto_grupo": observado,
            "permutacion": {"barajadas": BARAJADAS, "semilla": SEMILLA, "observado": observado, "valor_p": r(valor_p),
                            "media_barajadas": r(float(conteos.mean()), 3),
                            "distribucion": {str(k): int((conteos == k).sum()) for k in range(int(conteos.max()) + 1)}},
            "historial_dias": len(dias),
        },
        "validacion_prospectiva": {"dias": len(dias), "desde": dias[0] if dias else None,
                                   "nota": "Sin validación prospectiva todavía: hacen falta semanas de instantáneas diarias "
                                           "para comparar la señal guardada con lo que ocurrió después."},
        "aviso": AVISO + " Sin validación prospectiva.",
    }
