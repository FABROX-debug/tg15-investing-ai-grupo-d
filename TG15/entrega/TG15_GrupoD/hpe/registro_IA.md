# Registro de uso de IA · TG15 Grupo D

Una fila por uso. «Verificación» dice cómo se comprobó que el resultado es correcto (prueba que pasa, cifra comparada con la salida, revisión del diagrama, etc.).

| Fecha | Integrante | Parte | Herramienta | Prompt (resumen o archivo) | Qué se usó del resultado | Verificación |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
| 2026-12-10 | Fabrizio Huaytalla | Organización del trabajo y documentación (`TG15/`) | Claude (Claude Code, Anthropic) | Leer la especificación W15 y armar el reparto, las fichas y la estructura de la entrega | README, fichas, preguntas T3 y esqueleto de la entrega | Se revisó contra W15.Specs |
| 2026-12-10 | Fabrizio Huaytalla | Pipeline: módulos `pipeline/tg15/*.py` (M1, M2, M3, M4 y Temas 9 a 14) | Claude (Claude Code) | Programar cada módulo a partir de los notebooks de las Guías 3 a 5 del profesor, con las modificaciones del grupo | Código completo de los módulos y del validador `tools/validar_tg15.py` | Corrida local con `probar_tg15`, los siete archivos pasan el validador; 15 pruebas de datos en Python |
| 2026-12-10 | Fabrizio Huaytalla | Motores y señal de texto (`TG15/herramientas/texto_grupoD.py`) | Claude (Claude Code) | Adaptar el código de los motores de la Guía 3 y del clasificador de la Guía 4, y agregar el quinto motor | Script y resultados con fecha en `TG15/datos/` | Salida completa en `py/salidas/texto_grupoD_salida_2026-12-10.txt`; cifras copiadas de ahí al informe |
| 2026-12-10 | Fabrizio Huaytalla | Sitio: ocho páginas, cuarta señal en recomendaciones, textos de los doce idiomas | Claude (Claude Code) | Programar las páginas con el patrón `EIA.modulo` de la línea base | JS, CSS, textos y pruebas `tests/unit/tg15.test.mjs` | 362 pruebas unitarias (361 pasan y 1 se salta sin datos); revisión de cada página en el navegador sin errores de consola; prueba JS = Python del clustering de carteras |
| 2026-12-10 | Fabrizio Huaytalla | Diagramas UML e informe | Claude (Claude Code) | Modificar los cuatro `.puml` del profesor y redactar el informe con las cifras de las salidas | `.puml` y secciones del informe | Cada cifra del informe se comparó con los JSON de `data_real/` y la salida `.txt` |

**Uso de IA de los demás integrantes:** se registra aquí si preparan su exposición del video con ayuda de IA.
