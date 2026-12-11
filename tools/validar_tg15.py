"""Validación de los siete archivos TG15 del Grupo D (solo en modo real). Lo llama tools/validar_contrato.py.
Cada misión agrega aquí sus reglas: si algo no cumple, se lanza ValueError y el pipeline NO publica."""
import json
from pathlib import Path

NUEVOS = {
    "noticias": "11_noticias_calidad.json",
    "senal": "12_senal_texto.json",
    "carteras": "13_clustering_carteras.json",
    "t09": "14_clustering_activos.json",
    "t10": "15_series_tiempo.json",
    "t11": "16_grafo_correlacion.json",
    "t14": "17_interpretabilidad.json",
}
ACTIVOS_GRUPO = ["BVN", "SCCO", "BHP", "FSM", "B", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]


def exigir(ok, msg):
    if not ok:
        raise ValueError("TG15: " + msg)


def entre(x, a, b):
    return isinstance(x, (int, float)) and a <= x <= b


def cargar(ruta, clave):
    archivo = Path(ruta) / NUEVOS[clave]
    exigir(archivo.exists(), f"falta {NUEVOS[clave]}")
    return json.loads(archivo.read_text(encoding="utf-8"))


def comunes(d, nombre):
    exigir(isinstance(d, dict), f"{nombre}: la raíz debe ser un objeto")
    exigir(isinstance(d.get("generado_en"), str), f"{nombre}: falta generado_en")
    exigir("No es asesoría de inversión" in d.get("aviso", ""), f"{nombre}: falta el aviso")


# ── Reglas por archivo ──

def validar_noticias(d, ts):
    cal = d.get("calidad_por_activo", [])
    exigir(sorted(c["ticker"] for c in cal) == sorted(ACTIVOS_GRUPO), "11: calidad para los diez activos del grupo")
    for c in cal:
        exigir(isinstance(c["documentos"], int) and c["documentos"] >= 0, f"11: documentos de {c['ticker']}")
        exigir(c["baja_confianza"] == (c["documentos"] < d["minimo_documentos"]), f"11: baja confianza de {c['ticker']}")
        exigir(c["pct_repeticion"] is None or entre(c["pct_repeticion"], 0, 100), f"11: repetición de {c['ticker']}")
    dd = d["deduplicacion"]
    exigir(dd["unicos_ambas"] <= min(dd["unicos_titulo"], dd["unicos_coseno"]) <= dd["crudos"], "11: conteos de deduplicación")
    exigir(entre(dd["umbral_coseno"], 0.5, 1), "11: umbral de coseno")
    exigir(len(d["fuentes"]) >= 2 and all(f["estado"] in ("ok", "parcial", "falló") for f in d["fuentes"]), "11: fuentes y su estado")


def validar_senal(d, ts):
    exigir(sorted(s["ticker"] for s in d["senal_por_activo"]) == sorted(ACTIVOS_GRUPO), "12: señal para los diez activos")
    for s in d["senal_por_activo"]:
        for k in ("prob_k3", "prob_k10", "prob_k30"):
            exigir(entre(s[k], 0, 1), f"12: {k} de {s['ticker']}")
    m = d["modelo"]
    exigir(entre(m["auc"], 0, 1) and entre(m["auc_ic95"][0], 0, 1) and m["auc_ic95"][0] <= m["auc"] <= m["auc_ic95"][1], "12: AUC y su intervalo")
    exigir(m["division"].startswith("cronológica"), "12: la división debe ser cronológica")
    ig = d["integracion"]
    for a in ig["activos"]:
        exigir(a["recomendacion_4_senales"] in ("SUBE", "BAJA"), f"12: solo SUBE o BAJA ({a['ticker']})")
        exigir(1 <= a["fuerza"] <= 4 and a["de"] == 4, f"12: fuerza de {a['ticker']}")
    exigir(ig["permutacion"]["barajadas"] >= 1000 and entre(ig["permutacion"]["valor_p"], 0, 1), "12: permutación")
    mot = d["motores"]["tabla"]
    exigir(len(mot) == 5 and sum(x["nuevo_del_grupo"] for x in mot) == 1, "12: cinco motores, uno del grupo")
    for x in mot:
        exigir(entre(x["cobertura_pct"], 0, 100), f"12: cobertura de {x['motor']}")


def validar_carteras(d, ts):
    exigir(len(d["carteras"]) == 5 and sum(c["quinta_del_grupo"] for c in d["carteras"]) == 1, "13: cinco carteras, una quinta del grupo")
    exigir(d["metodo"]["cortes_sensibilidad"] == [0.3, 0.5, 0.7], "13: cortes de sensibilidad")
    for c in d["carteras"]:
        exigir(abs(sum(c["pesos"].values()) - 1) < 1e-3, f"13: pesos de {c['nombre']} suman uno")
        m = c["metricas"]
        exigir(1 <= m["enc"] <= m["activos"] + 1e-9 and entre(m["peso_mayor_grupo"], 0, 1), f"13: ENC y mayor grupo de {c['nombre']}")
        exigir(m["razon_diversificacion"] >= 1 - 1e-9, f"13: DR de {c['nombre']}")


def validar_t09(d, ts):
    k = d["metodo"]["k_elegido"]
    exigir(3 <= k <= 8, "14: K entre tres y ocho")
    exigir(len(d["activos"]) == 26 and {a["grupo_jerarquico"] for a in d["activos"]} == set(range(1, k + 1)), "14: grupos del jerárquico")
    exigir(entre(d["metricas"]["silueta_jerarquico"], -1, 1) and entre(d["referencia"]["silueta_sector"], -1, 1), "14: siluetas")
    exigir(d["referencia"]["supera"] == (d["metricas"]["silueta_jerarquico"] > d["referencia"]["silueta_sector"]), "14: comparación con la referencia")
    exigir(len(d["dendrograma"]["hojas"]) == 26 and len(d["dendrograma"]["icoord"]) == 25, "14: dendrograma")


def validar_t10(d, ts):
    exigir(sorted(a["ticker"] for a in d["activos"]) == sorted(ACTIVOS_GRUPO), "15: diez activos")
    h = d["metodo"]["horizonte"]
    for a in d["activos"]:
        exigir(len(a["pronostico"]) == h == len(a["banda_inf"]) == len(a["banda_sup"]), f"15: horizonte de {a['ticker']}")
        exigir(all(lo <= p <= hi for lo, p, hi in zip(a["banda_inf"], a["pronostico"], a["banda_sup"])), f"15: banda de {a['ticker']}")
        exigir(entre(a["cobertura_banda_pct"], 0, 100), f"15: cobertura de {a['ticker']}")
    exigir(d["resumen"]["superan_persistencia"] == sum(a["supera_persistencia"] for a in d["activos"]), "15: resumen")


def validar_t11(d, ts):
    n = len(d["nodos"])
    exigir(n == 26 and d["red"]["aristas"] == len(d["aristas"]), "16: nodos y aristas")
    exigir(all(a["rho"] >= d["metodo"]["umbral_correlacion"] for a in d["aristas"]), "16: aristas sobre el umbral")
    exigir(all(entre(x["x"], 0, 1) and entre(x["y"], 0, 1) for x in d["nodos"]), "16: posiciones")
    exigir(d["referencia"]["supera"] == (d["red"]["agrupamiento_medio"] > d["referencia"]["agrupamiento_p95"]), "16: comparación con la referencia")
    exigir(sum(d["red"]["componentes"]) == n, "16: componentes")


def validar_t14(d, ts):
    exigir(entre(d["modelo"]["auc_prueba"], 0, 1), "17: AUC")
    exigir(entre(d["comparacion"]["spearman"], -1, 1), "17: Spearman")
    sem = d["semaforo"]
    exigir(sem["general"] in ("estable", "vigilar", "revisar") and all(v["estado"] in ("estable", "vigilar", "revisar") for v in sem["variables"]), "17: estados del semáforo")
    exigir(sum(sem["conteo"].values()) == len(sem["variables"]), "17: conteo del semáforo")
    exigir(d["t13"]["total"] == len(d["t13"]["modelos"]), "17: modelos del tema trece")


REGLAS = {"noticias": validar_noticias, "senal": validar_senal, "carteras": validar_carteras, "t09": validar_t09,
          "t10": validar_t10, "t11": validar_t11, "t14": validar_t14}


def validar_tg15(ruta, ts):
    for clave, nombre in NUEVOS.items():
        d = cargar(ruta, clave)
        comunes(d, nombre)
        REGLAS[clave](d, ts)
    return len(NUEVOS)
