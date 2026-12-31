#!/usr/bin/env python3
"""Apps instalables (PWA): enlaza el manifiesto en todas las páginas.

La Action lo corre después de blog/generar.py y antes de Jekyll:
- Cada registro y herramienta enlaza su propio manifiesto, para que se
  instale con su nombre y su pantalla de inicio; el resto de páginas
  enlaza el manifiesto general del sitio.
- Añade las metas de app móvil y el icono de Apple (iPhone no usa el
  manifiesto: entra por «Añadir a pantalla de inicio»).
- Carga js/pwa.js, que registra el service worker /sw.js.
- Escribe los iconos PNG en img/ desde blog/iconos_pwa.py.

Idempotente: lo que una página ya traiga puesto no se duplica, y las
páginas sin <head> o sin </body> (redirecciones) quedan igual.
Se saltan las mismas rutas que el generador: fuentes internas, las
plantillas y pruebas del blog y los destinos retirados (sin_tienda).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from iconos_pwa import escribir_iconos
from sin_tienda import retirada

# Cada app con su manifiesto: ruta de la página -> manifiesto (desde la raíz).
MANIFIESTOS_PWA = {
    "app-gallinas/index.html": "app-gallinas/manifest.webmanifest",
    "app-codornices/huevos/index.html": "app-codornices/huevos/manifest.webmanifest",
    "app-codornices/carne/index.html": "app-codornices/carne/manifest.webmanifest",
    "calculadora.html": "manifest-calculadora.webmanifest",
    "hoja-registro-puesta.html": "manifest-hoja-puesta.webmanifest",
    "calculadoras.html": "manifest-calculadoras.webmanifest",
}


def raiz_de(rel):
    return "../" * rel.count("/")


def aplicar_pwa(rel, html):
    """Enlaza el manifiesto y carga js/pwa.js en una página."""
    if "</head>" not in html or "</body>" not in html:
        return html
    # La página de error también se sirve desde rutas inexistentes anidadas.
    raiz = "/" if rel == "404.html" else raiz_de(rel)
    if 'rel="manifest"' not in html:
        enlace = f'<link rel="manifest" href="{raiz}{MANIFIESTOS_PWA.get(rel, "manifest.webmanifest")}">'
        if 'name="theme-color"' not in html:
            enlace += '\n<meta name="theme-color" content="#1F5E2E">'
        enlace += ('\n<meta name="mobile-web-app-capable" content="yes">'
                   '\n<meta name="apple-mobile-web-app-capable" content="yes">'
                   '\n<meta name="apple-mobile-web-app-title" content="Granja Rentable">'
                   f'\n<link rel="apple-touch-icon" href="{raiz}img/apple-touch-icon.png">')
        html = html.replace("</head>", enlace + "\n</head>", 1)
    if "js/pwa.js" not in html:
        html = html.replace(
            "</body>",
            f'<script defer src="{raiz}js/pwa.js?v=20261218-pwa"></script>\n</body>', 1)
    return html


def paginas(raiz):
    for ruta in sorted(raiz.rglob("*.html")):
        rel = ruta.relative_to(raiz).as_posix()
        if rel.startswith(("_", "blog/plantillas/", "blog/pruebas/", "blog/posts/")):
            continue
        if "/_" in rel or rel.startswith("_site/"):
            continue
        if retirada("/" + rel):
            continue
        yield rel, ruta


def main():
    raiz = Path(__file__).resolve().parents[1]
    escribir_iconos(raiz)
    tocadas = 0
    for rel, ruta in paginas(raiz):
        original = ruta.read_text(encoding="utf-8")
        nuevo = aplicar_pwa(rel, original)
        if nuevo != original:
            ruta.write_text(nuevo, encoding="utf-8")
            tocadas += 1
    print(f"Apps instalables: manifiesto enlazado en {tocadas} páginas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
