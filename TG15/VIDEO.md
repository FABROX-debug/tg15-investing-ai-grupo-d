# Video expositivo TG15 · Grupo D

**Duración:** entre 8 y 10 minutos (apuntamos a 9). **Hablan los 9.** **Sin IA generativa.**

## Quién graba

| Rol | Quién | Qué hace |
|---|---|---|
| **Anfitrión y grabación** | **Fabrizio Huaytalla** | Crea la reunión de Google Meet o Zoom y graba la pantalla con **OBS Studio** (gratis). La grabación de Zoom también sirve. Controla el tiempo, edita solo los cortes del inicio y del final, y lo sube a YouTube como **no listado**. |
| **Grabación de respaldo** | **Franco Matos** | Graba al mismo tiempo desde su computadora (OBS o la grabadora de Windows, `Win + Alt + R`). Si la de Fabrizio falla, se usa la suya. |
| **Cronómetro** | **Leslie Diaz** | Tiene a la vista el cronómetro y el guion. Si alguien pasa de su tiempo por más de 15 segundos, le avisa por el chat. |

## Reglas del video (de la rúbrica)

- **Se ve y se oye a los integrantes:** cada uno habla con su **cámara encendida** mientras **comparte su pantalla** con el sitio publicado.
- **Nada de IA generativa:** sin voz sintética, sin avatares y sin videos hechos con Gemini, NotebookLM, etc. Si hay una sola parte con IA, el criterio vale 0.
- **Demo en vivo, sin cortes que oculten fallas:** se usa el **sitio publicado** (https://fabrox-debug.github.io/tg15-investing-ai-grupo-d/), no `localhost` ni capturas fijas. Si algo falla en vivo, se dice y se sigue.
- **Audio claro:** usa audífonos con micrófono. Silencia el micrófono cuando no te toque hablar.
- **Tiempo:** menos de 8 o más de 10 minutos baja puntos.

Pesos de la rúbrica del video: arquitectura 40 %, demo operando el sitio 40 % y claridad y tiempo 20 %.

## Guion

| Tiempo | Quién | Parte | Qué se ve en pantalla | Qué dice (idea, no leer) |
|---|---|---|---|---|
| 0:00–1:00 | **Fabrizio** | 1 · Arquitectura general | Portada del sitio, luego GitHub Actions con QA en verde | Grupo D y los 10 activos (5 mineras y 5 tecnológicas). Cómo viajan los datos: Python en GitHub Actions → JSON con contrato y validador → sitio en GitHub Pages. Si el validador falla, no se publica. |
| 1:00–2:00 | **Renzo** | 1 · Arquitectura: componentes | Diagrama de componentes (PNG) a pantalla completa | Componentes: fuentes, 5 motores, señal de texto, recomendación, clustering. El quinto motor y el registro de validación prospectiva conectado al historial diario. |
| 2:00–2:40 | **Franco** | 2 · Demo: noticias y calidad | `noticias.html` | Fuentes usadas, la nueva y la que falló. Tabla de calidad: un activo en «baja confianza». Cuántos documentos quitó la regla de casi duplicados. |
| 2:40–3:20 | **Leonardo** | 2 · Demo: señal de texto | `senal_texto.html` | Señal de cada activo frente a la mediana 0,5. AUC con intervalo y tasa base. Cuánto cae el AUC sin las palabras del activo. Sin validación prospectiva todavía. |
| 3:20–4:00 | **Kevin** | 2 · Demo: recomendación con fuerza | `recomendaciones.html` | Regla de 4 señales. Un activo con su fuerza («3 de 4»). Cuántos cambiaron con el texto. Qué dijo la permutación. |
| 4:00–5:00 | **Hilton** | 2 · Demo: «Enviar» y «Comparar» | `clustering_carteras.html` | Elige Agresivo → «Enviar» → métricas y grupos → «Comparar las carteras» (las 4 del sistema y la quinta del grupo) → cuál está más concentrada → «Descargar reporte (.txt)». |
| 5:00–6:00 | **Yosef** | 2 · Demo: modelos T9 y T11 | `clustering_activos.html` y `grafo_correlacion.html` | Grupos de activos frente a sectores (ARI). Activo más central y comparación con la red aleatoria. |
| 6:00–7:00 | **Jhan** | 3 · Honestidad: pronósticos | `series_tiempo.html` y `regresion.html` | Qué modelos no le ganan a la persistencia y por qué es normal. El sistema no afirma predecir precios. |
| 7:00–8:00 | **Leslie** | 3 · Honestidad: modelos y límites | `interpretabilidad.html` y la tabla de modelos del informe | Semáforo de monitoreo. Qué modelos superan su referencia y cuáles no. Cuál faltó y por qué. Falta validación prospectiva: hacen falta semanas de historial diario. |
| 8:00–9:00 | **Fabrizio** | 4 · Reparto y aprendizajes | Tabla del reparto (`TG15/README.md`) | Reparto real: Fabrizio programó el sistema con asistencia de IA (declarada en `hpe/`) y cada integrante estudió y expone una parte. Un aprendizaje del grupo. «Este sistema es educativo y no es asesoría de inversión». |

La especificación sugiere 2 minutos de arquitectura, 4 de demo, 2 de honestidad y 1 de reparto. El guion cumple eso: Yosef suma un minuto a la demo y el total queda en 9.

## Cómo preparar tu parte

**Qué decir:** estudia tu página en el sitio y explica sus cifras con tus palabras.


1. Escribe en 4 o 5 puntos lo que vas a decir. **No leas un texto**: se nota y baja la claridad.
2. Ten abiertas, antes de empezar, las páginas del sitio publicado que vas a mostrar, en pestañas, con el zoom del navegador al 110–125 %.
3. Practica tu parte con cronómetro al menos dos veces.
4. Cierra notificaciones (WhatsApp Web, correo). Que no aparezcan datos personales en la pantalla: barra de favoritos, otras pestañas, correo.
5. Conéctate 10 minutos antes.

## Grabación (hoy, apenas el sitio esté completo)

| Paso | Qué |
|---|---|
| 1 | Fabrizio avisa en el grupo que el sitio está completo y pasa el enlace de Meet. |
| 2 | **Ensayo completo**, cronometrado. Se corrigen tiempos y transiciones. |
| 3 | Se arregla lo que falló en el ensayo (si es del sitio, lo ve Fabrizio). |
| 4 | **Grabación.** Una sola toma de corrido; si sale mal, se repite completa. Máximo 3 tomas. |
| 5 | Fabrizio corta el inicio y el final y lo sube a YouTube como **no listado**. Título: «TG15 Grupo D · Investing AI · Minería de Datos». |
| 6 | Fabrizio pasa el enlace al grupo. Cada uno revisa que se vea y se oiga su parte. |

## Lista de verificación antes de subir

- [ ] Dura entre 8:00 y 10:00.
- [ ] Hablan los 9 y se les ve con cámara.
- [ ] Todo es el sitio publicado en vivo (se ve la URL `fabrox-debug.github.io`).
- [ ] Se ven las cuatro demos que pide el profesor: noticias y calidad, señal de texto, recomendación con fuerza, «Enviar» al clustering y comparación de las cuatro.
- [ ] Hay bloque de honestidad: validación prospectiva y modelos que no superan su referencia.
- [ ] Se dice el aviso de que no es asesoría de inversión.
- [ ] No hay voces ni imágenes generadas con IA.
- [ ] No se ven datos personales (correos, códigos, teléfonos).
- [ ] Está como **no listado** y el enlace abre sin iniciar sesión.

## Si alguien no puede conectarse a la grabación

- Graba su parte **el mismo día**, con cámara y pantalla, del mismo largo y sobre el sitio publicado.
- Fabrizio la pega en su lugar del guion, como un corte limpio, sin ocultar fallas.
- **Avisa apenas lo sepas** para coordinarlo.
