# Ficha 2 · M2-A · Motores de sentimiento

**Responsable:** Renzo Lozano · **Rama:** `m2-motores` · **Especificación:** sección 5 (Misión 2)

Comparas los motores de sentimiento con etiquetas reales: los cuatro de la guía más un quinto que eliges tú. Con eso recomiendas cuál debe usar el sistema y lo publicas en una página. También armas el diagrama de componentes, que sirve para abrir el video.

## Insumos

| Qué | Enlace |
|---|---|
| Guía 3 (sentimiento) | [PDF](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/guias_pdf) |
| Notebook | [`26.12.04.Lab14-G3_Sentimiento_VADER_LM_FinBERT_LLM.ipynb`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/notebooks/26.12.04.Lab14-G3_Sentimiento_VADER_LM_FinBERT_LLM.ipynb) |
| Datos de respaldo (para empezar ya) | [`datos/26.12.04.stocktwits_mensajes_26_activos.csv`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/datos) y `26.12.04.G3_comparacion_motores.csv` |
| Página de referencia | [`docs/sentimiento.html`](https://mbaernestocr-tech.github.io/mineria-textos-bursatil-dm-lab14/sentimiento.html) |
| Diagrama base | [`entrega/TG15_GrupoD/uml/M2_UML_Componentes.puml`](../entrega/TG15_GrupoD/uml/M2_UML_Componentes.puml) |
| Prompt HPE | `prompts-eslbhp/26.12.04.HPE_h3_Guia_3_Cuatro_motores…xml` |

Cifras del profesor, solo para comparar:

- 551 mensajes con etiqueta del autor y tasa base 0,708.
- Exactitud balanceada (cobertura entre paréntesis):
  - FinBERT: 0,766 (32,5 %).
  - LLM libre: 0,697 (72,6 %).
  - VADER: 0,659 (67,7 %).
  - Loughran-McDonald: 0,656 (35 %).

## Pasos

1. Corre el notebook de la Guía 3 con los **mensajes de StockTwits de los 10 activos del grupo**, que tienen la etiqueta Bullish o Bearish de su autor.
   - Empieza con el CSV de respaldo filtrado a nuestros 10 activos.
   - Cuando Franco publique los datos del grupo (sábado 12:00), vuelve a correrlo con esos.
2. Compara los motores **VADER, Loughran-McDonald, FinBERT y el LLM libre**. Para cada uno calcula:
   - cobertura (% de mensajes donde el motor da un veredicto);
   - exactitud balanceada;
   - tiempo de ejecución;
   - comparación con la **tasa base**: un motor que no le gana a «siempre alcista» no sirve.
3. **Modificación (a), quinto motor gratuito.** Puede ser otro modelo de Hugging Face (por ejemplo `cardiffnlp/twitter-roberta-base-sentiment-latest`, `ProsusAI/finbert` si la guía usa otro, o `mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis`) o un LLM libre distinto. Compáralo en las mismas métricas.
4. Cuenta **en cuántos mensajes se contradicen los motores** (uno dice positivo y otro negativo). Define qué hace el sistema con esos casos: ¿se descartan?, ¿vota la mayoría?
5. Pasa la comparación a `pipeline/texto_motores.py`. Escribe el bloque `motores` que Leonardo mete en `12_senal_texto.json`. Acuerden juntos la forma.
   - Ojo: FinBERT y otros transformers son pesados para Actions.
   - Si tardan demasiado, el módulo puede leer una tabla precalculada (CSV en `TG15/datos/`) generada por tu notebook, con fecha. Explícalo en la página.
6. Llena `sentimiento.html` y `js/sentimiento.js`:
   - tabla de los 5 motores con cobertura, exactitud balanceada, tiempo y tasa base;
   - el motor recomendado y por qué;
   - el número de contradicciones;
   - aviso educativo.
7. Prueba en `tests/unit/sentimiento.test.mjs`. Ejemplo: hay 5 motores, la cobertura está entre 0 y 100 y el recomendado es uno de los 5.

## Propuesta de bloque `motores` (dentro de `12_senal_texto.json`)

```json
"motores": {
  "mensajes_etiquetados": 0,
  "tasa_base_alcista": 0.0,
  "tabla": [
    {"motor": "VADER", "cobertura_pct": 0.0, "exactitud_balanceada": 0.0, "segundos": 0.0, "supera_tasa_base": true}
  ],
  "quinto_motor": "nombre del modelo",
  "contradicciones": 0,
  "regla_contradicciones": "texto que explica qué hace el sistema",
  "recomendado": "FinBERT"
}
```

## Diagrama (T4)

Modifica `TG15/entrega/TG15_GrupoD/uml/M2_UML_Componentes.puml`:

- Agrega el componente del **quinto motor**.
- Agrega un componente **«Registro de validación prospectiva»** conectado al **historial diario** de la señal. El historial lo arma Kevin: pregúntale el nombre exacto.
- No cambies el bloque `skinparam`.

Exporta el PNG.

Este diagrama es también la **arquitectura del sistema** que abre el video. Que se lea bien a pantalla completa.

## Preguntas T3 que respondes (M2-1 y M2-2)

En `TG15/entrega/TG15_GrupoD/informe/secciones/04_M2_texto.md`, en la parte «Motores»:

1. ¿Qué motor recomienda para el sistema y por qué (cobertura, exactitud balanceada, tiempo y tasa base)?
2. ¿En cuántos mensajes se contradicen los motores y qué hace el sistema con esos casos?

También escribes con Fabrizio `02_arquitectura.md`: explicas tu diagrama de componentes.

## En el video (1:00–2:00)

Pones el diagrama de componentes a pantalla completa y explicas cómo viajan los datos:

1. Fuentes de noticias.
2. Motores en Python dentro de GitHub Actions.
3. JSON con contrato, que revisa el validador.
4. Sitio en GitHub Pages.

Señalas el quinto motor y el registro de validación prospectiva. Ver [VIDEO.md](../VIDEO.md).

## Terminado cuando

- [ ] Comparación de 5 motores con los datos del grupo, con tiempo y tasa base.
- [ ] Bloque `motores` dentro de `12_senal_texto.json` generado por el pipeline.
- [ ] `sentimiento.html` muestra la tabla y la recomendación, sin cifras a mano.
- [ ] Prueba pasando, QA en verde.
- [ ] `.puml` y PNG de componentes modificados.
- [ ] Respuestas M2-1 y M2-2 escritas.
- [ ] Salida `.txt` con fecha en `py/salidas/`.
