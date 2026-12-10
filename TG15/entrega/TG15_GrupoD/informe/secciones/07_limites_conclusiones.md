# 7. Límites y conclusiones

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Leslie Diaz · **Corrida:** 2026-12-10

**Conclusiones.**
- El sistema publica con datos reales las cuatro misiones y los Temas 9 a 14. Cada cifra va junto a su referencia ingenua y un validador impide publicar archivos mal formados.
- Lo que sí supera a su referencia es la estructura: el clustering frente al sector, el grafo frente a la red aleatoria y la diversificación de las carteras. Lo que no la supera es la predicción: ARIMA, la mayoría de clasificadores y regresores, y la señal de texto (AUC 0,545, con IC que incluye el azar).
- El quinto motor (Twitter-RoBERTa) es la mejor opción para etiquetar sentimiento en mensajes cortos, pero acertar el ánimo del autor no es predecir el precio.

**Límites.**
- Solo hay 1 día de historial prospectivo.
- El 90 % de los mensajes etiquetados viene del respaldo del profesor.
- Las noticias son una sola foto, y la tasa base cambió mucho entre entrenamiento y prueba.
- La deriva (PSI «revisar») indica que los modelos del sistema deberían reentrenarse.

**Trabajo futuro.** Acumular instantáneas diarias durante semanas y medir el AUC prospectivo de la señal de texto con su intervalo de confianza.

Material educativo: no es asesoría de inversión.
