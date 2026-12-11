"""Crea (una sola vez) las páginas TG15 con la misma estructura que el resto del sitio y su JS mínimo.
No sobrescribe una página o un JS que ya existan."""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "TG15" / "herramientas"))
from agregar_textos import aplicar  # noqa: E402

# id, archivo JSON, título es, título en, subtítulo es, subtítulo en
PAGINAS = [
    ("noticias", "11_noticias_calidad.json", "Noticias y calidad", "News and quality",
     "Noticias de varias fuentes sobre los activos del grupo y la calidad de la cobertura de cada uno.",
     "News from several sources about the group's assets and the coverage quality of each one."),
    ("sentimiento", "12_senal_texto.json", "Motores de sentimiento", "Sentiment engines",
     "Cinco motores de sentimiento comparados con la etiqueta que puso el autor de cada mensaje.",
     "Five sentiment engines compared with the label each message's author set."),
    ("senal_texto", "12_senal_texto.json", "Señal de texto", "Text signal",
     "Probabilidad de que lo escrito sobre cada activo sea alcista, frente a la mediana del universo.",
     "Probability that what is written about each asset is bullish, against the universe median."),
    ("clustering_carteras", "13_clustering_carteras.json", "Clustering de carteras", "Portfolio clustering",
     "¿Una cartera está diversificada de verdad? Envíala al módulo de clustering y compara las carteras del sistema.",
     "Is a portfolio really diversified? Send it to the clustering module and compare the system's portfolios."),
    ("clustering_activos", "14_clustering_activos.json", "Clustering de activos", "Asset clustering",
     "Grupos de activos que se mueven juntos, con jerárquico y K-medias, frente a la agrupación por sector.",
     "Groups of assets that move together, with hierarchical clustering and K-means, against grouping by sector."),
    ("grafo_correlacion", "16_grafo_correlacion.json", "Grafo de correlación", "Correlation graph",
     "Red de activos unidos por su correlación, con su centralidad, frente a una red aleatoria de la misma densidad.",
     "Network of assets linked by their correlation, with centrality, against a random network of the same density."),
    ("series_tiempo", "15_series_tiempo.json", "Series de tiempo", "Time series",
     "Pronóstico con su banda para los activos del grupo, frente a la persistencia.",
     "Forecast with its band for the group's assets, against persistence."),
    ("interpretabilidad", "17_interpretabilidad.json", "Interpretabilidad y monitoreo", "Interpretability and monitoring",
     "Qué usa el modelo para decidir y si hoy se puede confiar en él, con un semáforo de monitoreo.",
     "What the model uses to decide and whether it can be trusted today, with a monitoring traffic light."),
]

HTML = """<!doctype html>
<html lang="es-PE"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title data-i18n="{id}.titulo_pagina">{titulo} · Ernesto Investing AI</title><link rel="stylesheet" href="css/styles.css">
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0b4f9c"><link rel="icon" href="assets/app/icono-192.png" type="image/png"><link rel="apple-touch-icon" href="assets/app/apple-touch-icon.png">
{alternos}</head>
<body data-page="{id}">
<script src="js/lib/i18n-calidad.js"></script>
<script src="js/common.js"></script>
<main>
<h1 data-i18n="{id}.titulo">{titulo}</h1>
<p class="sub" data-i18n="{id}.sub">{sub}</p>
<p class="aviso" role="note"></p><!-- hueco del aviso: lo llena js/common.js -->
<div id="tg15-cuerpo" aria-live="polite"></div>
<p class="mut" data-i18n="tg15.aviso_educativo">{aviso}</p>
<script src="js/{id}.js"></script>
</main></body></html>
"""

JS = """/* {titulo} ({id}.html) — TG15 Grupo D. Lee data_real/{json} (siempre datos reales del pipeline del grupo).
   Estructura del módulo de referencia (js/clasificacion.js): modelo de vista puro + pintado + EIA.modulo. */
(function (global) {{
  "use strict";
  const comun = global.EIA ? global : require("./common.js");
  const EIA = comun.EIA;
  const ARCHIVO = "{json}";

  if (typeof module !== "undefined" && module.exports) module.exports = {{ ARCHIVO }};
  if (typeof document === "undefined") return;
  const t = EIA.t, esc = EIA.esc;

  function pintar(d) {{
    const caja = document.getElementById("tg15-cuerpo");
    if (!d) {{ caja.innerHTML = `<p class="mut">${{esc(t("tg15.sin_datos", {{ archivo: ARCHIVO }}))}}</p>`; return; }}
    caja.innerHTML = `<p class="mut">${{esc(t("tg15.en_construccion"))}}</p>`;
  }}

  EIA.modulo({{
    id: "{id}",
    cargar: () => EIA.datos(ARCHIVO, {{ modo: "real" }}).catch(() => null),
    pintar
  }});
}})(typeof window !== "undefined" ? window : globalThis);
"""

if __name__ == "__main__":
    tags = [i["tag"] for i in json.loads((RAIZ / "locales" / "index.json").read_text(encoding="utf-8"))["idiomas"]]
    textos = {
        "tg15.aviso_educativo": {"es": "Módulo del Grupo D con datos reales del pipeline del grupo. Material educativo: no es asesoría de inversión.",
                                 "en": "Group D module with real data from the group's pipeline. Educational material: not investment advice."},
        "tg15.sin_datos": {"es": "Todavía no hay datos: falta {archivo} en data_real. Se genera en la próxima corrida del pipeline.",
                           "en": "No data yet: {archivo} is missing from data_real. It is generated in the next pipeline run."},
        "tg15.en_construccion": {"es": "Módulo en construcción.", "en": "Module under construction."},
        "nav.bloque_texto": {"es": "Texto", "en": "Text"},
    }
    for id_, js, tit, tit_en, sub, sub_en in PAGINAS:
        textos[f"nav.{id_}"] = {"es": tit, "en": tit_en}
        textos[f"{id_}.titulo_pagina"] = {"es": f"{tit} · Ernesto Investing AI", "en": f"{tit_en} · Ernesto Investing AI"}
        textos[f"{id_}.titulo"] = {"es": tit, "en": tit_en}
        textos[f"{id_}.sub"] = {"es": sub, "en": sub_en}
        textos[f"aviso.profesor.{id_}"] = {"es": "Este módulo muestra siempre los datos reales que publica el pipeline del grupo.",
                                           "en": "This module always shows the real data published by the group's pipeline."}
        alternos = "\n".join(f'<link rel="alternate" hreflang="{g}" href="{id_}.html?lang={g}">' for g in tags)
        alternos += f'\n<link rel="alternate" hreflang="x-default" href="{id_}.html">'
        html = RAIZ / f"{id_}.html"
        if not html.exists():
            html.write_text(HTML.format(id=id_, titulo=tit, sub=sub, alternos=alternos, aviso=textos["tg15.aviso_educativo"]["es"]), encoding="utf-8", newline="\n")
        jsr = RAIZ / "js" / f"{id_}.js"
        if not jsr.exists():
            jsr.write_text(JS.format(id=id_, titulo=tit, json=js), encoding="utf-8", newline="\n")
    print("textos:", aplicar(textos))
