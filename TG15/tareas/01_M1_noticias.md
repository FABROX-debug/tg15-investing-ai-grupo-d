# Ficha 1 · M1 · Noticias de varias fuentes

**Responsable:** Franco Matos · **Rama:** `m1-noticias` · **Especificación:** sección 4 (Misión 1)

Recolectas las noticias de los 10 activos del grupo desde varias fuentes, mides su calidad por activo y lo publicas en el sitio. Eres el primero de la cadena: Renzo y Leonardo usan tus noticias. **Las noticias son lo primero que se necesita: publícalas apenas las tengas.**

## Insumos

| Qué | Enlace |
|---|---|
| Guía 1 (Web Mining de noticias) | [PDF v2P](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/guias_pdf) |
| Notebook de la guía | [`26.12.04.Lab14-G1_WebMining_Noticias.ipynb`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/notebooks/26.12.04.Lab14-G1_WebMining_Noticias.ipynb) |
| Scripts del profesor | [`recolectar_noticias.py`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/scripts/recolectar_noticias.py) y [`ampliar_stocktwits.py`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/scripts/ampliar_stocktwits.py) |
| Página de referencia | [`docs/noticias.html`](https://mbaernestocr-tech.github.io/mineria-textos-bursatil-dm-lab14/noticias.html) |
| Diagrama base | [`entrega/TG15_GrupoD/uml/M1_UML_Actividades.puml`](../entrega/TG15_GrupoD/uml/M1_UML_Actividades.puml) |
| Prompt HPE | `prompts-eslbhp/26.12.04.HPE_h1_Guia_1_Recolector_de_noticias…xml` |

El script del profesor recolecta de Yahoo Finance RSS, Google News RSS, Bing News RSS, StockTwits, Hacker News, GDELT y cuatro RSS generales (MarketWatch, CNBC, CNBC Investing y Seeking Alpha). Con los 26 activos obtuvo 2 166 documentos únicos. GDELT respondió HTTP 429 (demasiadas consultas). Esa cifra es solo para comparar: tu informe usa la tuya.

## Pasos

1. Corre `recolectar_noticias.py` y `ampliar_stocktwits.py` **solo con los 10 activos del grupo**. Guarda el CSV crudo en `TG15/datos/AAAA-MM-DD_noticias_grupoD.csv`. Avisa en el grupo cuando esté.
2. **Modificación (a), fuente nueva:** agrega una fuente que no esté en la guía (RSS o API pública con licencia clara). Opciones: Reuters por Google News con `site:reuters.com`, Nasdaq RSS, Investing.com RSS, Finviz, Reddit (`r/stocks` en JSON público) o el RSS de la SEC (EDGAR) por empresa. Documenta en el informe:
   - la URL de su `robots.txt` y qué permite;
   - sus condiciones de uso;
   - el User-Agent que usaste;
   - cuántos documentos dio.

   Si una fuente falla, **no la borres**: regístrala con el error y sigue. La pregunta 1 lo pide.
3. **Modificación (b), casi duplicados:** además de la regla de título normalizado, aplica la de casi duplicados: `TfidfVectorizer()` **sin `min_df`** y similitud coseno > 0,9 entre documentos del mismo activo. Compara cuántos quedan con cada regla y guarda **dos ejemplos** de pares que la regla nueva elimina y la de título no.
4. **Modificación (c), tabla de calidad por activo:** documentos, número de fuentes, % de repetición, % de los últimos 7 días y la marca `baja_confianza = true` si tiene menos de 20 documentos.
5. Pasa ese código a `pipeline/texto_noticias.py` (el archivo vacío lo deja Fabrizio en el esqueleto) para que el workflow genere `data_real/11_noticias_calidad.json`.
   - Si la recolección en Actions falla o tarda demasiado, el módulo puede leer el CSV más reciente de `TG15/datos/`. Explícalo en la página y en el informe.
6. Llena `noticias.html` y `js/noticias.js`:
   - tabla de calidad por activo, con «baja confianza» escrito en palabra, no solo con color;
   - documentos por fuente, incluidas las que fallaron;
   - comparación de las dos reglas de deduplicación;
   - fecha de recolección y aviso educativo.

   Usa `docs/js/noticias.js` del profesor como guía, pero leyendo el JSON con `EIA.datos(...)`.
7. Prueba en `tests/unit/noticias.test.mjs`. Ejemplo: cada activo con menos de 20 documentos debe tener `baja_confianza: true`, y los porcentajes deben estar entre 0 y 100.

## Propuesta de contrato: `11_noticias_calidad.json`

Acuérdalo con Fabrizio antes de programar la página.

```json
{
  "generado_en": "AAAA-MM-DDTHH:MM:SSZ",
  "activos": ["BVN", "SCCO", "..."],
  "fuentes": [
    {"fuente": "Yahoo Finance RSS", "documentos": 0, "estado": "ok", "robots_txt": "https://...", "error": null}
  ],
  "deduplicacion": {
    "crudos": 0, "unicos_titulo": 0, "unicos_coseno_0_9": 0,
    "ejemplos": [{"a": "titular 1", "b": "titular 2", "coseno": 0.93}]
  },
  "calidad_por_activo": [
    {"ticker": "BVN", "documentos": 0, "fuentes": 0, "pct_repeticion": 0.0,
     "pct_ultimos_7_dias": 0.0, "pct_fuente_principal_7d": 0.0, "baja_confianza": true}
  ],
  "aviso": "Material educativo. No es asesoría de inversión."
}
```

## Diagrama (T4)

Modifica `TG15/entrega/TG15_GrupoD/uml/M1_UML_Actividades.puml`:

- Agrega la rama **«fuente falla»**: registrar el error y continuar con la siguiente fuente.
- Agrega la decisión **«baja confianza»**: ¿menos de 20 documentos? Sí → marcar.
- **No cambies** el bloque `skinparam` del inicio: es el encabezado BATD (formato DM v2, fondo blanco) que pide el profesor.

Exporta el PNG con PlantUML (plantuml.com o la extensión de VS Code) y guárdalo con el mismo nombre al lado del `.puml`.

## Preguntas T3 que respondes (M1-1 a M1-4)

Escribe las respuestas en `TG15/entrega/TG15_GrupoD/informe/secciones/03_M1_noticias.md`, con **tus cifras**:

1. ¿Qué fuente de su grupo falló o devolvió pocos documentos, y qué hizo con ella?
2. ¿Cuántos documentos eliminó la deduplicación de casi duplicados que no eliminó la de título exacto? Muestre dos ejemplos.
3. ¿Qué activo del grupo tiene menos cobertura y qué consecuencia tiene para su señal de texto?
4. ¿Qué parte de los documentos de los últimos 7 días es de una sola fuente, y qué riesgo introduce?

## Además

Como armaste el informe del TG14, eres el **revisor del informe final**. Antes de la entrega, revisa el `.docx` que arma Fabrizio:

- que no pase de 15 páginas;
- que las cifras coincidan con el sitio;
- que no haya cifras inventadas.

## En el video (2:00–2:40)

Abres `noticias.html` en el sitio publicado y muestras:

- la tabla de calidad, señalando un activo en «baja confianza»;
- la fuente nueva y la que falló;
- en una frase, cuántos documentos quitó la regla de casi duplicados.

Ver [VIDEO.md](../VIDEO.md).

## Terminado cuando

- [ ] CSV de noticias del grupo en `TG15/datos/`, avisado en el grupo.
- [ ] `11_noticias_calidad.json` generado por el pipeline y validado.
- [ ] `noticias.html` muestra la tabla, las fuentes y la deduplicación, sin cifras escritas a mano.
- [ ] Prueba en `tests/unit/` pasando, QA en verde.
- [ ] `.puml` y PNG de actividades modificados.
- [ ] Sección `03_M1_noticias.md` con las 4 respuestas y las cifras de tu salida `.txt`.
- [ ] Salida en `TG15/entrega/TG15_GrupoD/py/salidas/texto_noticias_salida_AAAA-MM-DD.txt`.
