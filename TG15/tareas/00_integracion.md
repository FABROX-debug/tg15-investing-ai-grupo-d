# Ficha 0 · Integración, entrega y grabación

**Responsable:** Fabrizio Huaytalla · **Rama:** `integracion` (una rama por cambio grande, por ejemplo `integracion-esqueleto`)

Tu trabajo es que las ocho partes terminen en **un solo sistema publicado que funciona**, con QA en verde, y que la entrega salga completa. No programas un módulo propio. Armas la base para que nadie choque, unes los PR y produces el informe, el zip y el video.

## 1. Hoy (jueves 10/12)

- [ ] Invitar a los 8 al repo: *Settings → Collaborators → Add people*, con el usuario de GitHub de cada uno. Rol: *Write*.
- [ ] Escribirle al profesor: el grupo no entregó el 9/12, ¿acepta la entrega tarde y hasta cuándo?
- [ ] En la misma consulta: la Tabla 1 de la especificación pide una **«invitación de verificación»**. Preguntar si quiere que se invite a su cuenta de GitHub (`mbaernestocr-tech`) al repo.
- [ ] Mandar al grupo el enlace a `TG15/README.md` y pedir que cada uno lea su ficha.

## 2. Esqueleto técnico (viernes 11/12, después del examen)

Es lo más importante que haces. Con el esqueleto en `main`, cada uno solo llena **sus** archivos y no hay conflictos en los archivos compartidos. Hazlo en un solo PR (`integracion-esqueleto`) y únelo apenas QA salga en verde.

### 2.1 Páginas vacías registradas

Crea estas páginas copiando la estructura de `clasificacion.html` (contenedores vacíos con `data-i18n`). Cada `js/<modulo>.js` sigue el patrón de `js/clasificacion.js` y por ahora solo muestra un texto «En construcción» leído de i18n.

| Página | JS | Bloque de la navegación | Dueño |
|---|---|---|---|
| `noticias.html` | `js/noticias.js` | nuevo bloque «texto» | Franco |
| `sentimiento.html` | `js/sentimiento.js` | «texto» | Renzo |
| `senal_texto.html` | `js/senal_texto.js` | «texto» | Leonardo |
| `clustering_carteras.html` | `js/clustering_carteras.js` | «cartera» | Hilton |
| `clustering_activos.html` | `js/clustering_activos.js` | «modelos» | Yosef |
| `grafo_correlacion.html` | `js/grafo_correlacion.js` | «modelos» | Yosef |
| `series_tiempo.html` | `js/series_tiempo.js` | «modelos» | Jhan |
| `interpretabilidad.html` | `js/interpretabilidad.js` | «modelos» | Leslie |

Kevin modifica `recomendaciones.html` y `js/recomendaciones.js`, que ya existen. Jhan revisa `regresion.html` y Leslie `clasificacion.html`, que también existen.

Regístralas donde lo pide el README de la raíz («Cómo extender el sistema con un módulo nuevo»):

- [ ] `js/common.js`: tablas `PAGES` y `NAVEGACION` (bloque nuevo «texto» entre «modelos» y «recomendaciones», por ejemplo).
- [ ] `sw.js`: listas `PAGINAS` y `CODIGO`.
- [ ] `locales/es-PE.json` y `locales/en-US.json`: el título de cada página y **un bloque de claves por página** (`noticias.*`, `sentimiento.*`, …) para que cada dueño agregue ahí sus textos sin chocar con otro.

Las pruebas de PWA e i18n fallan si algo queda sin registrar. Si fallan en el esqueleto, falta un registro.

### 2.2 Módulos del pipeline vacíos

Crea en `pipeline/` un archivo por módulo, cada uno con una función que devuelva un diccionario mínimo que pase el validador. Regístralos en `pipeline/ejecutar.py` para que se escriban en la carpeta de publicación.

| Módulo | Escribe | Dueño |
|---|---|---|
| `pipeline/texto_noticias.py` | `11_noticias_calidad.json` | Franco |
| `pipeline/texto_motores.py` | bloque `motores` dentro de `12_senal_texto.json` | Renzo |
| `pipeline/texto_senal.py` | arma `12_senal_texto.json` completo | Leonardo |
| `pipeline/texto_integracion.py` | bloque `integracion` de `12_senal_texto.json` y la instantánea diaria | Kevin |
| `pipeline/clustering_carteras.py` | `13_clustering_carteras.json` | Hilton |
| `pipeline/t09_clustering_activos.py` | `14_clustering_activos.json` | Yosef |
| `pipeline/t11_grafo_correlacion.py` | `16_grafo_correlacion.json` | Yosef |
| `pipeline/t10_series_tiempo.py` | `15_series_tiempo.json` | Jhan |
| `pipeline/t14_interpretabilidad.py` | `17_interpretabilidad.json` | Leslie |

Los nombres 11, 12 y 13 los fija la especificación. Del 14 al 17 son propuesta nuestra; si los cambias, actualiza esta tabla y las fichas.

### 2.3 Tres trampas de la línea base que hay que arreglar en el esqueleto

Las encontré leyendo el código. Si no se arreglan, el sistema se rompe solo:

1. **El validador busca por prefijo.** `tools/validar_contrato.py` hace `glob('11_*.json')` (y así del 01 al 13) y exige que haya **exactamente uno**. En `data_real/` ya existen `11_watchlist_alertas_portafolio_demo.json`, `12_leaderboard_liga.json` y `13_patrones_y_parametros.json`. Apenas aparezca `11_noticias_calidad.json`, falla con «Archivo 11 ausente o duplicado». Hay que cambiarlo para que busque por **nombre exacto** y agregar validaciones mínimas de los 7 archivos nuevos. El resumen final del validador dice `'archivos': 13`: actualízalo.
2. **El pipeline reemplaza `data_real/` completo.** `pipeline/ejecutar.py` arma todo en una carpeta temporal y luego la pone en lugar de `data_real/`. Solo conserva `cortes/` en modo diario. Cualquier JSON que no genere el pipeline **desaparece en la siguiente corrida** (lunes a viernes a las 17:15 de Lima). Por eso todo JSON nuevo sale de un módulo registrado en `ejecutar.py`. Además, el **historial diario de la señal** (`data_real/historial_senal/`, lo arma Kevin) hay que copiarlo igual que `cortes/`, o se pierde cada día.
3. **`ARCHIVOS` usa claves `'01'` a `'13'`.** Está en `pipeline/mercado.py`. Las claves `'11'`, `'12'` y `'13'` ya están ocupadas. Agrega los archivos nuevos con claves distintas (por ejemplo `'noticias'`, `'senal'`, `'carteras'`, `'t09'`, `'t10'`, `'t11'`, `'t14'`).

### 2.4 QA ya llega en rojo desde la plantilla

El repo se copió con QA fallando en `tests/datos/test_cortes.py`. El índice `data_real/cortes/index.json` tiene los 12 cortes mensuales de noviembre de 2025 a octubre de 2026, y la prueba espera de diciembre de 2025 a noviembre de 2026. El repo del profesor tiene el mismo fallo.

Se arregla regenerando los cortes: *Actions → Actualizar datos reales → Run workflow → modo `cortes`*. El 10/12 a las 17:00 lo intenté y falló porque Yahoo devolvió datos incoherentes de EPU (`EPU: OHLC incoherente`); es un problema pasajero de la descarga. Vuelve a lanzarlo después del cierre del mercado (desde las 17:30 de Lima) y revisa que QA quede en verde **antes** del esqueleto. Si no, todos los PR saldrán en rojo por algo que no es suyo.

### 2.5 Contrato y dependencias

- [ ] `docs/CONTRATO_DATOS.md`: sección nueva «Extensiones TG15 Grupo D» con los 7 archivos. Las fichas de cada uno traen una propuesta de campos; acuerda el esquema final con cada dueño.
- [ ] `pipeline/requirements.txt`: agrega las librerías que pidan (probables: `vaderSentiment`, `transformers`, `feedparser`, `networkx`, `statsmodels` o `arch`, `shap`). QA y el workflow instalan desde ese archivo. Cuidado con el tiempo: el workflow tiene un límite de 240 minutos. `data_real/` tiene un presupuesto de 15 MB.
- [ ] Versiones de las librerías anotadas para el informe.

### 2.6 Cierre del esqueleto

- [ ] QA en verde en el PR del esqueleto. Únelo.
- [ ] Avisa en el grupo: «ya pueden crear sus ramas desde `main`».

## 3. Sábado y domingo: integrar

- [ ] Revisa cada PR: que cumpla las reglas del [README](../README.md#reglas-que-no-se-negocian) (nada a mano en `data_real/`, nada de cifras a mano, referencia ingenua visible, aviso educativo, SUBE/BAJA con símbolo).
- [ ] Une solo con QA en verde. Si dos PR chocan, resuelve tú el conflicto o pide al dueño que actualice su rama.
- [ ] Después de unir los módulos de Python, corre el workflow: *Actions → Actualizar datos reales → Run workflow → `diario`*. La primera vez puede tardar. Revisa que publique los JSON nuevos.
- [ ] Domingo 23:00: todo en `main`, sitio actualizado.

## 4. Lunes: informe, evidencias, zip y entrega

- [ ] README de la raíz: cambia las URLs del profesor por las del grupo. Lo pide la guía de la línea base.
- [ ] Evidencias en `TG15/entrega/TG15_GrupoD/evidencias/`: Actions en verde, QA en verde y una captura por página (si alguien no subió la suya).
- [ ] Informe: junta las secciones de `TG15/entrega/TG15_GrupoD/informe/secciones/` en `TG15_GrupoD_Informe.docx` con la portada del TG14. **Máximo 15 páginas.** Franco lo revisa antes de entregar.
- [ ] `contrato/`: copia de los JSON 11, 12 y 13 del sitio publicado y la salida de `python tools/validar_contrato.py data_real --modo real`.
- [ ] `py/`: copia de los módulos nuevos de `pipeline/` y sus salidas `.txt` con fecha.
- [ ] Revisa que el zip **no tenga datos personales ni secretos**.
- [ ] Arma `TG15_GrupoD.zip`.

## 5. Video

Ver [VIDEO.md](../VIDEO.md). Tú abres la reunión, la grabas, la subes a YouTube como **no listado** y hablas en dos bloques:

- **0:00–1:00 · Arquitectura general.** Presentas al grupo y los 10 activos. Explicas cómo viajan los datos: Python en GitHub Actions → JSON con contrato y validador → sitio en GitHub Pages. Muestras Actions y QA en verde.
- **8:00–9:00 · Reparto y aprendizajes.** Muestras la tabla del reparto, dices un aprendizaje del grupo y cierras con el aviso de que no es asesoría de inversión.

## 6. Entrega (lunes 14/12, 23:59, o la fecha que dé el profesor)

- [ ] Classroom, pregunta **W15.Specs**: la URL del repo del grupo. Adjunta también lo que pide la especificación: URL del sitio, URL del video y el zip.
- [ ] Tabla del profesor, fila **Eq.D**: repo, demo (sitio) y video.
- [ ] Si el profesor lo pidió, invitar su cuenta al repo.

## Tu sección del informe

`01_introduccion.md` (activos, datos, semilla, versiones y regla de honestidad), `02_arquitectura.md` (junto con Renzo) y `07_limites_conclusiones.md` (junto con Leslie). Ver [`informe/`](../entrega/TG15_GrupoD/informe/).

## Terminado cuando

- [ ] El sitio publicado muestra todas las páginas nuevas, sin errores en la consola.
- [ ] QA en verde en `main`.
- [ ] El workflow de datos corre sin fallar y publica los 7 JSON nuevos.
- [ ] El zip tiene las 6 carpetas completas.
- [ ] El video dura entre 8 y 10 minutos y está subido como no listado.
- [ ] La entrega está en Classroom y la fila Eq.D está llena.
