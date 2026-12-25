#!/usr/bin/env python3
"""Genera el mapa navegable de ayudas avícolas desde datos oficiales normalizados.

El HTML se entrega completo en la respuesta estática: no depende de JavaScript
para mostrar convocatorias, territorios, estados, fechas ni fuentes.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "_fuentes" / "ayudas" / "ayudas.json"
OUT = ROOT / "ayudas-avicultura"
ORIGIN = "https://granjarentable.com"
DATE_ISO = "2026-12-20"
DATE_VISIBLE = "20 de diciembre de 2026"
OG_IMAGE = ORIGIN + "/img/og-default.jpg"

COUNTRIES = [
    {
        "name": "España", "slug": "espana", "code": "ES", "scope": "por comunidad autónoma",
        "title": "Ayudas avícolas en España: mapa por CCAA | Granja Rentable",
        "description": "Consulta ayudas oficiales para avicultura en España por comunidad autónoma: seguros, puesta, sanidad y bioseguridad. Fuentes y fechas al 20-12-2026.",
        "h1": "España: ayudas oficiales para avicultura por comunidad autónoma",
        "coverage": "Se revisaron las 17 comunidades autónomas y las dos ciudades autónomas. La búsqueda municipal fue dirigida, no exhaustiva; no se verificó una ayuda municipal avícola independiente. La cobertura nacional de ENESA depende de los requisitos de cada línea.",
    },
    {
        "name": "México", "slug": "mexico", "code": "MX", "scope": "por estado y municipio",
        "title": "Apoyos avícolas en México por estado | Granja Rentable",
        "description": "Consulta 16 registros oficiales de apoyos avícolas en México por estado y municipio; distingue convocatorias, proyectos y servicio sanitario. Corte: 20-12-2026.",
        "h1": "Apoyos oficiales para avicultura en México por estado y municipio",
        "coverage": "La búsqueda municipal fue dirigida y no cubrió exhaustivamente todos los ayuntamientos ni las 16 alcaldías de Ciudad de México. El PSIA federal es un servicio zoosanitario, no una subvención individual; las reglas consultadas identifican cobertura en ocho estados.",
    },
    {
        "name": "Colombia", "slug": "colombia", "code": "CO", "scope": "por departamento y municipio",
        "title": "Ayudas para avicultura en Colombia | Granja Rentable",
        "description": "Consulta ayudas y proyectos oficiales para gallinas ponedoras en Atlántico y Meta, Colombia; incluye requisitos, montos publicados, estado y fuente.",
        "h1": "Colombia: apoyos oficiales para gallinas ponedoras en Atlántico y Meta",
        "coverage": "La revisión nacional y territorial es parcial. Se documentaron una convocatoria del departamento del Atlántico y dos convocatorias municipales en Meta; no encontrar otras aquí no prueba que no existan.",
    },
    {
        "name": "Ecuador", "slug": "ecuador", "code": "EC", "scope": "por provincia, cantón y parroquia",
        "title": "Ayudas avícolas en Ecuador por territorio | Granja Rentable",
        "description": "Revisa proyectos y entregas oficiales avícolas en Los Ríos, Imbabura, Manabí y otras provincias de Ecuador, con estado y fuentes al 20-12-2026.",
        "h1": "Ecuador: ayudas y proyectos oficiales avícolas por territorio",
        "coverage": "La revisión no fue sistemática en todas las provincias, cantones y parroquias. Se muestran únicamente los seis registros con evidencia oficial documentada; varias entradas son proyectos o entregas, no convocatorias abiertas.",
    },
    {
        "name": "Perú", "slug": "peru", "code": "PE", "scope": "por alcance nacional y territorial",
        "title": "Ayudas avícolas en Perú: subvenciones y proyectos | Granja Rentable",
        "description": "Consulta subvenciones y proyectos avícolas nacionales y territoriales de Perú: EEMRI, Tacna y Megantoni, con estado y fuentes oficiales al 20-12-2026.",
        "h1": "Perú: subvenciones y proyectos avícolas oficiales por territorio",
        "coverage": "La revisión territorial no fue exhaustiva en todos los gobiernos regionales, provincias y municipios. La subvención EEMRI está dirigida a organizaciones elegibles; los registros de Tacna y Megantoni tienen alcances y estados distintos.",
    },
    {
        "name": "Argentina", "slug": "argentina", "code": "AR", "scope": "por provincia",
        "title": "Ayudas avícolas en Argentina: Buenos Aires | Granja Rentable",
        "description": "Consulta la convocatoria oficial Agricultura Familiar en Marcha 2026 para avicultura en Buenos Aires: requisitos, montos, plazo y recurrencia documentada.",
        "h1": "Argentina: ayuda oficial para agricultura familiar avícola en Buenos Aires",
        "coverage": "La revisión se centró en la Provincia de Buenos Aires; no se revisaron sistemáticamente todas las provincias ni los municipios. El registro corresponde a una convocatoria cerrada, con recurrencia documentada por el programa.",
    },
]

RELATED = [
    ("/normativa-avicola/", "Trámites y normativa avícola por país"),
    ("/blog/registros-granja-avicola.html", "Registros productivos de una granja avícola"),
    ("/blog/bioseguridad-10-puntos-granja.html", "Bioseguridad en la granja"),
    ("/enfermedades.html", "Enfermedades avícolas y orientación educativa"),
]


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def inline(value: str) -> str:
    """Escapa texto y respeta solo negritas/cursivas de las notas de origen."""
    value = esc(value)
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"(?<!\*)\*([^*]+)\*", r"<em>\1</em>", value)
    return value


def load_records() -> list[dict]:
    records = json.loads(DATA.read_text(encoding="utf-8"))
    if len(records) != 37:
        raise ValueError(f"Se esperaban 37 registros; hay {len(records)}")
    ids = [r["id"] for r in records]
    if len(set(ids)) != len(ids):
        raise ValueError("Hay identificadores de ayuda duplicados")
    for record in records:
        if not record.get("checked") or not record.get("sources"):
            raise ValueError(f"Registro sin fecha o fuentes oficiales: {record.get('id')}")
        if not record.get("territory"):
            raise ValueError(f"Registro sin agrupación territorial: {record.get('id')}")
    return records


def json_ld(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def meta(title: str, description: str, canonical: str, schema: dict) -> str:
    structured = json_ld(schema).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Granja Rentable">
<meta property="og:locale" content="es_419">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{esc(OG_IMAGE)}">
<meta property="og:image:alt" content="Granja Rentable: recursos educativos sobre avicultura">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(OG_IMAGE)}">
<link rel="icon" href="/favicon.ico">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/ayudas-avicultura.css?v=20261220">
<script type="application/ld+json">{structured}</script>
</head>'''


def breadcrumb(items: list[tuple[str | None, str]]) -> str:
    parts = []
    for href, label in items:
        if href:
            parts.append(f'<li><a href="{esc(href)}">{esc(label)}</a></li>')
        else:
            parts.append(f'<li aria-current="page">{esc(label)}</li>')
    return '<nav class="breadcrumbs" aria-label="Migas de pan"><ol>' + "".join(parts) + "</ol></nav>"


def country_links(current: str | None = None) -> str:
    links = []
    for country in COUNTRIES:
        href = f"/ayudas-avicultura/{country['slug']}/"
        if country["slug"] == current:
            links.append(f'<li><span aria-current="page">{esc(country["name"])}</span></li>')
        else:
            links.append(f'<li><a href="{href}">{esc(country["name"])}</a></li>')
    return '<nav class="country-nav" aria-label="Países"><ul>' + "".join(links) + "</ul></nav>"


def related_links() -> str:
    items = "".join(f'<li><a href="{esc(url)}">{esc(label)}</a></li>' for url, label in RELATED)
    return f'<section class="related" aria-labelledby="related-title"><h2 id="related-title">Lecturas relacionadas</h2><ul>{items}</ul></section>'


def base_footer() -> str:
    return f'''<footer class="site-footer">
<p>Granja Rentable publica material educativo. Antes de actuar, confirma la vigencia, bases y elegibilidad con la entidad responsable.</p>
<p><a href="/">Volver a Granja Rentable</a> · <a href="/ayudas-avicultura/">Mapa de ayudas avícolas</a></p>
</footer>'''


def index_page(records: list[dict]) -> str:
    count_by_code = {c["code"]: sum(r["country_code"] == c["code"] for r in records) for c in COUNTRIES}
    url = ORIGIN + "/ayudas-avicultura/"
    title = "Mapa de ayudas avícolas por país | Granja Rentable"
    description = "Mapa navegable de 37 registros oficiales de ayudas a la avicultura en España, México, Colombia, Ecuador, Perú y Argentina. Estados y fechas revisados."
    item_list = {
        "@type": "ItemList", "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(COUNTRIES), "itemListElement": [
            {"@type": "ListItem", "position": i, "name": c["name"], "url": ORIGIN + f"/ayudas-avicultura/{c['slug']}/"}
            for i, c in enumerate(COUNTRIES, 1)
        ],
    }
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "CollectionPage", "name": title, "description": description, "url": url,
             "inLanguage": "es", "dateModified": DATE_ISO, "mainEntity": item_list},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": ORIGIN + "/"},
                {"@type": "ListItem", "position": 2, "name": "Mapa de ayudas avícolas", "item": url},
            ]},
        ],
    }
    cards = []
    for country in COUNTRIES:
        total = count_by_code[country["code"]]
        href = f"/ayudas-avicultura/{country['slug']}/"
        count_label = f"{total} {'registro oficial verificado' if total == 1 else 'registros oficiales verificados'}"
        cards.append(f'''<article class="country-card">
<h3><a href="{href}">{esc(country['name'])}</a></h3>
<p>{count_label}; consulta resultados {esc(country['scope'])}.</p>
<a class="card-link" href="{href}" aria-label="Ver ayudas oficiales para avicultura en {esc(country['name'])}">Ver registros y territorios <span aria-hidden="true">→</span></a>
</article>''')
    return "\n".join([
        meta(title, description, url, schema),
        '<body><a class="skip" href="#contenido">Saltar al contenido</a>',
        '<header class="masthead"><a class="brand" href="/">Granja Rentable</a><span>Recursos educativos de avicultura</span></header>',
        breadcrumb([("/", "Inicio"), (None, "Mapa de ayudas avícolas")]),
        '<main id="contenido" class="page-wrap">',
        f'<header class="page-intro"><p class="eyebrow">Investigación de fuentes oficiales · corte {DATE_VISIBLE}</p><h1>Mapa de ayudas y subvenciones avícolas por país</h1>',
        '<p>Explora registros de ayudas, subvenciones, seguros, servicios zoosanitarios y proyectos avícolas documentados en seis países. Cada ficha distingue si el plazo está abierto o cerrado, o si la evidencia corresponde a una entrega o proyecto.</p>',
        '<p class="notice"><strong>Alcance y cautela:</strong> se identificaron 37 registros: 22 cerrados, dos con plazo abierto/en curso, un servicio zoosanitario vigente sin ventanilla individual, dos con estado de ventanilla no especificado y diez entregas, proyectos o transferencias. La cobertura es parcial; que una ayuda no aparezca en el mapa no demuestra que no exista. La información no sustituye la convocatoria ni confirma elegibilidad.</p>',
        f'<p class="checked"><strong>Última comprobación de las fuentes:</strong> {DATE_VISIBLE}. La fecha individual figura también en cada registro.</p></header>',
        '<section aria-labelledby="countries-title"><h2 id="countries-title">Elegir país y territorio</h2><div class="country-grid">' + "".join(cards) + '</div></section>',
        related_links(),
        '</main>', base_footer(), '</body></html>',
    ])


def render_record(record: dict) -> str:
    aid_anchor = record["id"].lower()
    status_item = next((f for f in record["fields"] if f["label"].lower().startswith("estado")), None)
    status = f'<p class="status"><strong>{esc(status_item["label"])}:</strong> {inline(status_item["value"])}</p>' if status_item else ""
    fields = [f for f in record["fields"] if f is not status_item]
    details = "".join(f'<div class="field"><dt>{esc(field["label"])}</dt><dd>{inline(field["value"])}</dd></div>' for field in fields)
    sources = "".join(
        f'<li><a href="{esc(source["url"])}" target="_blank" rel="noopener noreferrer">{esc(source["title"])}</a></li>'
        for source in record["sources"]
    )
    source_note = record.get("source_note", "")
    if not source_note.startswith(("No se localizó", "La nota remite")):
        source_note = ""
    note = f'<p class="source-note">{inline(source_note)}</p>' if source_note else ""
    return f'''<article class="aid-card" id="{esc(aid_anchor)}" aria-labelledby="title-{esc(aid_anchor)}">
<header class="aid-heading"><p class="aid-code">{esc(record['id'])}</p><h3 id="title-{esc(aid_anchor)}">{esc(record['title'])}</h3>
{status}<p class="checked"><strong>Fecha de comprobación:</strong> {esc(record['checked'])}</p></header>
<dl class="aid-fields">{details}</dl>
<section class="sources" aria-label="Fuentes oficiales"><h4>Fuentes oficiales directas</h4><ul>{sources}</ul>{note}</section>
</article>'''


def country_page(country: dict, records: list[dict]) -> str:
    canonical = ORIGIN + f"/ayudas-avicultura/{country['slug']}/"
    items = sorted([r for r in records if r["country_code"] == country["code"]], key=lambda r: (r["territory"].casefold(), r["id"]))
    grouped: dict[str, list[dict]] = defaultdict(list)
    for record in items:
        grouped[record["territory"]].append(record)
    territories = list(grouped)
    item_list = {
        "@type": "ItemList", "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": len(items), "itemListElement": [
            {"@type": "ListItem", "position": i, "name": r["title"], "url": canonical + "#" + r["id"].lower()}
            for i, r in enumerate(items, 1)
        ],
    }
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "CollectionPage", "name": country["title"], "description": country["description"],
             "url": canonical, "inLanguage": "es", "dateModified": DATE_ISO, "mainEntity": item_list},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": ORIGIN + "/"},
                {"@type": "ListItem", "position": 2, "name": "Mapa de ayudas avícolas", "item": ORIGIN + "/ayudas-avicultura/"},
                {"@type": "ListItem", "position": 3, "name": country["name"], "item": canonical},
            ]},
        ],
    }
    territory_nav = "".join(f'<li><a href="#{slug_territory(t)}">{esc(t)} <span>({len(grouped[t])})</span></a></li>' for t in territories)
    sections = []
    for territory in territories:
        records_html = "".join(render_record(r) for r in grouped[territory])
        sections.append(f'<section class="territory" id="{slug_territory(territory)}"><h2>{esc(territory)}</h2>{records_html}</section>')
    body = [
        meta(country["title"], country["description"], canonical, schema),
        '<body><a class="skip" href="#contenido">Saltar al contenido</a>',
        f'<header class="masthead"><a class="brand" href="/">Granja Rentable</a><span>Mapa de ayudas avícolas</span></header>',
        breadcrumb([("/", "Inicio"), ("/ayudas-avicultura/", "Mapa de ayudas avícolas"), (None, country["name"])]),
        '<main id="contenido" class="page-wrap">',
        f'<header class="page-intro"><p class="eyebrow">{esc(country["scope"])} · fuentes comprobadas el {DATE_VISIBLE}</p><h1>{esc(country["h1"])}</h1>',
        f'<p>{len(items)} registros oficiales con detalle territorial, estado, requisitos, documentación, beneficio/plazo y enlaces a las fuentes directas.</p>',
        f'<p class="notice">{esc(country["coverage"])}</p>',
        f'<p class="checked"><strong>Última comprobación:</strong> {DATE_VISIBLE}. Cada ficha incluye su fecha individual.</p></header>',
        country_links(country["slug"]),
        '<section class="territory-index" aria-labelledby="territory-index-title"><h2 id="territory-index-title">Ir a un territorio</h2><ul>' + territory_nav + '</ul></section>',
        '<div class="territory-list">' + "".join(sections) + '</div>',
        related_links(),
        '</main>', base_footer(), '</body></html>',
    ]
    return "\n".join(body)


def slug_territory(name: str) -> str:
    import unicodedata
    normalized = unicodedata.normalize("NFKD", name.casefold())
    ascii_name = "".join(c for c in normalized if not unicodedata.combining(c))
    return "territorio-" + re.sub(r"[^a-z0-9]+", "-", ascii_name).strip("-")


def rendered_files() -> dict[Path, str]:
    records = load_records()
    pages = {OUT / "index.html": index_page(records)}
    for country in COUNTRIES:
        pages[OUT / country["slug"] / "index.html"] = country_page(country, records)
    return pages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Falla si el HTML generado difiere de los archivos guardados")
    args = parser.parse_args()
    pages = rendered_files()
    if args.check:
        stale = [str(path.relative_to(ROOT)) for path, content in pages.items() if not path.exists() or path.read_text(encoding="utf-8") != content + "\n"]
        if stale:
            print("Páginas ausentes o desactualizadas: " + ", ".join(stale), file=sys.stderr)
            return 1
        print(f"OK: {len(pages)} páginas generadas coinciden con el código y los datos.")
        return 0
    for path, content in pages.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content + "\n", encoding="utf-8")
    print(f"Generadas {len(pages)} páginas estáticas de ayudas avícolas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
