#!/usr/bin/env python3
"""Valida el mapa estático de ayudas y su cobertura SEO básica."""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "_fuentes/ayudas/ayudas.json"
OUT = ROOT / "ayudas-avicultura"
SITEMAP = ROOT / "sitemap.xml"
ORIGIN = "https://granjarentable.com"
EXPECTED = {
    "": ORIGIN + "/ayudas-avicultura/",
    "espana": ORIGIN + "/ayudas-avicultura/espana/",
    "mexico": ORIGIN + "/ayudas-avicultura/mexico/",
    "colombia": ORIGIN + "/ayudas-avicultura/colombia/",
    "ecuador": ORIGIN + "/ayudas-avicultura/ecuador/",
    "peru": ORIGIN + "/ayudas-avicultura/peru/",
    "argentina": ORIGIN + "/ayudas-avicultura/argentina/",
}
COUNTRY_COUNTS = {"ES": 8, "MX": 16, "CO": 3, "EC": 6, "PE": 3, "AR": 1}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.in_title = False
        self.description = ""
        self.canonical = ""
        self.links: list[str] = []
        self.schemas: list[str] = []
        self.in_schema = False
        self.schema_buffer: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "meta" and values.get("name") == "description":
            self.description = values.get("content") or ""
        if tag == "link" and values.get("rel") == "canonical":
            self.canonical = values.get("href") or ""
        if tag == "a" and values.get("href"):
            self.links.append(values["href"] or "")
        if tag == "script" and values.get("type") == "application/ld+json":
            self.in_schema = True
            self.schema_buffer = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        if tag == "script" and self.in_schema:
            self.schemas.append("".join(self.schema_buffer))
            self.in_schema = False
            self.schema_buffer = []

    def handle_data(self, data: str) -> None:
        self.text.append(data)
        if self.in_title:
            self.title += data
        if self.in_schema:
            self.schema_buffer.append(data)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    records = json.loads(DATA.read_text(encoding="utf-8"))
    if len(records) != 37:
        fail(f"se esperaban 37 registros y hay {len(records)}")
    if sum(len(record.get("sources", [])) for record in records) != 75:
        fail("el total de referencias oficiales no es 75")
    counts = Counter(record["country_code"] for record in records)
    if dict(counts) != COUNTRY_COUNTS:
        fail(f"conteos inesperados por país: {dict(counts)}")
    ids = [record["id"] for record in records]
    if len(ids) != len(set(ids)):
        fail("hay identificadores duplicados")

    known_pages = {"/ayudas-avicultura/" + (slug + "/" if slug else "") for slug in EXPECTED}
    page_parsers: dict[str, PageParser] = {}
    all_titles: list[str] = []
    all_descriptions: list[str] = []
    all_canonicals: list[str] = []
    for slug, expected_canonical in EXPECTED.items():
        path = OUT / slug / "index.html" if slug else OUT / "index.html"
        if not path.is_file():
            fail(f"falta la página estática {path.relative_to(ROOT)}")
        html = path.read_text(encoding="utf-8")
        parser = PageParser()
        parser.feed(html)
        parser.close()
        page_parsers[slug] = parser
        if not parser.title or not parser.description or not parser.canonical:
            fail(f"metadatos incompletos en {path.relative_to(ROOT)}")
        if parser.canonical != expected_canonical:
            fail(f"canonical incorrecto en {path.relative_to(ROOT)}: {parser.canonical}")
        if len(parser.description) < 50:
            fail(f"descripción demasiado corta en {path.relative_to(ROOT)}")
        if not parser.schemas:
            fail(f"falta JSON-LD en {path.relative_to(ROOT)}")
        for raw_schema in parser.schemas:
            try:
                json.loads(raw_schema)
            except json.JSONDecodeError as exc:
                fail(f"JSON-LD inválido en {path.relative_to(ROOT)}: {exc}")
        if "Última comprobación" not in " ".join(parser.text) and "Última comprobación de las fuentes" not in " ".join(parser.text):
            fail(f"no se muestra la fecha de comprobación en {path.relative_to(ROOT)}")
        if slug == "" and "La cobertura es parcial" not in html:
            fail("la portada no advierte que la cobertura es parcial")
        if slug and "La revisión" not in html and "La búsqueda" not in html and "Se revisaron" not in html:
            fail(f"falta nota de alcance/cobertura en {path.relative_to(ROOT)}")
        all_titles.append(parser.title)
        all_descriptions.append(parser.description)
        all_canonicals.append(parser.canonical)

    if len(set(all_titles)) != len(all_titles):
        fail("hay títulos duplicados entre las siete páginas")
    if len(set(all_descriptions)) != len(all_descriptions):
        fail("hay metadescripciones duplicadas entre las siete páginas")
    if len(set(all_canonicals)) != len(all_canonicals):
        fail("hay canonical duplicados entre las siete páginas")

    # Cada ficha debe tener datos no vacíos, una fecha comprobable y una fuente HTTPS.
    unspecified_phrase = "no especificado en la convocatoria"
    for record in records:
        if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", record.get("checked", "")):
            fail(f"fecha de comprobación inválida en {record.get('id')}")
        if not record.get("title") or not record.get("territory"):
            fail(f"faltan título o territorio en {record.get('id')}")
        fields = record.get("fields", [])
        labels = " ".join(field.get("label", "").casefold() for field in fields)
        if not fields or any(not field.get("value", "").strip() for field in fields):
            fail(f"campo vacío en {record.get('id')}")
        if "elegibilidad" not in labels and "requisitos" not in labels:
            fail(f"falta elegibilidad/requisitos en {record.get('id')}")
        if "documentación" not in labels:
            fail(f"falta documentación en {record.get('id')}")
        if "beneficio" not in labels:
            fail(f"falta beneficio/cuantía en {record.get('id')}")
        if not any(word in labels for word in ("estado", "fechas", "ejecución")):
            fail(f"falta estado/plazo en {record.get('id')}")
        if not record.get("sources"):
            fail(f"falta fuente oficial en {record.get('id')}")
        for source in record["sources"]:
            if urlparse(source.get("url", "")).scheme != "https" or not source.get("title"):
                fail(f"enlace o título de fuente inválido en {record.get('id')}")
            if source["url"] not in page_parsers[record["country_slug"]].links:
                fail(f"la fuente {source['url']} no aparece enlazada en la página de {record['country']}")
        for field in fields:
            value = field["value"].casefold()
            # Variantes afirmativas como «requisitos especificados» no son omisiones.
            if re.search(r"(?:no|sin|no se)\s+(?:ha\s+)?especificad", value) and unspecified_phrase not in value:
                fail(f"omisión sin la frase exacta requerida en {record['id']} / {field['label']}")

    for slug, parser in page_parsers.items():
        page_path = "/ayudas-avicultura/" + (slug + "/" if slug else "")
        page_file = OUT / slug / "index.html" if slug else OUT / "index.html"
        own_ids = set(re.findall(r"\bid=[\"']([^\"']+)", page_file.read_text(encoding="utf-8")))
        for href in parser.links:
            parsed = urlparse(href)
            if href.startswith("#") and href[1:] not in own_ids:
                fail(f"ancla rota {href} en {page_path}")
            if href.startswith("/ayudas-avicultura/"):
                if parsed.path not in known_pages:
                    fail(f"enlace interno de ayudas a ruta inexistente: {href}")
                if parsed.fragment:
                    target_slug = parsed.path.rstrip("/").split("/")[-1] if parsed.path != "/ayudas-avicultura/" else ""
                    target_file = OUT / target_slug / "index.html" if target_slug else OUT / "index.html"
                    target_ids = set(re.findall(r"\bid=[\"']([^\"']+)", target_file.read_text(encoding="utf-8")))
                    if parsed.fragment not in target_ids:
                        fail(f"ancla interna inexistente: {href}")

    try:
        sitemap = ET.parse(SITEMAP).getroot()
    except ET.ParseError as exc:
        fail(f"sitemap XML inválido: {exc}")
    sitemap_ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = sitemap.findall("./sm:url", sitemap_ns)
    locs = [element.findtext("sm:loc", namespaces=sitemap_ns) for element in urls]
    lastmods = {element.findtext("sm:loc", namespaces=sitemap_ns): element.findtext("sm:lastmod", namespaces=sitemap_ns) for element in urls}
    for canonical in all_canonicals:
        if locs.count(canonical) != 1:
            fail(f"canonical ausente o duplicado en sitemap: {canonical}")
        if lastmods.get(canonical) != "2026-12-20":
            fail(f"lastmod incorrecto o ausente en sitemap: {canonical}")
    css = ROOT / "css/ayudas-avicultura.css"
    if not css.is_file() or css.stat().st_size > 20_000:
        fail("falta el CSS propio o supera el límite de 20 KB")

    print("OK: 37 registros, 75 fuentes oficiales, 7 páginas estáticas; campos, fechas, enlaces, metadatos únicos, JSON-LD, cobertura, sitemap y CSS validados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
