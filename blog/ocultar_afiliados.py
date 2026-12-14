#!/usr/bin/env python3
"""Oculta el programa propio en la copia de compilación; no toca afiliación de Amazon."""
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

RUTAS = {"afiliados.html", "afiliados-condiciones.html"}
ANCHOR = r"<a\b[^>]*>(?:(?!</?a\b).)*?</a\s*>"
ENLACES = re.compile(rf"<li\b[^>]*>\s*(?P<li>{ANCHOR})\s*</li\s*>|(?P<a>{ANCHOR})", re.I | re.S)
HREF = re.compile(r"""\bhref\s*=\s*(["'])(.*?)\1""", re.I | re.S)
SITEMAP = re.compile(r"<loc>\s*([^<]+?)\s*</loc>", re.I)


def programa_propio(href):
    url = urlsplit(href)
    if url.netloc and url.hostname not in {"granjarentable.com", "www.granjarentable.com"}:
        return False
    return url.path.removeprefix("@@RAIZ@@").rstrip("/").rsplit("/", 1)[-1].lower() in RUTAS


def sin_enlaces(html):
    def quitar(m):
        enlace = m["li"] or m["a"]
        atributos = enlace.split(">", 1)[0]
        valor = HREF.search(atributos)
        return "" if valor and programa_propio(valor[2]) else m[0]
    return ENLACES.sub(quitar, html)


def html_publicos(raiz):
    for p in raiz.rglob("*.html"):
        if not any(x.startswith(("_", ".")) for x in p.relative_to(raiz).parts):
            yield p


def verificar_ocultos(raiz):
    errores = []
    for nombre in sorted(RUTAS | {"_archivo-afiliados"}):
        if (raiz / nombre).exists():
            errores.append(f"Programa propio aún en salida pública: {nombre}")
    sitemap = raiz / "sitemap.xml"
    if sitemap.is_file() and any(programa_propio(u) for u in SITEMAP.findall(sitemap.read_text(encoding="utf-8"))):
        errores.append("Rutas del programa propio aún en sitemap.xml")
    for p in html_publicos(raiz):
        html = p.read_text(encoding="utf-8")
        if any(programa_propio(href[1]) for href in HREF.findall(html)):
            errores.append(f"Enlace público al programa propio: {p.relative_to(raiz)}")
    return errores


def ocultar(raiz):
    cambiadas = 0
    for p in html_publicos(raiz):
        anterior = p.read_text(encoding="utf-8")
        nuevo = sin_enlaces(anterior)
        if anterior != nuevo:
            p.write_text(nuevo, encoding="utf-8")
            cambiadas += 1
    return cambiadas


if __name__ == "__main__":
    print(f"Afiliados: navegación retirada en {ocultar(Path(sys.argv[1]))} páginas de la compilación.")
