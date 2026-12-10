# 3. Misión 1 · Noticias de varias fuentes

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Franco Matos · **Corrida:** 2026-12-10 · **Salida:** `data_real/11_noticias_calidad.json`

## Qué se hizo
Se adaptó el recolector del profesor (CC BY 4.0) a los 10 activos del grupo y se agregaron dos fuentes nuevas: Mining.com RSS (relevante para las 5 mineras) y Nasdaq RSS por activo. Antes de usarlas se leyó su `robots.txt`; Mining.com solo bloquea `/wp-admin/`, `/?s=` y `/search/`. Cada consulta que falla queda en el registro con su error y la recolección sigue con las demás fuentes.

La deduplicación compara dos reglas: la de la guía (título normalizado por activo) y la del grupo, que quita casi duplicados (coseno > 0,9 sobre TF-IDF sin `min_df`, dentro de cada activo). Un activo con menos de 20 documentos únicos se marca con «baja confianza».

## Resultados
| Medida | Nuestro resultado | Referencia | ¿La supera? |
|---|---|---|---|
| Documentos únicos | 704 de 728 crudos | 708 con solo la regla de título | El coseno quita 4 más |
| Fuentes con datos | 10 de 12 | mínimo de la guía: 5 | Sí |
| Activos con baja confianza | 0 de 10 (mínimo BVN, 44) | umbral: 20 | Sí |

Figura 2. Página *Noticias y calidad* del sitio publicado.

## Preguntas T3
**M1-1. ¿Qué fuente falló o devolvió pocos documentos?** Nasdaq RSS falló en las 10 consultas (se agotó el tiempo de lectura, incluso para su `robots.txt`) y GDELT devolvió HTTP 429 en las 5. Las dos quedan en el registro con su error y la tabla de fuentes las muestra como «Falló». Mining.com respondió, pero aportó solo 2 documentos. StockTwits falló en 8 de 10 consultas (403).

**M1-2. ¿Cuántos casi duplicados quitó el coseno que no quitó el título?** Fueron 4. Ejemplos: en GOOGL, «Prediction: This Will Be Alphabet's Stock Price *at* the End of 2027» frente a la misma frase con «*by*» (coseno 0,91); en NVDA, «Nscale Pauses Anthropic Data-Center Work *over* Financing Holdup» frente a la versión con «*Amid*» (0,90).

**M1-3. ¿Qué activo tiene menos cobertura y qué consecuencia tiene?** BVN tiene 44 documentos únicos de solo 3 fuentes, y el 84,6 % de los de la última semana viene de Google News. Su señal de texto (0,505) queda casi en la mediana y depende de un solo agregador, así que es la más frágil del grupo.

**M1-4. ¿Qué parte de los últimos 7 días es de una sola fuente?** El 35,9 % de los 457 documentos recientes viene de Google News RSS. El riesgo es que un solo agregador decida qué titulares entran: su sesgo editorial o una caída del servicio movería la señal de todos los activos a la vez.

## Límites
Es una sola foto del día; la API de StockTwits casi no respondió. Las fechas de algunas fuentes son las de publicación del agregador.
