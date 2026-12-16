"""Pruebas de alcance por especie, capacidad y sitemap de la guía estática, sin escribir en el sitio."""
import re
import sys
import tempfile
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "blog"))
from generar import SITIO, actualizar_sitemap, entradas_guias_html

RUTA = "normativa-avicola/index.html"
URL = SITIO + "/" + RUTA


def locs(xml):
    return [n.text for n in ET.fromstring(xml).findall(".//{*}loc")]


def comprobar_ambitos(html):
    ids = re.findall(r' id="([^"]+)"', html)
    assert len(set(ids)) == len(ids)
    assert set(re.findall(r'href="#([^"]+)"', html)) <= set(ids)
    for destino in ("carne", "mesa", "incubacion", "vivas", "capacidad"):
        assert f'href="#{destino}"' in html
    fichas = re.findall(r'<article .*?</article>', html, re.S)
    assert len(fichas) >= 22
    for ficha in fichas:
        assert '<p class="alcance">' in ficha and 'href="https://' in ficha
        assert '<time datetime="' in ficha or 'Revisión:</strong>' in ficha

    # Anexo I del RD 637/2021. Revisar también los factores al cambiar la norma.
    factores = {
        "Pollo de engorde": "0.003", "Gallina ponedora": "0.005",
        "Gallina reproductora pesada": "0.005", "Gallina reproductora ligera": "0.004",
        "Codorniz reproductora o ponedora": "0.0009", "Codorniz de engorde": "0.0004",
        "Pato reproductor": "0.006", "Pato de engorde": "0.003",
        "Pavo reproductor": "0.01", "Pavo de engorde": "0.005",
    }
    filas = re.findall(r'<tr>(<td data-campo="Ave y actividad">.*?)</tr>', html, re.S)
    for fila in filas:
        ave, factor, autoconsumo, reducida = re.findall(r'<td [^>]+>([^<]+)</td>', fila)
        ugm = Decimal(factor.replace(",", "."))
        assert ugm == Decimal(factores.pop(ave)), ave
        for plazas, limite in ((autoconsumo, "0.15"), (reducida, "0.75")):
            n = int(plazas.replace(".", ""))
            assert ugm * n <= Decimal(limite) < ugm * (n + 1), ave
    assert not factores, factores


def comprobar():
    sitemap = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
    assert locs(sitemap).count(URL) == 1
    html = (RAIZ / RUTA).read_text(encoding="utf-8")
    comprobar_ambitos(html)
    with tempfile.TemporaryDirectory() as carpeta:
        raiz = Path(carpeta)
        archivo = raiz / RUTA
        archivo.parent.mkdir()
        archivo.write_text(html, encoding="utf-8")
        ajena = SITIO + "/normativa-avicola/index.html-otra"
        xml = f"<urlset><url><loc>{ajena}</loc></url></urlset>"
        for _ in range(2):
            xml = actualizar_sitemap(xml, entradas_guias_html(raiz, set()))
            assert locs(xml) == [ajena, URL]
        for variante in (html.replace("index,follow", "noindex,follow"),
                         html.replace(URL, URL + "-otra"), None):
            if variante is None:
                archivo.unlink()
            else:
                archivo.write_text(variante, encoding="utf-8")
            assert locs(actualizar_sitemap(xml, entradas_guias_html(raiz, set()))) == [ajena]
    print("Normativa: ámbitos, capacidades, canonical, doble generación, URL vecina, noindex y baja correctos.")


if __name__ == "__main__":
    comprobar()
