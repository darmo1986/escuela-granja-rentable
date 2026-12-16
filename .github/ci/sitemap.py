#!/usr/bin/env python3
"""Verifica XML generado y entregable de Jekyll; nunca publica el sitio."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ORIGEN = "https://granjarentable.com"
NORMATIVA = ORIGEN + "/normativa-avicola/index.html"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
RETIROS = Path(".github/ci/sitemap-retiros.tsv")
MARCADOR = Path("blog/pruebas/test_sitemap_guias_autonomas.py")
RETIRABLE = re.compile(
    re.escape(ORIGEN) + r"/(?:enfermedades|enfermedades/(?:acaro-rojo|coccidiosis|coriza)|blog/coriza-infecciosa-moquillo-ojos)\.html\Z"
)


def xml_urls(path):
    raiz = ET.parse(path).getroot()
    if raiz.tag != NS + "urlset":
        raise ValueError(f"{path}: se esperaba sitemap XML urlset")
    urls = Counter()
    for entrada in raiz.findall(NS + "url"):
        locs = entrada.findall(NS + "loc")
        if len(locs) != 1 or not (locs[0].text or "").strip():
            raise ValueError(f"{path}: cada entrada requiere exactamente un loc no vacío")
        loc = locs[0].text.strip()
        if not loc.startswith(ORIGEN + "/") or any(c.isspace() for c in loc):
            raise ValueError(f"{path}: URL ajena o inválida: {loc}")
        urls[loc] += 1
    if not urls:
        raise ValueError(f"{path}: sitemap vacío")
    duplicadas = sorted(u for u, n in urls.items() if n != 1)
    if duplicadas:
        raise ValueError(f"{path}: URLs duplicadas: {', '.join(duplicadas)}")
    return urls


def leer_retiros(raiz):
    ruta = raiz / RETIROS
    if not ruta.exists():
        return {}
    filas = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if not linea.strip() or linea.startswith("#"):
            continue
        url, tab, motivo = linea.partition("\t")
        if not tab or not motivo.strip() or not RETIRABLE.fullmatch(url):
            raise ValueError(f"{ruta}: retiro inválido; requiere URL clínica exacta y motivo separado por tabulador")
        if url in filas:
            raise ValueError(f"{ruta}: retiro repetido: {url}")
        filas[url] = motivo.strip()
    return filas


class Metadatos(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        d = {k: v or "" for k, v in attrs}
        if tag == "link" and "canonical" in d.get("rel", "").lower().split():
            self.canonicals.append(d.get("href"))
        if tag == "meta" and d.get("name", "").lower() in ("robots", "googlebot"):
            self.noindex |= bool({"noindex", "none"} & set(re.split(r"[\s,]+", d.get("content", "").lower())))


def comprobar(base, candidata, primera):
    base_xml = base / "sitemap.xml"
    segunda = candidata / "sitemap.xml"
    salida = candidata / "_site"
    generada = xml_urls(segunda)
    antes = xml_urls(base_xml)
    final = xml_urls(salida / "sitemap.xml")
    errores = []
    if primera.read_bytes() != segunda.read_bytes():
        errores.append("El sitemap cambió entre dos regeneraciones consecutivas.")
    if generada != final:
        errores.append("El sitemap generado y el servido por el artefacto Jekyll no coinciden.")

    norma_base, norma_final = antes[NORMATIVA], final[NORMATIVA]
    exige_normativa = bool(norma_base or (candidata / MARCADOR).is_file())
    if exige_normativa and norma_final != 1:
        errores.append("Normativa debe figurar exactamente una vez en la salida de esta candidata.")
    if norma_final:
        html = salida / "normativa-avicola/index.html"
        if not html.is_file():
            errores.append("Normativa figura en el sitemap de Jekyll pero no existe su HTML.")
        else:
            meta = Metadatos()
            meta.feed(html.read_text(encoding="utf-8"))
            if meta.noindex or meta.canonicals != [NORMATIVA]:
                errores.append("Normativa indexada en sitemap no tiene canonical exacta o declara noindex.")

    bajas = antes.keys() - final.keys()
    base_retiros, candidata_retiros = leer_retiros(base), leer_retiros(candidata)
    nuevas_autorizaciones = candidata_retiros.keys() - base_retiros.keys()
    sin_autorizacion = bajas - nuevas_autorizaciones
    sin_efecto = nuevas_autorizaciones - bajas
    errores.extend(f"Baja no autorizada: {u}" for u in sorted(sin_autorizacion))
    errores.extend(f"Excepción nueva sin pérdida correspondiente: {u}" for u in sorted(sin_efecto))
    for url in sorted(bajas & nuevas_autorizaciones):
        html = salida / url.removeprefix(ORIGEN + "/")
        if not html.is_file():
            errores.append(f"Retiro clínico sin HTML de revisión: {url}")
        else:
            meta = Metadatos()
            meta.feed(html.read_text(encoding="utf-8"))
            if not meta.noindex:
                errores.append(f"Retiro clínico declarado, pero el HTML permanece indexable: {url}")
    nuevas = final.keys() - antes.keys()
    print("### Verificación del sitemap")
    print(f"- URL distintas: base **{len(antes)}**, candidata Jekyll **{len(final)}**; altas **{len(nuevas)}**, bajas **{len(bajas)}**.")
    estado = "estricto" if exige_normativa else "base anterior al arreglo; se acepta ausencia"
    print(f"- Normativa: **{norma_base} → {norma_final}** ({estado}).")
    print(f"- Retiradas clínicas declaradas y presentes: **{len(bajas & nuevas_autorizaciones)}**.")
    for fallo in errores:
        print(f"- Fallo: {fallo}")
    return errores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("candidata", type=Path)
    parser.add_argument("primera", type=Path)
    a = parser.parse_args()
    try:
        return bool(comprobar(a.base, a.candidata, a.primera))
    except (OSError, ValueError, ET.ParseError) as err:
        print(f"### Verificación del sitemap: error\n\n- {err}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
