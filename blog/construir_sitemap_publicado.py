#!/usr/bin/env python3
"""Construye sitemap.xml desde las páginas HTML finales que Jekyll publicará."""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit

ORIGEN = "https://granjarentable.com"
HOST = "granjarentable.com"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", NS)


class Metadatos(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.canonicals: list[str] = []
        self.directivas_robots: list[str] = []
        self.redirecciona = False

    def handle_starttag(self, tag, attrs):
        datos = {str(k).lower(): (v or "") for k, v in attrs}
        if tag.lower() == "link" and "canonical" in datos.get("rel", "").lower().split():
            self.canonicals.append(datos.get("href", "").strip())
        elif tag.lower() == "meta":
            nombre = datos.get("name", "").lower()
            if nombre in {"robots", "googlebot"}:
                self.directivas_robots.extend(
                    token for token in re.split(r"[\s,]+", datos.get("content", "").lower()) if token
                )
            if datos.get("http-equiv", "").lower() == "refresh":
                self.redirecciona = True


def _metadatos(pagina: Path) -> Metadatos:
    lector = Metadatos()
    lector.feed(pagina.read_text(encoding="utf-8", errors="replace"))
    lector.close()
    return lector


def _es_indexable(pagina: Path, meta: Metadatos) -> bool:
    return (
        pagina.name.lower() != "404.html"
        and not meta.redirecciona
        and not ({"noindex", "none"} & set(meta.directivas_robots))
    )


def _url_de_archivo(pagina: Path, raiz: Path) -> str:
    relativo = pagina.relative_to(raiz).as_posix()
    if relativo == "index.html":
        ruta = "/"
    elif relativo.endswith("/index.html"):
        ruta = "/" + relativo[:-len("index.html")]
    else:
        ruta = "/" + relativo
    return ORIGEN + quote(ruta, safe="/:@!$&'()*+,;=-._~")


def _url_canonical(href: str, pagina: Path, raiz: Path) -> str | None:
    if not href:
        raise ValueError(f"Canonical vacío en {pagina.relative_to(raiz).as_posix()}.")
    absoluta = urljoin(_url_de_archivo(pagina, raiz), href)
    partes = urlsplit(absoluta)
    if (partes.hostname or "").lower() != HOST:
        return None
    try:
        puerto = partes.port
    except ValueError as exc:
        raise ValueError(f"Canonical con puerto inválido en {pagina.relative_to(raiz).as_posix()}.") from exc
    if partes.scheme.lower() != "https" or puerto not in (None, 443) or partes.username or partes.password:
        raise ValueError(f"Canonical del dominio con origen no HTTPS en {pagina.relative_to(raiz).as_posix()}: {href}")
    if partes.query or partes.fragment:
        raise ValueError(f"Canonical del dominio con query o fragmento en {pagina.relative_to(raiz).as_posix()}: {href}")
    ruta = quote(partes.path or "/", safe="/:@!$&'()*+,;=-._~%")
    return ORIGEN + ruta


def _resolver_canonical(url: str, raiz: Path) -> Path | None:
    ruta = unquote(urlsplit(url).path or "/")
    if not ruta.startswith("/"):
        return None
    base = raiz / ruta.lstrip("/")
    candidatos = [base]
    if ruta == "/":
        candidatos.append(raiz / "index.html")
    elif ruta.endswith("/"):
        candidatos.append(base / "index.html")
    else:
        if not base.suffix:
            candidatos.extend((base.with_suffix(".html"), base / "index.html"))
    raiz_resuelta = raiz.resolve()
    vistos = set()
    for candidato in candidatos:
        destino = candidato.resolve()
        if destino in vistos:
            continue
        vistos.add(destino)
        if not destino.is_relative_to(raiz_resuelta):
            continue
        if destino.is_file() and destino.suffix.lower() == ".html":
            return destino
    return None


def urls_publicadas(destino: str | Path) -> list[str]:
    """Devuelve URLs canónicas y accesibles de todo el HTML público e indexable."""
    raiz = Path(destino).resolve()
    if not raiz.is_dir():
        raise ValueError(f"No existe el directorio construido: {raiz}")
    cache: dict[Path, Metadatos] = {}

    def meta_de(pagina: Path) -> Metadatos:
        pagina = pagina.resolve()
        if pagina not in cache:
            cache[pagina] = _metadatos(pagina)
        return cache[pagina]

    def url_canonica(pagina: Path, visitadas: set[Path] | None = None) -> str | None:
        pagina = pagina.resolve()
        if not pagina.is_relative_to(raiz) or not pagina.is_file() or pagina.suffix.lower() != ".html":
            return None
        meta = meta_de(pagina)
        if not _es_indexable(pagina, meta):
            return None
        if len(meta.canonicals) > 1:
            raise ValueError(f"Más de un canonical en {pagina.relative_to(raiz).as_posix()}.")
        if not meta.canonicals:
            return _url_de_archivo(pagina, raiz)

        canonical = _url_canonical(meta.canonicals[0], pagina, raiz)
        if canonical is None:
            return None  # Canonical externo: esta página no es la preferida para indexar.
        destino_canonical = _resolver_canonical(canonical, raiz)
        if destino_canonical is None:
            raise ValueError(
                f"Canonical local sin destino HTML publicado en {pagina.relative_to(raiz).as_posix()}: {canonical}"
            )
        if not _es_indexable(destino_canonical, meta_de(destino_canonical)):
            raise ValueError(
                f"Canonical apunta a una página no indexable desde {pagina.relative_to(raiz).as_posix()}: {canonical}"
            )
        if destino_canonical == pagina:
            return canonical
        visitadas = set() if visitadas is None else visitadas
        if pagina in visitadas or destino_canonical in visitadas:
            raise ValueError(f"Ciclo de canonical que incluye {pagina.relative_to(raiz).as_posix()}.")
        visitadas.add(pagina)
        return url_canonica(destino_canonical, visitadas)

    urls = set()
    for pagina in sorted(raiz.rglob("*.html")):
        relativo = pagina.relative_to(raiz)
        if any(parte.startswith((".", "_")) for parte in relativo.parts[:-1]):
            continue  # Jekyll no publica directorios ocultos salvo include explícito.
        url = url_canonica(pagina)
        if url:
            urls.add(url)
    if len(urls) > 50_000:
        raise ValueError(f"El sitemap contiene {len(urls)} URLs; supera el máximo de 50 000 por archivo.")
    return sorted(urls)


def _lastmod_valido(valor: str) -> bool:
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", valor):
            date.fromisoformat(valor)
        else:
            datetime.fromisoformat(valor.replace("Z", "+00:00"))
        return True
    except (ValueError, TypeError):
        return False


def _lastmods_existentes(archivo: Path) -> dict[str, str]:
    if not archivo.is_file():
        return {}
    try:
        raiz = ET.parse(archivo).getroot()
    except ET.ParseError as exc:
        raise ValueError(f"El sitemap previo no es XML válido: {exc}") from exc
    resultado = {}
    for nodo in raiz.iter():
        if nodo.tag.rsplit("}", 1)[-1] != "url":
            continue
        loc = next((h.text or "" for h in nodo if h.tag.rsplit("}", 1)[-1] == "loc"), "")
        lastmod = next((h.text or "" for h in nodo if h.tag.rsplit("}", 1)[-1] == "lastmod"), "")
        if loc and _lastmod_valido(lastmod):
            resultado.setdefault(loc, lastmod)
    return resultado


def construir_sitemap(destino: str | Path) -> int:
    """Reescribe sitemap.xml desde el HTML final; retiene fechas conocidas, no inventa nuevas."""
    raiz = Path(destino).resolve()
    archivo = raiz / "sitemap.xml"
    lastmods = _lastmods_existentes(archivo)
    urls = urls_publicadas(raiz)
    urlset = ET.Element(f"{{{NS}}}urlset")
    for url in urls:
        elemento = ET.SubElement(urlset, f"{{{NS}}}url")
        ET.SubElement(elemento, f"{{{NS}}}loc").text = url
        if url in lastmods:
            ET.SubElement(elemento, f"{{{NS}}}lastmod").text = lastmods[url]
    ET.indent(urlset, space="  ")
    archivo.write_bytes(ET.tostring(urlset, encoding="utf-8", xml_declaration=True) + b"\n")
    return len(urls)


def validar_sitemap(destino: str | Path) -> list[str]:
    raiz = Path(destino).resolve()
    archivo = raiz / "sitemap.xml"
    if not archivo.is_file():
        return ["Falta el sitemap en el sitio construido."]
    try:
        xml = ET.parse(archivo).getroot()
    except ET.ParseError as exc:
        return [f"El sitemap construido no es XML válido: {exc}"]
    actuales = []
    errores = []
    for nodo in xml.iter():
        if nodo.tag.rsplit("}", 1)[-1] != "url":
            continue
        loc = next((h.text or "" for h in nodo if h.tag.rsplit("}", 1)[-1] == "loc"), "")
        lastmod = next((h.text or "" for h in nodo if h.tag.rsplit("}", 1)[-1] == "lastmod"), "")
        if not loc:
            errores.append("El sitemap contiene una entrada sin <loc>.")
            continue
        actuales.append(loc)
        if lastmod and not _lastmod_valido(lastmod):
            errores.append(f"lastmod no válido para {loc}: {lastmod}")
    if len(actuales) != len(set(actuales)):
        errores.append("El sitemap contiene URL duplicadas.")
    try:
        esperadas = set(urls_publicadas(raiz))
    except (OSError, ValueError) as exc:
        errores.append(f"No se pudieron enumerar las páginas indexables: {exc}")
        return errores
    conjunto_actual = set(actuales)
    faltan = sorted(esperadas - conjunto_actual)
    sobran = sorted(conjunto_actual - esperadas)
    if faltan:
        errores.append("Faltan páginas publicadas/indexables en sitemap.xml: " + ", ".join(faltan))
    if sobran:
        errores.append("Hay URLs en sitemap.xml sin página publicada/indexable: " + ", ".join(sobran))
    return errores


def main() -> int:
    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("_site")
    try:
        cantidad = construir_sitemap(destino)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Sitemap completo generado: {cantidad} URLs HTML publicadas e indexables.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
