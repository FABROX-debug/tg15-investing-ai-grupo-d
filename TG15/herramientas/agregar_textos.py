"""Agrega textos (claves i18n) a los 12 diccionarios del sitio de una sola vez.

Las pruebas exigen que es-PE, en-US y los 10 idiomas en borrador tengan las MISMAS claves (qu-PE es parcial y no se
toca). Los idiomas en borrador reciben el texto en inglés hasta que alguien los traduzca.
Recuerda: los textos NO pueden llevar dígitos (cifras de datos); usa parámetros {n}, {k}, {corte}...

Uso: python TG15/herramientas/agregar_textos.py textos.json
textos.json: {"noticias.titulo": {"es": "Noticias", "en": "News"}, ...}
Si la clave ya existe, se reemplaza."""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
LOC = RAIZ / "locales"


def poner(d, clave, valor):
    partes = clave.split(".")
    for p in partes[:-1]:
        d = d.setdefault(p, {})
    d[partes[-1]] = valor


def aplicar(textos):
    idiomas = json.loads((LOC / "index.json").read_text(encoding="utf-8"))["idiomas"]
    for i in idiomas:
        tag = i["tag"]
        ruta = LOC / f"{tag}.json"
        d = json.loads(ruta.read_text(encoding="utf-8"))
        if d.get("_meta", {}).get("parcial") or i.get("parcial"):
            continue
        for clave, t in textos.items():
            poner(d, clave, t["es"] if tag == "es-PE" else t["en"])
        ruta.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return len(textos)


if __name__ == "__main__":
    print("claves agregadas:", aplicar(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
