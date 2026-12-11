# 4. Misión 2 · Motores de sentimiento y señal de texto

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Renzo Lozano (motores) y Leonardo Panta (señal) · **Corrida:** 2026-12-10 · **Salida:** `py/salidas/texto_grupoD_salida_2026-12-10.txt` y `data_real/12_senal_texto.json`

## Qué se hizo
Se compararon cinco motores contra la etiqueta que el propio autor puso en StockTwits (alcista o bajista): VADER, Loughran-McDonald, FinBERT, un LLM libre (Qwen2.5-0.5B-Instruct) y un **quinto motor del grupo**, Twitter-RoBERTa (cardiffnlp), entrenado con tuits. Se usaron 289 mensajes etiquetados de los 10 activos. Como StockTwits respondió 403 a casi todas nuestras consultas, solo 30 son nuestros; los otros 259 vienen de la foto de respaldo del profesor (4-dic-2026) y así se declara.

Para la señal se entrenó una regresión logística con división cronológica 70/30 y se probaron tres variantes: TF-IDF, léxicos y ambos. También se midió el AUC sin las palabras que nombran al activo, y la señal por activo se encogió hacia 0,5 con K = 3, 10 y 30.

## Resultados
| Medida | Nuestro resultado | Referencia | ¿La supera? |
|---|---|---|---|
| Exactitud de RoBERTa (donde opina) | 0,801; balanceada 0,777 | tasa base 0,737 | Sí |
| Exactitud de FinBERT (donde opina) | 0,728 | tasa base 0,737 | No |
| AUC de la señal en prueba | 0,545 (IC 95 %: 0,42 a 0,66) | azar 0,5 | No: el IC incluye 0,5 |

## Preguntas T3
**M2-1. ¿Qué motor recomienda?** Recomendamos Twitter-RoBERTa. Tiene la mayor exactitud balanceada (0,777) entre los motores que opinan en al menos la mitad de los mensajes (cobertura 60,9 %), tarda 50 ms por mensaje y supera la tasa base (0,801 frente a 0,737). FinBERT empata en exactitud balanceada (0,770) pero opina solo en el 28 % y no supera la tasa base. Qwen cubre más (76,8 %), pero es 6,5 veces más lento.

**M2-2. ¿En cuántos mensajes se contradicen?** En 62 de 289 (21 %) al menos un motor dice positivo y otro negativo. El sistema no promedia etiquetas opuestas: usa solo el motor recomendado y muestra la contradicción como advertencia de incertidumbre en la página *Motores de sentimiento*.

**M2-3. ¿Cuánto baja el AUC sin las palabras del activo?** No baja: queda en 0,545 (caída 0,000). El modelo elegido usa solo los léxicos VADER y LM, que no ven el nombre del activo. Que no caiga no prueba que la señal sea buena: el AUC ya era indistinguible del azar.

**M2-4. ¿Qué evidencia haría falta para afirmar que predice el precio?** Haría falta un AUC prospectivo con IC que excluya 0,5, medido entre la señal guardada cada día y el movimiento posterior a 30 sesiones. Con 10 activos se necesitan al menos unos meses de instantáneas diarias, es decir cientos de pares señal-resultado. Hoy hay 1 día de historial (`data_real/historial_senal/`). Además, la tasa base cambió de 0,837 en entrenamiento a 0,506 en prueba.

## Límites
Muestra pequeña (87 mensajes de prueba) y etiquetas de autores, no de expertos. Ningún activo cambia de lado entre K = 3 y K = 30, porque cada uno tiene entre 44 y 103 titulares.
