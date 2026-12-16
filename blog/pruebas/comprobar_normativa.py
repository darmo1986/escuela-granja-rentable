"""Prueba aislada del sitemap de la guía estática, sin escribir en el sitio."""
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "blog"))
from generar import SITIO, actualizar_sitemap, entradas_guias_html

RUTA = "normativa-avicola/index.html"
URL = SITIO + "/" + RUTA


def locs(xml):
    return [n.text for n in ET.fromstring(xml).findall(".//{*}loc")]


def comprobar():
    sitemap = (RAIZ / "sitemap.xml").read_text(encoding="utf-8")
    assert locs(sitemap).count(URL) == 1
    html = (RAIZ / RUTA).read_text(encoding="utf-8")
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
    print("Normativa: canonical, doble generación, URL vecina, noindex y baja correctos.")


if __name__ == "__main__":
    comprobar()
