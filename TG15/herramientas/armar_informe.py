"""Arma TG15_GrupoD_Informe.docx a partir de informe/secciones/0*.md (encabezados, párrafos, listas, tablas y figuras).
Uso: python TG15/herramientas/armar_informe.py   (desde la raíz del repo; requiere python-docx)"""
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

RAIZ = Path(__file__).resolve().parents[2]
ENT = RAIZ / "TG15" / "entrega" / "TG15_GrupoD"
SEC = ENT / "informe" / "secciones"
FIGURAS = {  # texto con que empieza la línea «Figura N.» → imagen
    "Figura 1.": ENT / "uml" / "M2_UML_Componentes.png",
    "Figura 2.": ENT / "evidencias" / "01_noticias.jpg",
}
EXTRA = {  # imágenes que se agregan al final de una sección
    "04_M2_texto.md": [("Figura 3. Página Motores de sentimiento.", ENT / "evidencias" / "02_sentimiento.jpg"),
                       ("Figura 4. Página Señal de texto.", ENT / "evidencias" / "03_senal_texto.jpg")],
    "05_M3_integracion_modelos.md": [("Figura 5. Recomendaciones con cuatro señales (BHP cambia con el texto).", ENT / "evidencias" / "04_recomendaciones_cuatro_senales.jpg"),
                                     ("Figura 6. Clustering de activos: dendrograma de Ward.", ENT / "evidencias" / "06_clustering_activos.jpg")],
    "06_M4_clustering.md": [("Figura 7. Comparación de las cinco carteras.", ENT / "evidencias" / "05_clustering_carteras.jpg")],
}


def en_linea(p, texto):
    """Negrita (**x**), cursiva (*x*) y código (`x`)."""
    for parte in re.split(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)", texto):
        if not parte:
            continue
        if parte.startswith("**"):
            p.add_run(parte[2:-2]).bold = True
        elif parte.startswith("`"):
            r = p.add_run(parte[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(9)
        elif parte.startswith("*") and parte.endswith("*") and len(parte) > 2:
            p.add_run(parte[1:-1]).italic = True
        else:
            p.add_run(parte)


def figura(doc, ruta, pie):
    if ruta.exists():
        doc.add_picture(str(ruta), width=Cm(13))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c = doc.add_paragraph(); en_linea(c, pie); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in c.runs:
        r.font.size = Pt(9)


def tabla(doc, filas):
    celdas = [[c.strip() for c in f.strip().strip("|").split("|")] for f in filas if not re.match(r"^\|\s*-", f)]
    t = doc.add_table(rows=len(celdas), cols=len(celdas[0]))
    t.style = "Light Grid Accent 1"
    for i, f in enumerate(celdas):
        for j, v in enumerate(f[: len(celdas[0])]):
            par = t.cell(i, j).paragraphs[0]
            en_linea(par, v)
            for r in par.runs:
                r.font.size = Pt(9)
                if i == 0:
                    r.bold = True


def main():
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2)
    doc.add_heading("TG15 · Investing AI con texto, modelos del curso y clustering de carteras", 0)
    p = doc.add_paragraph(); en_linea(p, "**Grupo D** · Minería de Datos · 10 de diciembre de 2026")
    doc.add_paragraph("Integrantes: Fabrizio Huaytalla, Franco Matos, Renzo Lozano, Leonardo Panta, Kevin Mendoza, "
                      "Yosef Vasquez, Jhan Reyes, Leslie Diaz e Hilton Calderón.")
    p = doc.add_paragraph(); en_linea(p, "Sitio: https://fabrox-debug.github.io/tg15-investing-ai-grupo-d/ · Repositorio: https://github.com/FABROX-debug/tg15-investing-ai-grupo-d")
    for md in sorted(SEC.glob("0*.md")):
        lineas, i = md.read_text(encoding="utf-8").splitlines(), 0
        while i < len(lineas):
            l = lineas[i]
            if l.startswith("# "):
                doc.add_heading(l[2:], 1)
            elif l.startswith("## "):
                doc.add_heading(l[3:], 2)
            elif l.startswith("|"):
                bloque = []
                while i < len(lineas) and lineas[i].startswith("|"):
                    bloque.append(lineas[i]); i += 1
                tabla(doc, bloque); doc.add_paragraph()
                continue
            elif l.startswith("- "):
                en_linea(doc.add_paragraph(style="List Bullet"), l[2:])
            elif l.startswith("Figura "):
                clave = l.split(" ", 2)[0] + " " + l.split(" ", 2)[1]
                figura(doc, FIGURAS.get(clave, Path("-")), l)
            elif l.strip() and not l.startswith("<!--"):
                en_linea(doc.add_paragraph(), l)
            i += 1
        for pie, ruta in EXTRA.get(md.name, []):
            figura(doc, ruta, pie)
    salida = ENT / "informe" / "TG15_GrupoD_Informe.docx"
    doc.save(salida)
    print("informe:", salida.relative_to(RAIZ))


if __name__ == "__main__":
    main()
