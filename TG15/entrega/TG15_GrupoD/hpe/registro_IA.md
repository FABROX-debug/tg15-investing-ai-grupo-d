# Registro de uso de IA · TG15 Grupo D

## Asistencia de IA

Cada fila describe la tarea en la que se usó Claude Code, qué se incorporó a la entrega y cómo se comprobó el resultado.

| Fecha | Integrante | Parte | Herramienta | Prompt (resumen o archivo) | Qué se usó del resultado | Verificación |
|---|---|---|---|---|---|---|
| 2026-12-10 | Fabrizio Huaytalla | Pipeline: módulos `pipeline/tg15/*.py` (M1, M2, M3, M4 y Temas 9 a 14) | Claude (Claude Code) | Programar cada módulo a partir de los notebooks de las Guías 3 a 5 del profesor, con las modificaciones del grupo | Código completo de los módulos y del validador `tools/validar_tg15.py` | Se ejecutó el pipeline en local con `probar_tg15`. Los siete archivos pasaron `tools/validar_tg15.py` y se ejecutaron 15 pruebas de datos con `unittest` en Python. |
| 2026-12-10 | Fabrizio Huaytalla | Sitio: ocho páginas, cuarta señal en recomendaciones, textos de los doce idiomas | Claude (Claude Code) | Programar las páginas con el patrón `EIA.modulo` de la línea base | JS, CSS, textos y pruebas `tests/unit/tg15.test.mjs` | Node.js ejecutó 362 pruebas unitarias (361 aprobadas y una omitida por falta de datos). Se recorrieron las ocho páginas en el navegador y se comprobó que la consola no reportara errores. Para el clustering de carteras se contrastaron los resultados de JavaScript y Python. |
| 2026-12-10 | Fabrizio Huaytalla | Informe | Claude Code (Anthropic) | Redactar secciones del informe a partir de las salidas del proyecto | Secciones del informe que explican los resultados | Las cifras se cotejaron con los JSON de `data_real/` y con las salidas `.txt` de la entrega. |

## Aportes de Fabrizio Huaytalla

- **Organización del trabajo y documentación.** Organicé el reparto de responsabilidades, preparé el README y las fichas de trabajo, e incluí las preguntas de T3 y la estructura de la entrega. Contrasté el reparto y los entregables con la especificación W15.
- **Motores de sentimiento y señal de texto.** Adapté los ejercicios de las guías 3 y 4 a los diez activos del grupo, incorporé Twitter-RoBERTa como quinto motor e implementé el cálculo de la señal en `TG15/herramientas/texto_grupoD.py`. Ejecuté el script en Python y contrasté la cobertura, la exactitud balanceada y el AUC con los JSON fechados de `TG15/datos/` y el [registro de la ejecución](../py/salidas/texto_grupoD_salida_2026-12-10.txt). Qwen, FinBERT y Twitter-RoBERTa se ejecutaron como motores del experimento.
- **Diagramas UML.** Adapté en PlantUML los cuatro diagramas base del Lab 14. Revisé que el de actividades mostrara los fallos de fuentes y la baja confianza, que el de componentes incluyera el quinto motor y la validación prospectiva, que el de secuencia reflejara el registro diario y el control previo a publicar, y que el de clases incorporara la quinta cartera y la exportación del reporte.

## Herramientas de verificación

La revisión combinó pruebas locales en Python y Node.js, el validador de datos, comprobaciones en el navegador y el cotejo de cifras con las salidas originales. El flujo de QA de GitHub Actions complementa esos controles con Playwright sobre Chromium y axe para probar recorridos del sitio y accesibilidad en distintos anchos, temas y modos de datos.

**Uso de IA de los demás integrantes:** se registra aquí si preparan su exposición del video con ayuda de IA.
