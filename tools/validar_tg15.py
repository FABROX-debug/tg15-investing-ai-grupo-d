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


# ── Reglas por archivo: cada responsable completa la suya ──

def validar_noticias(d, ts):
    pass


def validar_senal(d, ts):
    pass


def validar_carteras(d, ts):
    pass


def validar_t09(d, ts):
    pass


def validar_t10(d, ts):
    pass


def validar_t11(d, ts):
    pass


def validar_t14(d, ts):
    pass


REGLAS = {"noticias": validar_noticias, "senal": validar_senal, "carteras": validar_carteras, "t09": validar_t09,
          "t10": validar_t10, "t11": validar_t11, "t14": validar_t14}


def validar_tg15(ruta, ts):
    for clave, nombre in NUEVOS.items():
        d = cargar(ruta, clave)
        comunes(d, nombre)
        REGLAS[clave](d, ts)
    return len(NUEVOS)
