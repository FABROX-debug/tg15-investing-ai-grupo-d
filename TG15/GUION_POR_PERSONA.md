# Guion por persona · video TG15 Grupo D

Cada bloque dice **qué abrir**, **qué hacer en pantalla** y **qué decir**. Las cifras son de la corrida del 10 de diciembre de 2026. Si el sitio muestra otra cifra, porque el pipeline volvió a correr, **di la que se ve en pantalla**.

No leas: apréndete las ideas y dilas con tus palabras. Sitio: https://fabrox-debug.github.io/tg15-investing-ai-grupo-d/. Las páginas TG15 usan datos reales; para la de Recomendaciones, pulsa **«Reales · Yahoo»** arriba.

**Reparto real (dilo tal cual si te preguntan):** el sistema lo programó Fabrizio con asistencia de IA, y eso está declarado en `hpe/registro_IA.md`. Cada integrante estudió su parte para explicarla.

---

## Fabrizio · 0:00–1:00 · Arquitectura general
**Pantalla:** portada → menú lateral, bloque «Texto» y las páginas nuevas → GitHub, pestaña Actions, la corrida «Actualizar datos reales» en verde.
- Somos el Grupo D. Trabajamos con 10 activos: 5 mineras (BVN, SCCO, BHP, FSM y B) y 5 tecnológicas (AAPL, MSFT, NVDA, AMZN y GOOGL).
- Los datos viajan así: Python corre en GitHub Actions cada día hábil, genera archivos JSON con contrato y los publica en GitHub Pages.
- Sumamos siete archivos nuevos (del 11 al 17) y un validador. Si un archivo viene mal, no se publica nada.
- Los modelos de texto pesados (FinBERT y RoBERTa) se corren en local y se guardan con fecha, porque no caben en Actions cada día.

## Renzo · 1:00–2:00 · Componentes y motores
**Pantalla:** diagrama `uml/M2_UML_Componentes.png` → página **Motores de sentimiento**.
- Hay cinco motores: VADER, Loughran-McDonald, FinBERT, un LLM pequeño (Qwen) y nuestro quinto motor, Twitter-RoBERTa.
- Se compararon con la etiqueta que el propio autor puso en StockTwits: 289 mensajes. La referencia es la tasa base, 0,737.
- Recomendamos RoBERTa: exactitud balanceada 0,777, opina en el 61 % de los mensajes y tarda 50 ms por mensaje. FinBERT opina solo en el 28 %.
- En 62 mensajes los motores se contradicen. En esos casos el sistema usa solo el motor recomendado y lo muestra como advertencia.
- El diagrama tiene el registro de validación prospectiva: cada día se guarda la señal para compararla después.

## Franco · 2:00–2:40 · Noticias y calidad
**Pantalla:** página **Noticias y calidad**; baja hasta «Fuentes consultadas» y «Deduplicación».
- Juntamos 728 documentos de 10 fuentes; quedan 704 únicos.
- Agregamos Mining.com, útil para las mineras, y Nasdaq. Nasdaq falló en las 10 consultas y queda registrado; GDELT dio error 429.
- Comparamos dos formas de quitar duplicados: por título y por parecido de texto (coseno mayor que 0,9). La segunda quitó 4 que la primera no veía, como el mismo titular de Alphabet con «at» y con «by».
- Ningún activo quedó con baja confianza. El que tiene menos documentos es BVN, con 44, casi todos de Google News.

## Leonardo · 2:40–3:20 · Señal de texto
**Pantalla:** página **Señal de texto**: resumen, tabla del clasificador y tabla con K = 3, 10 y 30.
- Entrenamos con división cronológica: lo antiguo para entrenar y lo reciente para probar.
- El AUC es 0,545, con intervalo de 0,42 a 0,66. Como el intervalo incluye 0,5, hoy la señal no se distingue del azar, y la página lo dice.
- Quitar las palabras del activo no cambia el AUC, porque el modelo elegido solo usa los léxicos.
- Encoger con K = 3, 10 o 30 no cambia ningún voto: cada activo tiene muchos titulares.
- Todavía no hay validación prospectiva. Para afirmar que predice el precio harían falta meses de señales diarias guardadas.

## Kevin · 3:20–4:00 · Recomendación con cuatro señales
**Pantalla:** **Recomendaciones** en modo «Reales» → tarjeta de **BHP** → abre «La regla, con sus cifras».
- Antes había tres señales y ahora hay cuatro: se sumó el texto.
- SUBE con 3 o 4 votos y BAJA con 0 o 1. En un empate de 2 a 2 deciden los clasificadores, con fuerza baja.
- Muestra BHP: «2 de 4 señales». Con tres señales era BAJA, y el texto lo cambió a SUBE. Es el único de los 10 que cambió.
- Prueba de permutación con 2000 barajadas: una señal al azar cambia en promedio 0,51 recomendaciones y el valor p es 0,51, así que el efecto no se distingue del azar.

## Hilton · 4:00–5:00 · Clustering de carteras
**Pantalla:** página **Clustering de carteras**. Elige «Agresivo» → **Enviar** → **Comparar las carteras** → **Descargar reporte (.txt)**. Todo se puede hacer con el teclado (Tab y Enter).
- Con Enviar, la cartera elegida se agrupa por correlación, se corta el árbol en 0,5 y salen las métricas con su lectura.
- La menos diversificada es Agresivo: ENC 3,09, y sus dos mayores grupos suman el 76 % del peso.
- Moderado y Markowitz son casi iguales: la distancia entre sus pesos es 0,157.
- Nuestra quinta cartera reparte pesos iguales entre los 26 activos y sirve de referencia.
- Si cambias el corte a 0,7, casi todo queda en 1 o 2 grupos y ya no se distinguen. La silueta es baja (0,05 a 0,17), así que el reporte describe la cartera, no la certifica.

## Yosef · 5:00–6:00 · Clustering de activos y grafo (Temas 9 y 11)
**Pantalla:** **Clustering de activos**, con el dendrograma y la tabla de grupos → **Grafo de correlación**, con la red y la tabla de centralidad.
- Con el método de Ward salieron 8 grupos: las mineras van juntas, las tecnológicas grandes se reparten y los sectores defensivos forman otro grupo.
- La silueta es 0,18, frente a −0,03 si se agrupa por sector. Supera la referencia.
- En el grafo hay arista si la correlación es de al menos 0,5. Su agrupamiento es 0,63, frente a 0,28 en mil redes al azar. También la supera.
- Los activos más centrales son SPY, SCCO y BHP. AAPL y MSFT quedan aisladas.

## Jhan · 6:00–7:00 · Pronósticos (Temas 10 y 12)
**Pantalla:** **Series de tiempo**: elige BVN y después AAPL; baja hasta la tabla de los modelos del sistema.
- Usamos un ARIMA por activo, comparado con la persistencia, que repite el último precio.
- Solo 2 de 10 activos le ganan a la persistencia (AAPL y MSFT). En promedio el error es 8 % peor.
- De los 18 modelos de regresión del sistema, solo 8 le ganan a la persistencia.
- Es normal: el precio a 30 días es casi impredecible, y por eso el sistema no promete predecir precios.

## Leslie · 7:00–8:00 · Interpretabilidad, deriva y límites (Temas 13 y 14)
**Pantalla:** **Interpretabilidad y monitoreo**: la tabla de importancias, luego el semáforo y luego la tabla de clasificadores.
- Comparamos la importancia que da el bosque con la de permutación: Spearman −0,14. No coinciden, así que la explicación propia del modelo no es confiable.
- El semáforo PSI marca «revisar»: 9 de 19 variables cambiaron en las últimas 60 sesiones. Los modelos deberían reentrenarse.
- Solo 4 de los 18 clasificadores superan la tasa base de 0,56.
- Faltó la validación prospectiva: hacen falta semanas de historial diario.

## Fabrizio · 8:00–9:00 · Reparto y aprendizajes
**Pantalla:** el informe o esta guía.
- Reparto: yo programé el sistema con asistencia de IA, declarada en el registro, y cada compañero estudió y explicó una parte.
- Aprendizaje: comparar siempre con una referencia ingenua. Lo que supera la suya es la estructura (clustering, grafo y diversificación); la predicción y la señal de texto no.
- Cierre: «Este sistema es educativo y no es asesoría de inversión».
