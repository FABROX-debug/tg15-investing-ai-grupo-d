# 6. Misión 4 · Clustering de carteras

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Hilton Calderón · **Corrida:** 2026-12-10 · **Salida:** `data_real/13_clustering_carteras.json`

## Qué se hizo
La página *Clustering de carteras* reutiliza el núcleo de JS del profesor (CC BY 4.0, sin cambios en el cálculo). Usa distancia √(0,5(1−ρ)), enlace promedio y cortes 0,3, 0,5 y 0,7. Tiene los botones Enviar, Comparar y Descargar reporte (.txt), y los pesos se pueden editar con teclado.

El mismo cálculo se repitió en Python, y una prueba unitaria exige que las dos versiones den las mismas cifras para las cinco carteras. La **quinta cartera** del grupo reparte pesos iguales entre los 26 activos y sirve como referencia ingenua.

## Resultados (corte 0,5)
| Cartera | Grupos / activos | ENC | Mayor grupo | DR | Silueta |
|---|---|---|---|---|---|
| Conservador | 8/12 | 6,04 | 24 % | 2,34 | 0,12 |
| Moderado | 10/12 | 6,56 | 25 % | 2,07 | 0,07 |
| Agresivo | 6/9 | 3,09 | 43 % | 1,47 | 0,11 |
| Markowitz | 10/12 | 6,20 | 26 % | 1,99 | 0,05 |
| Pesos iguales (referencia) | 9/26 | 5,37 | 31 % | 1,71 | 0,17 |

## Preguntas T3
**M4-1. ¿Cuál está menos diversificada?** La cartera Agresivo, con ENC 3,09: menos de la mitad que las otras tres. Sus dos mayores grupos suman el 76 % del peso y su DR es 1,47, el único por debajo de 1,5. El ENC lo muestra mejor porque cuenta los bloques efectivos y no los activos.

**M4-2. ¿Qué pasa si el corte sube de 0,5 a 0,7?** Las conclusiones se vuelven casi inútiles. Agresivo queda en 1 solo grupo (ENC 1,0) y las demás en 2 grupos, con el mayor pesando alrededor del 81 %. Todas parecen concentradas y ya no se distinguen. El corte 0,5 es el que separa las carteras.

**M4-3. ¿Qué dos carteras son casi iguales?** Moderado y Markowitz (máx. Sharpe): la distancia entre sus pesos es 0,157, tienen 10 grupos de 12 activos cada una y ENC 6,56 frente a 6,20. Para el usuario, elegir entre las dos casi no cambia la diversificación por grupos, así que la diferencia está en el retorno esperado y la volatilidad (14,3 % frente a 16,1 %).

**M4-4. ¿Qué límites tiene el reporte?** La silueta es baja (0,05 a 0,17) porque con 9 a 12 activos y correlaciones moderadas los grupos casi no se separan, y varios activos quedan solos. El reporte usa la correlación de un solo periodo, que cambia con el tiempo, y no mide retorno ni costos. Por eso describe la estructura de la cartera, pero no la certifica como buena.
