#!/usr/bin/env python3
"""Comprueba que el sitemap que publicará Jekyll contiene todas las noticias publicadas."""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "blog"))
import generar  # noqa: E402

SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
NEWS_ROOT = generar.SITIO + "/noticias/"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    noticias, errores = generar.cargar_noticias(ROOT, incluir_borradores=False)
    if errores:
        fail("no se pudieron leer las fuentes de noticias: " + " | ".join(errores))
    publicadas = [noticia for noticia in noticias if noticia["publicar"]]

    errores, archivos, _ = generar.planificar(ROOT, incluir_borradores=False)
    if errores:
        fail("el generador no pudo preparar el sitemap: " + " | ".join(errores))
    sitemap_text = archivos.get("sitemap.xml")
    if not sitemap_text:
        fail("el plan de publicación no contiene sitemap.xml")
    try:
        root = ET.fromstring(sitemap_text)
    except ET.ParseError as exc:
        fail(f"el sitemap generado no es XML válido: {exc}")

    urls: list[str] = []
    lastmods: dict[str, str | None] = {}
    for item in root.findall("sm:url", SITEMAP_NS):
        loc = item.findtext("sm:loc", namespaces=SITEMAP_NS)
        if not loc:
            continue
        urls.append(loc)
        lastmods[loc] = item.findtext("sm:lastmod", namespaces=SITEMAP_NS)
    counts = Counter(urls)

    if counts[NEWS_ROOT] != 1:
        fail(f"el índice {NEWS_ROOT} debe aparecer exactamente una vez")
    expected: dict[str, str] = {}
    for noticia in publicadas:
        url = NEWS_ROOT + noticia["slug"] + ".html"
        expected[url] = noticia["actualizado"].isoformat()
        if f"noticias/{noticia['slug']}.html" not in archivos:
            fail(f"no se generó la página de una noticia publicada: {url}")
        if counts[url] != 1:
            fail(f"la noticia publicada debe figurar exactamente una vez en sitemap.xml: {url}")
        if lastmods.get(url) != expected[url]:
            fail(f"lastmod ausente o incorrecto para {url}: {lastmods.get(url)}")

    actual_news = {
        url for url in urls
        if url.startswith(NEWS_ROOT) and url != NEWS_ROOT and url.endswith(".html")
    }
    if actual_news != set(expected):
        fail("el conjunto de URLs de noticias del sitemap no coincide con las publicadas; "
             f"faltan={sorted(set(expected) - actual_news)}, sobran={sorted(actual_news - set(expected))}")

    print(f"OK: {len(publicadas)} noticias publicadas están en sitemap.xml una sola vez; no hay páginas de borrador.")
    print(f"{NEWS_ROOT} | lastmod={lastmods.get(NEWS_ROOT) or 'no especificado'}")
    for url in sorted(expected):
        print(f"{url} | lastmod={expected[url]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
