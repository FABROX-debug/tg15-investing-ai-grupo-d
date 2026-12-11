# Guion por persona · video TG15 Grupo D

Cada bloque dice **qué abrir**, **qué hacer en pantalla** y **qué decir**. Las cifras son de la publicación del bot del 10 de diciembre de 2026 (datos al cierre de ese día). Si el sitio muestra otra cifra porque el pipeline volvió a correr, **di la que se ve en pantalla**.

No leas: apréndete las ideas y dilas con tus palabras. Sitio: https://fabrox-debug.github.io/tg15-investing-ai-grupo-d/. Las páginas TG15 usan siempre datos reales; en Recomendaciones pulsa **«Reales · Yahoo»** arriba.

**Cómo grabar:** Clipchamp (viene en Windows 11) → Crear un video → Grabar y crear → Pantalla y cámara. Cámara encendida, voz propia, nada hecho con IA, sin correos ni datos personales en pantalla. Empieza con «Hola, soy (nombre), del Grupo D». Guarda en MP4 con el número y tu nombre: `03_Franco.mp4`.

**Las diez empresas:** mineras: Compañía de Minas Buenaventura (BVN), Southern Copper (SCCO), BHP Group (BHP), Fortuna Mining (FSM) y Barrick Mining (B). Tecnológicas: Apple (AAPL), Microsoft (MSFT), NVIDIA (NVDA), Amazon (AMZN) y Alphabet, la empresa de Google (GOOGL).

| Clip | Quién | Tema | Duración |
|---|---|---|---|
| 01 | Fabrizio | Arquitectura | 60 s |
| 02 | Renzo | Motores de sentimiento | 60 s |
| 03 | Franco | Noticias y calidad | 40 s |
| 04 | Leonardo | Señal de texto | 40 s |
| 05 | Kevin | Recomendación con cuatro señales | 40 s |
| 06 | Hilton | Clustering de carteras | 60 s |
| 07 | Yosef | Clustering de activos y grafo | 60 s |
| 08 | Jhan | Series de tiempo | 60 s |
| 09 | Leslie | Interpretabilidad y deriva | 60 s |
| 10 | Fabrizio | Cierre | 40 s |

---

## 01 · Fabrizio · Arquitectura
**Pantalla:** portada → botón **Módulos** (arriba a la izquierda) con las páginas nuevas → GitHub, pestaña **Actions**, la corrida «Actualizar datos reales» en verde.
- Somos el Grupo D y este es nuestro sistema Investing AI para el TG15. Trabajamos con diez empresas: cinco mineras (Buenaventura, Southern Copper, BHP Group, Fortuna Mining y Barrick Mining) y cinco tecnológicas (Apple, Microsoft, NVIDIA, Amazon y Alphabet).
- Sumamos ocho páginas: noticias, motores de sentimiento, señal de texto, clustering de carteras y de activos, grafo de correlación, series de tiempo e interpretabilidad.
- Los datos viajan así: Python corre en GitHub Actions cada día hábil, genera archivos JSON con contrato y los publica en GitHub Pages. Sumamos siete archivos nuevos y un validador: si un archivo viene mal, no se publica nada.
- Los modelos de texto pesados, como FinBERT y RoBERTa, se corren en local y se guardan con fecha, porque no caben en Actions cada día.

## 02 · Renzo · Motores de sentimiento
**Pantalla:** el diagrama `TG15/entrega/TG15_GrupoD/uml/M2_UML_Componentes.png` del repositorio → página **Motores de sentimiento** (`sentimiento.html`).
- Hay cinco motores: VADER, Loughran-McDonald, FinBERT, un modelo de lenguaje pequeño (Qwen) y nuestro quinto motor, Twitter-RoBERTa.
- Se compararon con la etiqueta que el propio autor puso en StockTwits: 289 mensajes. La referencia es la tasa base, 0,737.
- Recomendamos RoBERTa: exactitud balanceada 0,777, opina en el 61 % de los mensajes y es rápido. FinBERT acierta parecido, pero opina solo en el 28 %.
- En 62 mensajes los motores se contradicen. En esos casos el sistema usa solo el motor recomendado y lo avisa.
- El diagrama incluye el registro de validación prospectiva: cada día se guarda la señal para compararla después con lo que pasó.

## 03 · Franco · Noticias y calidad
**Pantalla:** página **Noticias y calidad** (`noticias.html`); baja hasta «Fuentes» y «Deduplicación».
- Juntamos 728 noticias de 10 fuentes; después de quitar las repetidas quedan 704 únicas.
- Agregamos fuentes nuevas, como Mining.com, útil para las mineras, y Nasdaq. Nasdaq y GDELT fallaron, y el sistema lo deja registrado en vez de ocultarlo.
- Probamos dos formas de quitar repetidas: por el título y por el parecido del texto (coseno mayor que 0,9). La segunda encontró 4 que la primera no veía.
- Ninguna empresa quedó con poca información. La que tiene menos es Buenaventura, con 44 noticias.

## 04 · Leonardo · Señal de texto
**Pantalla:** página **Señal de texto** (`senal_texto.html`): resumen, tabla del clasificador y tabla con K = 3, 10 y 30.
- Entrenamos con división cronológica: lo antiguo para entrenar y lo reciente para probar.
- El AUC es 0,545, con intervalo de 0,42 a 0,66. Como el intervalo incluye 0,5, hoy la señal no se distingue del azar, y la página lo dice.
- Quitar las palabras de cada empresa no cambia el AUC, porque el modelo elegido solo usa los léxicos.
- Encoger con K = 3, 10 o 30 no cambia ningún voto: cada empresa tiene muchos titulares.
- Todavía no hay validación prospectiva: para afirmar que predice el precio harían falta semanas de señales diarias guardadas.

## 05 · Kevin · Recomendación con cuatro señales
**Pantalla:** **Recomendaciones** (`recomendaciones.html`) → pulsa «Reales · Yahoo» → abre «La regla, con sus cifras» → baja a la tarjeta de **Barrick Mining (B)** y luego a la de **BHP Group**.
- Antes había tres señales (clasificadores, regresión y tendencia del último mes) y ahora hay cuatro: se sumó el texto.
- SUBE con 3 o 4 votos y BAJA con 0 o 1. En un empate de 2 a 2 deciden los clasificadores, y la fuerza queda baja.
- Barrick es un empate: los clasificadores y la regresión dicen SUBE; el último mes y el texto dicen BAJA. Desempatan los clasificadores, así que queda SUBE con fuerza baja.
- En BHP el texto suma a favor: 3 de 4 señales.
- Hoy el texto no cambia la recomendación de ninguna empresa. La prueba de permutación con 2000 barajadas da valor p de 1: el texto, por ahora, no mueve las decisiones.

## 06 · Hilton · Clustering de carteras
**Pantalla:** página **Clustering de carteras** (`clustering_carteras.html`). Elige «Agresivo» → **Enviar** → **Comparar las carteras** → **Descargar reporte (.txt)**. Todo se puede hacer con el teclado (Tab y Enter).
- Con Enviar, la cartera se agrupa por correlación, se corta el árbol en 0,5 y salen las métricas con su lectura.
- La menos diversificada es Agresivo: su número efectivo de grupos es 4,67 y sus dos grupos más grandes suman el 59 % del peso.
- Moderado y Markowitz son casi iguales: la distancia entre sus pesos es solo 0,098.
- Nuestra quinta cartera reparte pesos iguales entre los 26 activos y sirve de referencia.
- Con un corte de 0,7, todas quedan en 2 grupos y ya no se distinguen. La silueta es baja (0,08 a 0,17), así que el reporte describe la cartera, no la certifica.

## 07 · Yosef · Clustering de activos y grafo (temas 9 y 11)
**Pantalla:** **Clustering de activos** (`clustering_activos.html`), con el dendrograma y la tabla de grupos → **Grafo de correlación** (`grafo_correlacion.html`), con la red y la tabla de centralidad.
- Con el método de Ward salieron 8 grupos: las cinco mineras van juntas (con el ETF de Perú), NVIDIA va con Tesla y los índices, y los sectores defensivos forman otro grupo. Apple y Microsoft quedan solas.
- La silueta es 0,18, frente a −0,03 si se agrupa por sector. Supera la referencia.
- En el grafo hay arista si la correlación es de al menos 0,5. Su agrupamiento es 0,59, frente a 0,23 en mil redes al azar. También la supera.
- Los más centrales son SPY, QQQ, Southern Copper y BHP. Apple, Microsoft y el ETF de energía quedan aislados.

## 08 · Jhan · Series de tiempo (temas 10 y 12)
**Pantalla:** **Series de tiempo** (`series_tiempo.html`): elige Buenaventura (BVN) y después Apple (AAPL); baja hasta la tabla de los modelos del sistema.
- Usamos un ARIMA por empresa, comparado con la persistencia, que repite el último precio.
- Solo Apple le gana a la persistencia, con un error 23 % menor. En promedio, el ARIMA es 7 % peor.
- De los 18 modelos de regresión del sistema, solo 6 le ganan a la persistencia.
- Es normal: el precio a 30 días es casi impredecible, y por eso el sistema no promete predecir precios.

## 09 · Leslie · Interpretabilidad y deriva (temas 13 y 14)
**Pantalla:** **Interpretabilidad y monitoreo** (`interpretabilidad.html`): resumen → barras de importancia → semáforo PSI → tabla de clasificadores.
- Explicamos un bosque aleatorio de 200 árboles. Comparamos la importancia que da el propio modelo con la importancia por permutación, que es la referencia.
- El Spearman entre las dos es 0,234, por debajo de 0,5, y solo coinciden 2 de las 5 primeras. La explicación propia del modelo no es confiable.
- El semáforo compara el entrenamiento con las últimas 60 sesiones: 9 de 19 variables están en «revisar», sobre todo las del mercado (volatilidad y retorno del SPY, y el VIX). Los modelos deberían reentrenarse.
- La tasa base es 0,558 y solo 4 de los 18 clasificadores la superan.
- Faltó la validación prospectiva: hacen falta semanas de historial diario.

## 10 · Fabrizio · Cierre
**Pantalla:** la portada del sitio.
- El reparto y el uso de IA están detallados en el registro de la entrega. Cada compañero explicó la parte que estudió.
- Lo que aprendimos: siempre hay que comparar con una referencia simple, como repetir el último precio. Lo que la supera es la estructura (el clustering, el grafo y la diversificación); la predicción de precios y la señal de texto, no.
- «Este sistema es educativo y no es asesoría de inversión. Gracias.»

---

## Para unir el video
Ordena los clips del `01` al `10` (el número adelante los ordena solos) y únelos con Clipchamp o CapCut, sin música ni voz de IA. Debe durar de 8 a 10 minutos. Súbelo a YouTube como «No listado».
