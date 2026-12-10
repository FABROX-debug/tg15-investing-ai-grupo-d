"""Extensiones TG15 del Grupo D: siete archivos nuevos en data_real/ (ver docs/CONTRATO_DATOS.md, «Extensiones TG15»).

Cada módulo expone generar(ctx) -> dict y no escribe archivos por su cuenta (salvo el historial diario, que lo
maneja texto_integracion). Los nombres son exactos: el validador ya no busca por prefijo, porque 11, 12 y 13
existen también en la base del profesor (watchlist, leaderboard, patrones)."""

ACTIVOS_GRUPO = ["BVN", "SCCO", "BHP", "FSM", "B", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]
SEMILLA = 2026
AVISO = "Material educativo del Grupo D (TG15). No es asesoría de inversión."

# clave interna -> nombre exacto del archivo en data_real/
NUEVOS = {
    "noticias": "11_noticias_calidad.json",
    "senal": "12_senal_texto.json",
    "carteras": "13_clustering_carteras.json",
    "t09": "14_clustering_activos.json",
    "t10": "15_series_tiempo.json",
    "t11": "16_grafo_correlacion.json",
    "t14": "17_interpretabilidad.json",
}
# Carpeta con el historial diario de la señal de texto: se conserva entre corridas, como cortes/
HISTORIAL = "historial_senal"
