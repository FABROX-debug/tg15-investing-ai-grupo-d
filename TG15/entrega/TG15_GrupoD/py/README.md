# py

- Copia final de los módulos nuevos de `pipeline/` (Fabrizio los copia al final desde `main`).
- `salidas/`: lo que imprime cada módulo al correr, guardado como `<modulo>_salida_AAAA-MM-DD.txt`. Cada uno sube la suya. El informe cita estas cifras.

Ejemplo para guardar la salida:

```bash
python -m pipeline.texto_noticias 2>&1 | tee TG15/entrega/TG15_GrupoD/py/salidas/texto_noticias_salida_$(date +%F).txt
```

Semilla 2026 en todo. Anotar al inicio de cada salida las versiones de las librerías usadas.
