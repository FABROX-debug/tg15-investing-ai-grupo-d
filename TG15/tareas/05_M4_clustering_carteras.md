# Ficha 5 · M4 · Clustering de carteras con el botón «Enviar»

**Responsable:** Hilton Calderón · **Rama:** `m4-clustering-carteras` · **Especificación:** sección 7 (Misión 4)

Construyes una página nueva que toma una cartera del sistema y mide **si de verdad está diversificada**. Una cartera con muchos activos pero que se mueven juntos parece diversificada y no lo está. La página tiene dos botones: «Enviar al módulo de clustering» y «Comparar las 4 carteras». Todo se calcula en el navegador.

No dependes de nadie: los datos ya están en `data_real/`.

## Insumos

| Qué | Enlace |
|---|---|
| Guía 5 (integración y clustering de carteras) | [PDF](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/guias_pdf) |
| Notebook | [`26.12.04.Lab14-G5_Integracion_Clustering_Carteras.ipynb`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/notebooks/26.12.04.Lab14-G5_Integracion_Clustering_Carteras.ipynb) (la parte de clustering) |
| **Código JS del profesor (punto de partida)** | [`docs/js/clustering_core.js`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/docs/js/clustering_core.js) y [`docs/js/clustering.js`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/docs/js/clustering.js) |
| Página de referencia | [`docs/clustering.html`](https://mbaernestocr-tech.github.io/mineria-textos-bursatil-dm-lab14/clustering.html) |
| Prueba JS contra Python | [`scripts/probar_clustering_contra_python.js`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/scripts/probar_clustering_contra_python.js) |
| Reporte de ejemplo | `datos/26.12.04.G5_reporte_carteras.json` y `datos/carteras_clustering_entrada.json` |
| Datos del sistema | `data_real/04_matriz_correlacion_covarianza.json`, `data_real/07_optimizador_markowitz_nsga.json` y `data_real/08_portafolios_3_niveles_riesgo.json` |
| Diagrama base | [`entrega/TG15_GrupoD/uml/M4_UML_Clases.puml`](../entrega/TG15_GrupoD/uml/M4_UML_Clases.puml) |
| Prompt HPE | `prompts-eslbhp/26.12.04.HPE_h6_Modulo_de_clustering_de_carteras…xml` |

El código del profesor es CC BY 4.0: puedes copiarlo y adaptarlo. Pon la atribución en un comentario al inicio del archivo.

Cifras del profesor, solo para comparar: el **ENC** (número efectivo de grupos) dio 6,23 para Conservador, 6,33 para Moderado, 4,43 para Agresivo y 6,33 para Markowitz.

## Pasos

1. Llena `clustering_carteras.html` y `js/clustering_carteras.js` siguiendo el patrón de la línea base (`EIA.modulo`, `EIA.datos(...)`). La página:
   - lista las carteras que el sistema ya genera: **Conservador, Moderado y Agresivo** (de `08`) y **Markowitz de máximo Sharpe** (de `07`);
   - permite **armar otra** cartera eligiendo activos y pesos.
2. Botón **«Enviar al módulo de clustering»**. Con la cartera elegida, calcula en el navegador a partir de `04_matriz_correlacion_covarianza.json`:
   - la distancia de correlación;
   - el dendrograma;
   - los grupos;
   - las **seis métricas**: ENC, peso del mayor grupo, razón de diversificación, correlación media ponderada, correlación cofenética y silueta.

   Muestra el reporte con la **lectura de cada métrica**, usando los umbrales de la Guía 5.
3. Botón **«Comparar las 4 carteras»**: las métricas lado a lado y una explicación de cuál está más concentrada y por qué.
4. **Sensibilidad al corte**: 0,3, 0,5 y 0,7.
5. **Modificaciones obligatorias:**
   - **(a)** Quinta cartera: **pesos iguales sobre los 26 activos**.
   - **(b)** Métrica nueva: **peso de los 2 mayores grupos**, con su lectura.
   - **(c)** Botón para **descargar el reporte como `.txt`**, con la fecha y el corte usado.
   - **(d)** Accesibilidad: todo usable con teclado (Tab y Enter), `alt` o `aria-label` que describa el dendrograma, y cada lectura con **palabra además de color** («concentrada», «diversificada»).
6. Aviso de que **no es asesoría de inversión**, dentro del reporte y dentro del `.txt`.
7. **Exporta `13_clustering_carteras.json`** desde Python con `pipeline/clustering_carteras.py`: las métricas de las 5 carteras con el corte 0,5 y la sensibilidad.
   - El JS y Python deben dar lo mismo. Adapta `probar_clustering_contra_python.js` como prueba en `tests/unit/clustering_carteras.test.mjs`: carga el JSON, calcula en JS y compara con tolerancia.
8. Textos en español e inglés: solo tus claves, en el bloque `clustering_carteras.*` que deja el esqueleto.

## Propuesta de contrato: `13_clustering_carteras.json`

```json
{
  "generado_en": "...",
  "corte_principal": 0.5,
  "cortes_sensibilidad": [0.3, 0.5, 0.7],
  "carteras": [
    {"nombre": "Conservador", "origen": "08", "pesos": {"AAPL": 0.0},
     "metricas": {"enc": 0.0, "peso_mayor_grupo": 0.0, "peso_2_mayores_grupos": 0.0,
                  "razon_diversificacion": 0.0, "correlacion_media_ponderada": 0.0,
                  "cofenetica": 0.0, "silueta": 0.0},
     "sensibilidad": {"0.3": {"grupos": 0, "enc": 0.0}, "0.5": {}, "0.7": {}}}
  ],
  "aviso": "Material educativo. No es asesoría de inversión."
}
```

Son 5 carteras: Conservador, Moderado, Agresivo, Markowitz y Pesos iguales 26.

## Diagrama (T4)

Modifica `TG15/entrega/TG15_GrupoD/uml/M4_UML_Clases.puml`:

- Agrega las clases **`QuintaCartera`** y **`ExportadorDeReporte`**.
- Agrega su relación con **`ReporteDeClustering`**.
- No cambies el bloque `skinparam`.

Exporta el PNG.

## Preguntas T3 que respondes (M4-1 a M4-4)

En `TG15/entrega/TG15_GrupoD/informe/secciones/06_M4_clustering.md`:

1. ¿Cuál de las cuatro carteras del sistema está menos diversificada por grupos y qué métrica lo muestra mejor?
2. ¿Qué pasa con las conclusiones si el corte pasa de 0,5 a 0,7?
3. ¿Qué dos carteras del sistema son casi iguales y qué implica para el usuario?
4. ¿Qué límites tiene el reporte (por qué la silueta es baja y por qué no certifica una cartera)?

## En el video (4:00–5:00)

Es la parte que el profesor pide de forma explícita:

1. Eliges la cartera Agresivo y pulsas **«Enviar al módulo de clustering»**.
2. Muestras el dendrograma y lees dos métricas en voz alta.
3. Pulsas **«Comparar las 4 carteras»** y dices cuál está más concentrada.
4. Descargas el `.txt`.

Ver [VIDEO.md](../VIDEO.md).

## Terminado cuando

- [ ] `clustering_carteras.html` con «Enviar», «Comparar las 4 carteras», sensibilidad y descarga.
- [ ] Modificaciones (a) a (d) hechas.
- [ ] `13_clustering_carteras.json` generado por el pipeline y validado.
- [ ] Prueba JS contra Python pasando, QA en verde.
- [ ] `.puml` y PNG de clases modificados.
- [ ] Las 4 respuestas de M4 escritas.
- [ ] Salida `.txt` con fecha en `py/salidas/`.
