# 1. Introducción y datos

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Fabrizio Huaytalla · **Corrida:** 2026-12-10

El Grupo D extendió la línea base *Investing AI* (W14) con cuatro misiones de la especificación W15: noticias de varias fuentes (M1), motores de sentimiento y señal de texto (M2), integración de la señal y despliegue de los modelos de los Temas 9 a 14 (M3), y clustering de carteras (M4).

Se trabajó con los 10 activos asignados al grupo: BVN, SCCO, BHP, FSM, B, AAPL, MSFT, NVDA, AMZN y GOOGL. La semilla fija es 2026. Los precios vienen del pipeline de datos reales (Yahoo Finance, 26 activos del universo, corte del 9 de diciembre de 2026). Las noticias y los mensajes de StockTwits se recolectaron el 10 de diciembre de 2026.

Toda cifra de este informe sale de un archivo publicado en `data_real/` (11 a 17) o de una salida `.txt` con fecha en `py/salidas/`. Cada resultado se compara con una referencia ingenua: tasa base, azar, persistencia, sector o red aleatoria. Material educativo: no es asesoría de inversión.

**Reparto real del trabajo.** El código, los datos y este informe los preparó Fabrizio Huaytalla con asistencia de IA. Los demás integrantes estudiaron una parte cada uno y la exponen en el video. Lo declaramos así para no atribuir a nadie un trabajo que no hizo.
