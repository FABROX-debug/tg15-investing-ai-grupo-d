# 2. Arquitectura

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Renzo Lozano · **Corrida:** 2026-12-10

El sistema sigue siendo un sitio estático (HTML, CSS y JS sin servidor) en GitHub Pages, más un pipeline en Python que GitHub Actions corre cada día hábil.

- **Pipeline.** `pipeline/ejecutar.py` llama a `pipeline/tg15/orquestador.py`, que genera los siete archivos nuevos (11 a 17) en una carpeta temporal. `tools/validar_tg15.py` los valida archivo por archivo. Si una regla falla, no se publica nada y `data_real/` queda como estaba.
- **Partes pesadas.** Los motores de Hugging Face (FinBERT, Qwen y RoBERTa) pesan cientos de MB, así que se corren en local con `TG15/herramientas/texto_grupoD.py`. El resultado se guarda con fecha en `TG15/datos/` y el pipeline lo lee.
- **Sitio.** Hay ocho páginas nuevas con tablas, gráficos SVG y estados escritos con palabra además de color. Los textos están en los 12 diccionarios completos. La regla de recomendación de `js/recomendaciones.js` suma una cuarta señal (texto) en modo real.
- **Pruebas.** Hay 362 pruebas unitarias de JS; una exige que el clustering de carteras en JS dé las mismas cifras que en Python. Además corren las pruebas de datos en Python.

Figura 1. Diagrama de componentes de la Misión 2 (`uml/M2_UML_Componentes.png`).
