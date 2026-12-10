# Ficha 3 · M2-B · Señal de texto

**Responsable:** Leonardo Panta · **Rama:** `m2-senal` · **Especificación:** sección 5 (Misión 2)

Entrenas el clasificador de texto y conviertes su salida en una **señal por activo**: una probabilidad de que el texto sea alcista, con encogimiento. La validas con honestidad y la publicas en `12_senal_texto.json`, que el sistema usa como cuarta señal. Kevin depende de ti. **Tu fecha clave es el domingo 13/12 a las 14:00.**

## Insumos

| Qué | Enlace |
|---|---|
| Guía 4 (clasificador y señal) | [PDF](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/guias_pdf) |
| Notebook | [`26.12.04.Lab14-G4_Clasificador_Texto_Senal.ipynb`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/notebooks/26.12.04.Lab14-G4_Clasificador_Texto_Senal.ipynb) |
| Guía 2 (NLP de titulares: negación, stemming, TF-IDF) | Notebook `26.12.04.Lab14-G2_NLP_Titulares.ipynb` |
| Señal de respaldo del profesor | [`datos/26.12.04.G4_senal_texto.json`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/datos/26.12.04.G4_senal_texto.json) |
| Página de referencia | [`docs/senal-texto.html`](https://mbaernestocr-tech.github.io/mineria-textos-bursatil-dm-lab14/senal-texto.html) |
| Prompt HPE | `prompts-eslbhp/26.12.04.HPE_h4_Guia_4_Clasificador_de_texto…xml` |

Cifras del profesor, solo para comparar:

- Tasa base alcista: 0,816 en entrenamiento y 0,458 en prueba.
- AUC 0,655, con IC 95 % de 0,572 a 0,736.
- Señal por activo entre 0,525 y 0,626.
- Spearman con el rendimiento ya ocurrido: no significativo.

## Pasos

1. Corre la Guía 4 con los mensajes de los **10 activos del grupo**:
   - TF-IDF con el preprocesamiento de la Guía 2, cuidando de **no borrar la negación**;
   - clasificador;
   - **división cronológica** (entrenas con lo antiguo y pruebas con lo reciente, nunca al azar);
   - **AUC con intervalo de confianza**;
   - calibración;
   - tasa base en entrenamiento y en prueba.

   Empieza con los datos de respaldo y vuelve a correr con los del grupo cuando Franco los publique.
2. Arma la **señal por activo**: la probabilidad media de alcista con encogimiento hacia 0,5 según la cantidad de mensajes del activo. La referencia ingenua es la **mediana del universo, 0,5**.
3. **Modificación (b), sin las palabras del activo.** Quita del texto las palabras que identifican al activo y mide **cuánto baja el AUC**. Ejemplos: el ticker, el nombre de la empresa, `copper`, `gold`, `silver`, `iphone`, `azure`, `gpu`, `aws`. Si baja mucho, el modelo estaba aprendiendo el activo y no el sentimiento.
4. **Modificación (c), encogimiento K = 3 y K = 30.** Calcula la señal con los dos valores y reporta **qué activos cambian de lado** respecto de la mediana (de arriba a abajo de 0,5 o al revés).
5. **Modificación (d), ficha del modelo.** Agrega el número de **días de historial** que tiene el sistema para la validación prospectiva. Pídele a Kevin cuántas instantáneas diarias hay (`historial_senal/`). Hoy son casi cero: dilo así.
6. Pasa todo a `pipeline/texto_senal.py`, que arma `12_senal_texto.json`. Incluye el bloque `motores` de Renzo y el bloque `integracion` de Kevin. Si el entrenamiento es pesado para Actions, puede leer el modelo o la tabla precalculada en `TG15/datos/`, con fecha.
7. Llena `senal_texto.html` y `js/senal_texto.js`:
   - la señal por activo junto a la mediana 0,5;
   - AUC con su intervalo y la tasa base;
   - la caída del AUC sin las palabras del activo;
   - la tabla K = 3 / K = 30;
   - la ficha del modelo con los días de historial;
   - la frase «**sin validación prospectiva todavía**» y el aviso educativo.
8. Prueba en `tests/unit/senal_texto.test.mjs`. Ejemplo: cada señal está entre 0 y 1, el IC del AUC contiene al AUC y la lista de activos es la del grupo.

## Propuesta de contrato: `12_senal_texto.json`

```json
{
  "generado_en": "...",
  "referencia_mediana": 0.5,
  "modelo": {
    "tipo": "TF-IDF + regresión logística", "division": "cronológica",
    "auc": 0.0, "auc_ic95": [0.0, 0.0], "tasa_base_entrenamiento": 0.0, "tasa_base_prueba": 0.0,
    "auc_sin_palabras_activo": 0.0, "caida_auc": 0.0,
    "dias_historial_prospectivo": 0, "semilla": 2026
  },
  "senal_por_activo": [
    {"ticker": "BVN", "mensajes": 0, "prob_alcista_k10": 0.0, "prob_alcista_k3": 0.0, "prob_alcista_k30": 0.0, "lado": "sobre la mediana"}
  ],
  "cambian_de_lado_k3_k30": ["..."],
  "motores": { "...": "bloque de Renzo" },
  "integracion": { "...": "bloque de Kevin" },
  "aviso": "Material educativo. No es asesoría de inversión. Sin validación prospectiva."
}
```

Usa el K que la guía tenga por defecto como valor principal y deja K = 3 y K = 30 como comparación.

## Preguntas T3 que respondes (M2-3 y M2-4)

En `TG15/entrega/TG15_GrupoD/informe/secciones/04_M2_texto.md`, en la parte «Señal»:

3. ¿Cuánto baja el AUC al quitar las palabras que identifican al activo y qué significa?
4. ¿Qué evidencia necesitaría para afirmar que su señal predice el precio y cuánto tardaría en reunirla?

## En el video (2:40–3:20)

Abres `senal_texto.html` y muestras:

- la señal de cada activo frente a la mediana 0,5;
- el AUC con su intervalo y la tasa base;
- cuánto cae el AUC sin las palabras del activo.

Cierras diciendo que **todavía no hay validación prospectiva**. Ver [VIDEO.md](../VIDEO.md).

## Terminado cuando

- [ ] `12_senal_texto.json` generado por el pipeline y validado, con los bloques de Renzo y Kevin.
- [ ] Avisado en el grupo el domingo antes de las 14:00 (Kevin lo usa).
- [ ] `senal_texto.html` completa, sin cifras a mano.
- [ ] Prueba pasando, QA en verde.
- [ ] Respuestas M2-3 y M2-4 escritas.
- [ ] Salida `.txt` con fecha en `py/salidas/`.
