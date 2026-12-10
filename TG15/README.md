# TG15 · Grupo D · Sistema Web Integrado Investing AI

Plan del proyecto final de Minería de Datos (Tema 15). Aquí está quién hace qué, para cuándo y cómo se entrega.
Cada integrante tiene una ficha en [`tareas/`](tareas/). Lee la tuya completa antes de empezar: dice qué archivos te tocan, qué entregas, qué preguntas respondes y qué dices en el video.

> **Cambio de reparto (10-dic-2026).** El sistema completo (pipeline, páginas, pruebas, informe y diagramas) lo construyó Fabrizio con asistencia de IA, declarada en [`entrega/TG15_GrupoD/hpe/registro_IA.md`](entrega/TG15_GrupoD/hpe/registro_IA.md). Cada integrante **estudia su parte y la expone en el video**: lo que debe decir, con las cifras, está en [`GUION_POR_PERSONA.md`](GUION_POR_PERSONA.md). Las fichas de [`tareas/`](tareas/) sirven ahora como guía de estudio de cada parte.

## Enlaces

| Qué | Dónde |
|---|---|
| Repositorio del grupo | https://github.com/FABROX-debug/tg15-investing-ai-grupo-d |
| Sitio publicado (GitHub Pages) | https://fabrox-debug.github.io/tg15-investing-ai-grupo-d/ |
| Especificación del trabajo (B03, PDF) | [26.12.04.DM.TG.v2P B03_Especificacion_Trabajo_Grupal_T15_InvestingAI.pdf](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/guias_pdf/26.12.04.DM.TG.v2P%20B03_Especificacion_Trabajo_Grupal_T15_InvestingAI.pdf) |
| Material del Lab 14: guías, notebooks, scripts, diagramas, datos de respaldo y sitio de referencia | https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14 |
| Línea base (de aquí se copió este repo) | https://github.com/mbaernestocr-tech/w14-investing-ai-linea-base |
| Tabla de proyectos del profesor (repo, sitio y video por equipo) | En Classroom, material «TABLA DE PROYECTOS» |

Antes de programar, lee el [`README.md`](../README.md) de la raíz, sobre todo «Qué se ejecuta dónde» y «Cómo extender el sistema con un módulo nuevo». También lee [`AGENTS.md`](../AGENTS.md): son las reglas del sistema.

## Plazo

**Todo se hace hoy.** La entrega oficial era el miércoles 9/12 a las 23:59 y ya pasó: se entrega apenas el sistema, el informe, el zip y el video estén listos. No hay cronograma por días; hay un **orden de trabajo** (más abajo) y cada uno avanza su parte en paralelo desde ya.

## Activos del grupo

Usamos los mismos 10 activos del TG14:

- **Mineras:** BVN, SCCO, BHP, FSM, B
- **Tecnológicas:** AAPL, MSFT, NVDA, AMZN, GOOGL

Los 10 están dentro de los 26 activos de la línea base. Cuando una guía dice «con los activos de su grupo», son estos 10. Cuando el sistema trabaja con los 26 (recomendaciones, carteras, clustering), se calcula con los 26 y se destacan los nuestros.

En Python, usa exactamente esto:

```python
ACTIVOS_GRUPO = ["BVN", "SCCO", "BHP", "FSM", "B", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]
SEMILLA = 2026
```

## Reparto

| # | Integrante | Parte | Entrega principal | Ficha |
|---|---|---|---|---|
| 0 | **Fabrizio Huaytalla** | Integración, entrega y grabación del video | Esqueleto técnico, QA en verde, sitio publicado, informe final, zip y entrega | [00_integracion.md](tareas/00_integracion.md) |
| 1 | **Franco Matos** | M1 · Noticias de varias fuentes | `11_noticias_calidad.json`, página `noticias.html`, diagrama de actividades | [01_M1_noticias.md](tareas/01_M1_noticias.md) |
| 2 | **Renzo Lozano** | M2-A · Motores de sentimiento | Comparación de 5 motores, página `sentimiento.html`, diagrama de componentes | [02_M2A_motores.md](tareas/02_M2A_motores.md) |
| 3 | **Leonardo Panta** | M2-B · Señal de texto | `12_senal_texto.json`, página `senal_texto.html` | [03_M2B_senal_texto.md](tareas/03_M2B_senal_texto.md) |
| 4 | **Kevin Mendoza** | M3-A · Señal de texto en la recomendación | Regla de 4 señales con fuerza, prueba de permutación, diagrama de secuencia | [04_M3A_recomendacion.md](tareas/04_M3A_recomendacion.md) |
| 5 | **Hilton Calderón** | M4 · Clustering de carteras con «Enviar» | `clustering_carteras.html`, `13_clustering_carteras.json`, diagrama de clases | [05_M4_clustering_carteras.md](tareas/05_M4_clustering_carteras.md) |
| 6 | **Yosef Vasquez** | M3-B · Modelos del curso: Tema 9 y Tema 11 | Clustering de activos y grafo de correlación, cada uno con JSON, página, prueba y referencia ingenua | [06_M3B_T09_T11.md](tareas/06_M3B_T09_T11.md) |
| 7 | **Jhan Reyes** | M3-B · Modelos del curso: Tema 10 y Tema 12 | Series de tiempo (nuevo) y regresión (revisar la existente) | [07_M3B_T10_T12.md](tareas/07_M3B_T10_T12.md) |
| 8 | **Leslie Diaz** | M3-B · Modelos del curso: Tema 13 y Tema 14 | Clasificación (revisar la existente) e interpretabilidad con semáforo (nuevo); tabla de modelos desplegados | [08_M3B_T13_T14.md](tareas/08_M3B_T13_T14.md) |

El reparto se armó según lo que cada uno hizo antes: Jhan y Yosef hicieron los labs de series de tiempo, Leonardo el TG11 de clasificación, Franco armó el informe y los diagramas del TG14 y Fabrizio los Lab 13 de interpretabilidad. Si alguien domina más JavaScript o Python que otro, cámbienlo **antes de empezar** y avísenle a Fabrizio para actualizar esta tabla.

Las fichas no reemplazan la especificación: si algo no está claro, manda el PDF del profesor.

## Orden de trabajo (todo hoy)

No hay horas fijas: cada paso empieza apenas termina el anterior. Avisa en el grupo cada vez que termines un paso.

| Paso | Qué | Quién |
|---|---|---|
| 1 | Aceptar la invitación de GitHub, clonar el repo y leer la ficha completa. | Todos |
| 2 | Subir el **esqueleto**: páginas y módulos vacíos ya registrados en la navegación, el service worker, los textos, el pipeline y el validador, para que nadie más toque archivos compartidos. Mientras tanto, los demás ya corren la guía o el notebook de su parte. | Fabrizio |
| 3 | Crear tu rama desde `main` (ya con el esqueleto) y correr tu parte con los 10 activos. | Todos |
| 4 | Publicar las noticias del grupo en `TG15/datos/` (las usan Renzo y Leonardo). **Es lo primero que se necesita.** | Franco |
| 5 | Cada módulo de Python genera su JSON, aunque la página no esté terminada. PR abierto en borrador. | Todos |
| 6 | `12_senal_texto.json` con la señal final (la usa la recomendación de Kevin). | Leonardo |
| 7 | Página terminada, pruebas pasando, diagrama `.puml` + PNG, respuestas T3 y sección del informe. PR listo para revisar. | Todos |
| 8 | Todo unido en `main` y datos regenerados con el workflow. Sitio completo publicado. | Fabrizio |
| 9 | Cada uno revisa sus cifras en el sitio y en el informe. | Todos |
| 10 | Ensayo corto y grabación del video por Meet (ver [VIDEO.md](VIDEO.md)). | Todos |
| 11 | Informe, zip, entrega en Classroom y fila Eq.D en la tabla del profesor. | Fabrizio |

## Quién espera a quién

- **Renzo y Leonardo** empiezan con los datos de respaldo del profesor ([`datos/`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/datos) del Lab 14) y cambian a las noticias del grupo cuando Franco las publique. La corrida final tiene que ser con datos del grupo.
- **Kevin** necesita la señal de texto de Leonardo. Mientras tanto programa con `datos/26.12.04.G4_senal_texto.json` del profesor y al final cambia al archivo del grupo.
- **Hilton, Yosef, Jhan y Leslie** no dependen de nadie: usan datos que ya están en `data_real/` (correlaciones, carteras, precios y modelos).
- **El informe, el zip y el video** dependen de todos. Si te vas a atrasar, avisa en el grupo apenas lo sepas.

## Cómo trabajamos en el repo

1. Acepta la invitación de GitHub que te llega al correo.
2. Clona el repo:
   ```bash
   git clone https://github.com/FABROX-debug/tg15-investing-ai-grupo-d.git
   cd tg15-investing-ai-grupo-d
   ```
3. Crea tu rama (el nombre está en tu ficha), por ejemplo `git switch -c m1-noticias`.
4. Haz commits chicos con mensajes claros en español.
5. Sube tu rama (`git push -u origin m1-noticias`) y abre un pull request hacia `main`. En la descripción pon qué hiciste y cómo lo probaste.
6. Espera a que **QA** (GitHub Actions) salga en verde. Fabrizio revisa y une. **Nadie hace push directo a `main`.**
7. Antes de seguir trabajando otro día, actualiza tu rama: `git pull origin main`.

Para ver el sitio en tu máquina: `python -m http.server 8000` y abre http://127.0.0.1:8000.
Pruebas de la página: `node --test "tests/unit/*.test.mjs"`. Pruebas de Python: `python -m unittest discover -s pipeline/tests -p "test_*.py" -v`.

### Reglas que no se negocian

Vienen de la especificación y de la línea base. Romper una de estas puede costar puntos en todo el trabajo:

- **No se toca `data/`.** Tampoco se edita `data_real/` a mano: ahí escribe solo el pipeline.
- **Ninguna cifra escrita a mano** en el código ni en el sitio. Todo sale de un JSON generado por código.
- **Clasificación solo SUBE ▲ o BAJA ▼**, siempre con palabra y símbolo. Nunca solo color, nunca «mantener».
- **Sin secretos en el repo:** nada de claves, tokens ni contraseñas. Tampoco datos personales (códigos de alumno, correos, teléfonos).
- **Semilla 2026** y versiones de las librerías declaradas.
- **Comentarios del código en español.**
- Cada página dice que es material educativo y que **no es asesoría de inversión**.
- Cada resultado se compara con su **referencia ingenua** (tasa base, persistencia, azar, mediana 0,5…). Sin referencia no vale.
- **Archivos compartidos:** `js/common.js`, `sw.js`, `pipeline/ejecutar.py`, `pipeline/mercado.py`, `tools/validar_contrato.py` y `docs/CONTRATO_DATOS.md` los toca solo Fabrizio. Si necesitas algo ahí, pídeselo con el texto exacto. En `locales/es-PE.json` y `locales/en-US.json` cada uno agrega **solo sus claves**, dentro del bloque de su página que deja el esqueleto.
- Cada script guarda lo que imprime en un `.txt` con fecha: `TG15/entrega/TG15_GrupoD/py/salidas/<modulo>_salida_AAAA-MM-DD.txt`. El informe cita esas cifras, no las del profesor.

## Uso de IA

La especificación permite usar IA en todo el desarrollo (código, diagramas, redacción) si se **registra el prompt y se verifica el resultado**. Si la usas, anota cada uso en [`entrega/TG15_GrupoD/hpe/registro_IA.md`](entrega/TG15_GrupoD/hpe/registro_IA.md).
El repo del Lab 14 trae prompts por tema en [`prompts-eslbhp/`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/prompts-eslbhp) que sirven de punto de partida (tu ficha dice cuál es el tuyo).

Lo que **no** puede ser IA es el video: ni voz sintética ni video generado (Gemini, NotebookLM, etc.). Un video así recibe 0 en ese criterio.

## Entrega final

Se entregan por Classroom: la URL del repo (público), la URL del sitio, la URL del video (no listado en YouTube) y el archivo `TG15_GrupoD.zip`:

```text
TG15_GrupoD/
  informe/TG15_GrupoD_Informe.docx   (máximo 15 páginas)
  py/                                 (módulos nuevos y sus salidas .txt con fecha)
  contrato/                           (11, 12 y 13 validados)
  uml/                                (4 .puml modificados y sus PNG)
  hpe/                                (prompts usados y su verificación)
  evidencias/                         (capturas del sitio, ejecución de Actions y QA)
```

Esa estructura ya está armada en [`entrega/TG15_GrupoD/`](entrega/TG15_GrupoD/). Cada carpeta tiene un README que dice qué va adentro y quién lo pone. El zip lo arma Fabrizio al final.

## Rúbrica y quién la cubre

| Criterio | Peso | Lo cubre |
|---|---|---|
| Sistema publicado y estable (Pages, QA aprobado, sin servidores temporales) | 20 % | Fabrizio, y todos dejando su PR con QA en verde |
| Modelos del curso desplegados, Temas 9 a 15 (cada uno con JSON, prueba y referencia; los ausentes con razón) | 20 % | Yosef, Jhan y Leslie; el Tema 15 lo cubren Franco, Renzo y Leonardo |
| Texto y clustering: M1, M2 y M4 completos, con «Enviar», reporte e interpretación | 20 % | Franco, Renzo, Leonardo y Hilton |
| Rigor y honestidad: referencias ingenuas, cobertura y límites, sin afirmar predicción | 15 % | Todos, en cada página y en cada sección del informe |
| Video expositivo | 15 % | Todos (ver [VIDEO.md](VIDEO.md)) |
| Preguntas T3 (16), diagramas, HPE e informe | 10 % | Todos (ver [PREGUNTAS_T3.md](PREGUNTAS_T3.md) y [`entrega/`](entrega/TG15_GrupoD/)) |

## Archivos de esta carpeta

- [`tareas/`](tareas/): una ficha por integrante.
- [`VIDEO.md`](VIDEO.md): guion con tiempos, quién habla y cómo se graba.
- [`PREGUNTAS_T3.md`](PREGUNTAS_T3.md): las 16 preguntas con su responsable.
- [`entrega/TG15_GrupoD/`](entrega/TG15_GrupoD/): lo que va dentro del zip, con plantillas.
- `datos/`: aquí Franco deja las noticias recolectadas por el grupo (con fecha en el nombre).
