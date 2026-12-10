# Ficha 4 · M3-A · Señal de texto en la recomendación

**Responsable:** Kevin Mendoza · **Rama:** `m3-recomendacion` · **Especificación:** sección 6 (Misión 3, Parte A)

Metes la señal de texto como **cuarta señal** en la recomendación del sistema, con una regla escrita, y muestras la **fuerza** (cuántas señales apoyan). Luego pruebas con una **permutación** si el texto aporta algo o es igual al azar. También dejas el sistema guardando una **instantánea diaria** de la señal, que es la base de la validación prospectiva.

## Cómo funciona hoy

`js/recomendaciones.js` combina **tres señales** y gana lo que digan 2 de 3:

| Señal | Archivo | Cuándo vota SUBE |
|---|---|---|
| `clasificadores` | `05_clasificadores_binarios.json` | mayoría de modelos SUBE (desempate con `prob_media ≥ EIA.K.UMBRAL_SENAL`) |
| `regresion` | `06_regresores_precio_30d.json` | retorno proyectado a 30 días > 0 |
| `tendencia` | `10_dashboard_mercado.json` | `var_1m_pct > 0` |

Las variables clave son `SENALES = ["clasificadores", "regresion", "tendencia"]` y la función `recomendar(lista)`, que ya calcula la fuerza (alta, media o baja). La prueba está en `tests/unit/recomendaciones.test.mjs`.

**Cuidado:** `js/lib/senales.js` es de los gestos de la cámara, no de inversión. No lo toques.

## Insumos

| Qué | Enlace |
|---|---|
| Guía 5, sección 15.2.4 (regla de 4 señales) | [PDF](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/tree/main/guias_pdf) |
| Notebook | [`26.12.04.Lab14-G5_Integracion_Clustering_Carteras.ipynb`](https://github.com/mbaernestocr-tech/mineria-textos-bursatil-dm-lab14/blob/main/notebooks/26.12.04.Lab14-G5_Integracion_Clustering_Carteras.ipynb) (la parte de integración) |
| Señal de respaldo (mientras Leonardo termina) | `datos/26.12.04.G4_senal_texto.json` |
| Ejemplos del profesor | `datos/26.12.04.G5_recomendacion_consolidada.csv` y `26.12.04.G5_historial_senal_texto.csv` |
| Diagrama base | [`entrega/TG15_GrupoD/uml/M3_UML_Secuencia.puml`](../entrega/TG15_GrupoD/uml/M3_UML_Secuencia.puml) |
| Prompt HPE | `prompts-eslbhp/26.12.04.HPE_h5_Guia_5_Integrar_la_senal…xml` |

El profesor obtuvo esto: **0 de 26 recomendaciones cambian** al agregar el texto, y la permutación dio **probabilidad 1,0**, es decir, igual que el azar. Si a ustedes les sale algo parecido, **está bien: se dice tal cual**. La especificación lo pide: «un módulo nuevo se justifica por lo que aporta, no por existir».

## Pasos

1. **Regla de 4 señales** en `js/recomendaciones.js`:
   - Agrega `"texto"` a `SENALES`. Vota SUBE si la señal del activo es mayor que 0,5 (la mediana); si no, BAJA.
   - Cuenta los votos: **SUBE con 3 o 4, BAJA con 0 o 1, y con 2 a 2 decide la señal de los clasificadores.**
   - La recomendación sigue siendo **solo SUBE ▲ o BAJA ▼**.
   - Muestra la **fuerza**: «4 de 4», «3 de 4», etc.
   - Si un activo no tiene señal de texto, vuelve a la regla de 3 y lo dice en la ficha.
2. Pide a Fabrizio que `recomendaciones.html` también cargue `12_senal_texto.json`. Si lo deja en el esqueleto, no necesitas tocar archivos compartidos.
3. Muestra en la página **qué activos cambian** de recomendación al agregar el texto. Compara la regla de 3 con la de 4 y marca los 10 del grupo.
4. **Prueba de permutación con 2 000 barajadas**, semilla 2026:
   - baraja la señal de texto entre activos;
   - recalcula cuántas recomendaciones cambian;
   - compara con lo observado;
   - reporta el valor p.

   Va en `pipeline/texto_integracion.py`, que escribe el bloque `integracion` dentro de `12_senal_texto.json` (coordina la forma con Leonardo).
5. **Instantánea diaria.** El mismo módulo guarda cada día la señal en `data_real/historial_senal/AAAA-MM-DD.json` (o una sola tabla acumulada).
   - El pipeline borra `data_real/` en cada corrida, así que Fabrizio tiene que copiar esa carpeta en `ejecutar.py` igual que hace con `cortes/`. Recuérdaselo.
   - Esos días son los que Leonardo pone en la ficha del modelo.
6. Actualiza `tests/unit/recomendaciones.test.mjs`:
   - 4 votos SUBE → SUBE;
   - 2 a 2 → decide el clasificador;
   - 1 voto → BAJA;
   - sin texto → regla de 3;
   - nunca aparece otra etiqueta que SUBE o BAJA.

## Propuesta de bloque `integracion`

```json
"integracion": {
  "regla": "SUBE con 3+ votos, BAJA con 1 o menos, 2-2 decide clasificadores",
  "cambian_con_texto": ["..."],
  "cambian_con_texto_grupo": 0,
  "permutacion": {"barajadas": 2000, "semilla": 2026, "observado": 0, "valor_p": 1.0},
  "historial_dias": 0
}
```

## Diagrama (T4)

Modifica `TG15/entrega/TG15_GrupoD/uml/M3_UML_Secuencia.puml`:

- Agrega el paso **«registrar instantánea diaria»**.
- Agrega el fragmento **`alt` «el validador falla: no se publica»**.
- No cambies el bloque `skinparam`.

Exporta el PNG.

## Preguntas T3 que respondes (M3-1 y M3-2)

En `TG15/entrega/TG15_GrupoD/informe/secciones/05_M3_integracion_modelos.md`, en la parte A:

1. ¿Cuántos activos de su grupo cambian de recomendación al agregar el texto y por qué?
2. ¿Qué dice la prueba de permutación con sus datos?

## En el video (3:20–4:00)

Abres `recomendaciones.html` y muestras:

- un activo del grupo con su fuerza («3 de 4») y qué señal votó cada cosa;
- cuántos activos cambiaron al agregar el texto;
- el resultado de la permutación, dicho con honestidad.

Ver [VIDEO.md](../VIDEO.md).

## Terminado cuando

- [ ] Regla de 4 señales con fuerza en el sitio, solo SUBE y BAJA.
- [ ] Permutación de 2 000 barajadas en `12_senal_texto.json`.
- [ ] Instantánea diaria guardándose y conservada entre corridas.
- [ ] Prueba actualizada y pasando, QA en verde.
- [ ] `.puml` y PNG de secuencia modificados.
- [ ] Respuestas M3-1 y M3-2 escritas.
- [ ] Salida `.txt` con fecha en `py/salidas/`.
