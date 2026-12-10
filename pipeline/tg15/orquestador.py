"""Genera los siete archivos TG15 en la carpeta de publicación (staging) a partir de lo que ya calculó el pipeline."""
from datetime import datetime, timezone
import importlib
import time

from . import NUEVOS

# Orden de ejecución: la señal (12) necesita las noticias (11); la integración necesita 05, 06, 10 y la señal.
ORDEN = [
    ("noticias", "texto_noticias"),
    ("senal", "texto_senal"),
    ("carteras", "clustering_carteras"),
    ("t09", "t09_clustering_activos"),
    ("t10", "t10_series_tiempo"),
    ("t11", "t11_grafo_correlacion"),
    ("t14", "t14_interpretabilidad"),
]


def generar_todo(ctx, escribir):
    """ctx: diccionario con universo, datos, panel, corte, salida (05..10 ya calculados), staging y salida_anterior.
    escribir(ruta, obj) es la función del pipeline. Si un módulo falla, la excepción sube y no se publica nada."""
    ctx = dict(ctx)
    ctx["generados"] = {}
    tiempos = {}
    for clave, modulo in ORDEN:
        inicio = time.monotonic()
        m = importlib.import_module(f"{__package__}.{modulo}")
        obj = m.generar(ctx)
        obj.setdefault("generado_en", datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"))
        ctx["generados"][clave] = obj
        escribir(ctx["staging"] / NUEVOS[clave], obj)
        tiempos[clave] = round(time.monotonic() - inicio, 2)
        print(f"TG15 {NUEVOS[clave]} listo en {tiempos[clave]} s", flush=True)
    return tiempos
