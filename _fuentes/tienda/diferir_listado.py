#!/usr/bin/env python3
"""Empaqueta la portada de la tienda al desplegar, sin regenerar las fichas."""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from html import escape, unescape
from pathlib import Path
from urllib.parse import urlsplit

from limpiar_destinos import limpiar

INICIALES = 24
TARJETA = re.compile(r'<article\b[^>]*\bdata-t-card\b[^>]*>.*?</article>', re.S)
SECCION = re.compile(r'<section\b[^>]*\bid="([^"]+)"[^>]*\bdata-t-bloque\b[^>]*>')
FIN_FILTROS = '<div class="t-vacio" data-t-vacio hidden>'
DETALLE = re.compile(r'<a\b[^>]*\bclass="[^"]*\bt-detalle\b[^"]*"[^>]*\bhref="([^"]+)"')
CATEGORIA = re.compile(r'<option value="([^"]+)">(.*?)</option>')


def empaquetar(html, catalogo):
    """Devuelve portada, ruta y fragmento; falla antes de escribir ante divergencias."""
    asins = {p["asin"] for p in catalogo}
    slugs = {p["slug"] for p in catalogo}
    if not len(asins) == len(slugs) == len(catalogo):
        raise ValueError("Hay productos duplicados en el catálogo")
    tarjetas = list(TARJETA.finditer(html))
    secciones = list(SECCION.finditer(html))
    if len(catalogo) != len(tarjetas) or not secciones or html.count(FIN_FILTROS) != 1:
        raise ValueError("El listado no coincide con el catálogo o ha cambiado la plantilla")
    destinos = []
    grupos = defaultdict(list)
    cortes = []
    for i, tarjeta in enumerate(tarjetas):
        bloque = tarjeta.group()
        enlaces = DETALLE.findall(bloque)
        if len(enlaces) != 1:
            raise ValueError("Una tarjeta no tiene exactamente un enlace de ficha")
        enlace = urlsplit(unescape(enlaces[0]))
        if enlace.scheme or enlace.netloc or not (ruta := re.fullmatch(r'(?:\.\./|/)tienda/p/([^/]+)/', enlace.path)):
            raise ValueError("Enlace de ficha inesperado: " + enlaces[0])
        destinos.append(ruta.group(1))
        if i >= INICIALES:
            anteriores = [s for s in secciones if s.end() < tarjeta.start()]
            if not anteriores:
                raise ValueError("Tarjeta sin sección")
            seccion = anteriores[-1]
            if "</section>" in html[seccion.end():tarjeta.start()]:
                raise ValueError("Tarjeta fuera de sección")
            grupos[seccion.group(1)].append(bloque)
            cortes.append((tarjeta.start(), tarjeta.end()))
    if set(destinos) != slugs or len(set(destinos)) != len(destinos):
        raise ValueError("El listado no conserva todas las fichas")
    if not grupos:
        return html, None, None
    # El verificador general revisa las páginas HTML, no el HTML dentro del JSON.
    # Comprueba los mismos destinos antes de mover el trozo a su archivo diferido.
    _, heredados = limpiar("".join(bloque for grupo in grupos.values() for bloque in grupo))
    if heredados:
        raise ValueError("El listado diferido conserva botones de reseñas heredados")
    datos = json.dumps({k: "".join(v) for k, v in grupos.items()},
                       ensure_ascii=False, separators=(",", ":")).encode()
    ruta = f'listado-{hashlib.sha256(datos).hexdigest()[:16]}.json'
    for ini, fin in reversed(cortes):
        html = html[:ini] + html[fin:]
    cats = {p["categoria_slug"] for p in catalogo}
    enlaces = []
    for clave, etiqueta in CATEGORIA.findall(html):
        if clave in cats:
            if not re.fullmatch(r"[a-z0-9-]+", clave):
                raise ValueError("Categoría con ruta inesperada: " + clave)
            enlaces.append(f'<li><a href="/tienda/c/{clave}/">{escape(unescape(etiqueta))}</a></li>')
            cats.remove(clave)
    if cats:
        raise ValueError("Hay categorías sin enlace estático alternativo")
    fallback = (
        f'<div data-t-listado="/tienda/{ruta}" data-t-total="{len(catalogo)}">'
        '<p data-t-estado hidden role="status"></p>'
        '<details class="t-nota"><summary>Explorar las categorías sin el buscador</summary>'
        '<ul>' + "".join(enlaces) + "</ul></details></div>\n"
    )
    # La página completa y la diferida pueden coexistir en caché durante un despliegue.
    for archivo in ("tienda/tienda.js", "tienda/imagenes-respaldo.js", "js/site.js"):
        patron = re.compile(rf'({re.escape(archivo)}\?v=[^"]+)(")')
        html, n = patron.subn(r"\1-listado1\2", html)
        if n != 1:
            raise ValueError(f"No se encuentra la versión de {archivo} para invalidar caché")
    return html.replace(FIN_FILTROS, fallback + FIN_FILTROS, 1), ruta, datos


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("salida", type=Path, help="Directorio del sitio ya construido (por ejemplo, _site)")
    salida = parser.parse_args().salida.resolve()
    raiz = Path(__file__).resolve().parents[2]
    if salida == raiz:
        parser.error("Se debe indicar la salida construida, no el código fuente")
    tienda = salida / "tienda"
    portada = tienda / "index.html"
    html = portada.read_text(encoding="utf-8")
    catalogo = json.loads((tienda / "catalogo.json").read_text(encoding="utf-8"))
    nuevo, ruta, datos = empaquetar(html, catalogo)
    if ruta:
        (tienda / ruta).write_bytes(datos)
        portada.write_text(nuevo, encoding="utf-8")
        print(f"Tienda: {len(catalogo)} productos; {INICIALES} en la portada, "
              f"{len(catalogo) - INICIALES} bajo demanda. "
              f"HTML {len(html.encode())} → {len(nuevo.encode())} bytes; "
              f"fragmento diferido {len(datos)} bytes.")


if __name__ == "__main__":
    main()
