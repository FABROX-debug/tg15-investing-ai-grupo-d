# 5. Misión 3 · Integración y modelos del curso

**Elaboró:** Fabrizio Huaytalla, con asistencia de IA (ver `hpe/registro_IA.md`) · **Expone en el video:** Kevin Mendoza (parte A), Yosef Vasquez (T9 y T11), Jhan Reyes (T10 y T12) y Leslie Diaz (T13 y T14) · **Corrida:** 2026-12-10

## Parte A: cuarta señal
La recomendación ahora usa cuatro señales: clasificadores (05), regresión (06), tendencia (10) y texto (12). La de texto vota SUBE si su probabilidad encogida (K = 10) supera 0,5. Hay SUBE con 3 o 4 votos y BAJA con 0 o 1; en un empate 2 a 2 decide la de los clasificadores, con fuerza baja. Si falta el archivo 12, rige la regla de tres de siempre. Cada día se guarda una instantánea en `data_real/historial_senal/`.

**M3-1. ¿Cuántos activos cambian de recomendación?** Cambia 1 de 10: BHP pasa de BAJA a SUBE. Con tres señales iba 1 a 2 (regresión y tendencia en contra). El texto (0,532) empata 2 a 2 y el desempate lo dan los clasificadores, que dicen SUBE (15 de 18 modelos).

**M3-2. ¿Qué dice la prueba de permutación?** Con 2000 barajadas de la señal entre los 10 activos cambian en promedio 0,51 recomendaciones, y la señal real cambia 1. El valor p es 0,51. El efecto del texto no se distingue del que produciría una señal asignada al azar.

## Parte B: modelos de los Temas 9 a 14
| Tema | Modelo | Nuestro resultado | Referencia ingenua | ¿La supera? |
|---|---|---|---|---|
| 9 | Clustering jerárquico (Ward), K = 8 | silueta 0,183 | agrupar por sector: −0,032 | Sí |
| 10 | ARIMA por activo | 2 de 10 activos; mejora media −8,1 % | persistencia | No en 8 de 10 |
| 11 | Grafo de correlación (ρ ≥ 0,5) | agrupamiento 0,63 | red aleatoria: p95 0,28 | Sí |
| 12 | Regresores del sistema | 8 de 18 | persistencia | Solo 8 |
| 13 | Clasificadores del sistema | 4 de 18 superan la tasa base 0,559; 15 de 18 con AUC > 0,5 | tasa base | Pocos |
| 14 | Importancia del bosque | Spearman −0,14 con la permutación | permutación | No |

**M3-3. ¿Qué modelos quedaron desplegados?** Los seis temas del 9 al 14 están desplegados, cada uno con su página y su archivo (14 a 17; los Temas 12 y 13 usan los archivos 05 y 06 del sistema). No quedó desplegado un modelo de tópicos ni una validación prospectiva real, que necesita semanas de datos. El mayor obstáculo fue el peso de los modelos de texto: no se pueden correr en Actions cada día, por eso se corren en local y se versionan con fecha.

**M3-4. ¿Qué referencia supera cada modelo?** Superan su referencia el clustering (frente al sector) y el grafo (frente a la red aleatoria). No la superan ARIMA en 8 de 10 activos, 10 de los 18 regresores, 14 de los 18 clasificadores, la importancia propia del bosque (frente a la permutación) ni la señal de texto (frente al azar). El semáforo PSI marca «revisar»: 9 de 19 variables derivaron en las últimas 60 sesiones.
