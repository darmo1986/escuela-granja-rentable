#!/usr/bin/env python3
"""Aserciones del Encargo 22 sobre el artefacto, sin activar ningún borrador."""
from pathlib import Path
import re
import sys
from urllib.parse import urljoin

from sitemap import Metadatos, NORMATIVA, ORIGEN, leer_retiros, xml_urls

PAGINAS = (
    "datos-del-lote/index.html", "zona-academica-avicola/index.html",
    "granja-avicola-escalas/index.html", "granja-avicola-escalas/gallinas-ponedoras.html",
    "granja-avicola-escalas/pollos-engorde.html", "granja-avicola-escalas/codornices.html",
    "material-profesional/maquinaria-de-nave.html",
)

def main(path):
    raiz = Path(path)
    sitio = raiz / "_site"
    mapa = xml_urls(sitio / "sitemap.xml")
    errores = []
    for pagina in PAGINAS:
        ruta = sitio / pagina
        if not ruta.is_file():
            errores.append(f"No existe el borrador en el HTML construido: {pagina}")
            continue
        meta = Metadatos()
        meta.feed(ruta.read_text(encoding="utf-8"))
        url = ORIGEN + "/" + pagina
        alternativas = {url}
        if pagina.endswith("/index.html"):
            alternativas.add(ORIGEN + "/" + pagina.removesuffix("index.html"))
        if not meta.noindex:
            errores.append(f"Borrador sin noindex: {pagina}")
        if alternativas.intersection(mapa):
            errores.append(f"Borrador incluido en el sitemap: {pagina}")
        if len(meta.canonicals) != 1 or urljoin(url, meta.canonicals[0]) not in alternativas:
            errores.append(f"Canonical no reconocida para {pagina}: {meta.canonicals}")
    candidatos = (raiz / ".github/ci/encargo22-articulos.txt").read_text(encoding="utf-8").splitlines()
    if not candidatos or len(candidatos) != len(set(candidatos)):
        errores.append("Inventario de originales del #657 vacío o con duplicados.")
    for nombre in candidatos:
        match = re.fullmatch(r"_articulos/\d{4}-\d{2}-\d{2}-([a-z0-9-]+)\.md", nombre)
        if not match:
            errores.append(f"Ruta de original inválida: {nombre}")
            continue
        texto = (raiz / nombre).read_text(encoding="utf-8")
        cabecera = texto.split("---", 2)
        if len(cabecera) != 3 or not re.search(r"^borrador:\s*true\s*$", cabecera[1], re.M):
            errores.append(f"Original inesperadamente activado: {nombre}")
        slug = match[1]
        html = "blog/" + slug + ".html"
        if (sitio / html).exists() or ORIGEN + "/" + html in mapa:
            errores.append(f"Original #657 ya sale en artefacto o XML: {html}")
    base = xml_urls(Path("baseline/sitemap.xml"))
    altas = sorted(mapa.keys() - base.keys())
    bajas = sorted(base.keys() - mapa.keys())
    if altas != [NORMATIVA]:
        errores.append(f"Altas imprevistas: {altas}")
    if set(bajas) != leer_retiros(raiz).keys():
        errores.append(f"Las bajas no coinciden con la lista exacta: {bajas}")
    tienda = sum(u.startswith(ORIGEN + "/tienda/") for u in mapa)
    tienda_base = sum(u.startswith(ORIGEN + "/tienda/") for u in base)
    if tienda != tienda_base or any(u.startswith(ORIGEN + "/tienda/") for u in altas + bajas):
        errores.append("Cambió el inventario de tienda.")
    print("### Revisión del Encargo 22 en el HTML construido")
    print(f"- {len(PAGINAS)} rutas de borrador verificadas por presencia, noindex y exclusión XML.")
    print(f"- {len(candidatos)} originales auditados del #657, sin generar ficha pública.")
    print(f"- Rutas de tienda: {tienda_base} → {tienda}, sin pérdida ni reemplazo.")
    for url in altas:
        print(f"- Alta: {url}")
    for url in bajas:
        print(f"- Baja deliberada: {url}")
    for error in errores:
        print(f"- Fallo: {error}")
    return bool(errores)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
