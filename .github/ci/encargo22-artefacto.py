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
    "material-profesional/alimentacion-automatica.html",
    "material-profesional/clima-de-nave.html",
    "material-profesional/lineas-de-bebederos.html",
    "material-profesional/recogida-clasificacion-huevos.html",
    "material-profesional/incubacion-por-tandas.html",
    "material-profesional/equipo-codornices.html",
)


class PaginaNormativa(Metadatos):
    """Comprueba el selector estático y sus destinos en la salida de Jekyll."""

    def __init__(self):
        super().__init__()
        self.titulos = 0
        self.cabecera = self.logo = self.selector = False
        self.enlaces = []
        self.fichas = []

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        datos = dict(attrs)
        visible = "hidden" not in datos and datos.get("aria-hidden") != "true"
        if tag == "h1" and visible:
            self.titulos += 1
        if tag == "header":
            self.cabecera = visible
        if self.cabecera and tag == "img" and visible and datos.get("src") == "/img/logo-claro.svg":
            self.logo = True
        if tag == "ul" and datos.get("id") == "lista-paises":
            self.selector = visible
        if self.selector and tag == "a" and visible:
            self.enlaces.append(datos.get("href"))
        if tag == "article" or (tag == "section" and "parcial" in (datos.get("class") or "").split()):
            if visible and datos.get("id"):
                self.fichas.append("#" + datos["id"])

    def handle_endtag(self, tag):
        if tag == "ul":
            self.selector = False
        if tag == "header":
            self.cabecera = False


def comprobar_normativa(sitio, mapa):
    errores = []
    if mapa[NORMATIVA] != 1 or NORMATIVA.removesuffix("index.html") in mapa:
        errores.append("Se requiere una sola URL de Normativa en el sitemap, sin alias.")
    ruta = sitio / "normativa-avicola/index.html"
    if not ruta.is_file():
        return errores + ["Falta el HTML de Normativa."]
    meta = PaginaNormativa()
    meta.feed(ruta.read_text(encoding="utf-8"))
    meta.close()
    if meta.noindex or meta.canonicals != [NORMATIVA]:
        errores.append("Normativa debe ser indexable con una única canonical exacta.")
    if meta.titulos != 1:
        errores.append("Normativa requiere un solo H1 visible.")
    if not meta.logo or not (sitio / "img/logo-claro.svg").is_file():
        errores.append("Falta el logo de la cabecera de Normativa o su archivo.")
    if (len(meta.enlaces) != len(meta.fichas) or len(set(meta.fichas)) < 13
            or len(set(meta.enlaces)) != len(meta.enlaces) or set(meta.enlaces) != set(meta.fichas)):
        errores.append("El selector de Normativa debe enlazar a todas las fichas visibles sin duplicados.")
    return errores


def main(path):
    raiz = Path(path)
    sitio = raiz / "_site"
    mapa = xml_urls(sitio / "sitemap.xml")
    errores = comprobar_normativa(sitio, mapa)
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
        if len(meta.canonicals) != 1 or not meta.canonicals[0] or urljoin(url, meta.canonicals[0]) not in alternativas:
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
    print("- Normativa: URL única, canonical, indexabilidad, H1, logo y selector de países.")
    print(f"- {len(PAGINAS)} rutas de borrador comprobadas por presencia, canonical, noindex y exclusión XML.")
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
