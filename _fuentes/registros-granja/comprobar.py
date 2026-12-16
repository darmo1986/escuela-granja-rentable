"""Verifica los cuatro archivos, los ejemplos y sus enlaces después de generar el blog."""
import os
import re
import subprocess
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as XML
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "descargas"


class Descargas(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.downloads = Counter()
        self.links = Counter()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "a" and "href" in attrs:
            self.links[attrs["href"]] += 1
            if "download" in attrs:
                self.downloads[attrs["href"]] += 1


def pagina():
    html = Descargas()
    html.feed((DIR / "index.html").read_text(encoding="utf-8"))
    for name in ("control-pienso", "pedidos-huevos"):
        assert html.ids[name] == 1, name
        for ext in (".pdf", ".xlsx"):
            assert html.downloads[name + ext] == 1, name + ext
    for name in ("hoja-puesta-diaria", "finanzas-mensuales", "salud-vacunas",
                 "engorde-semanal", "incubacion"):
        path = name + ".pdf"
        assert html.downloads[path] == 1 and (DIR / path).is_file(), path
    for article in ("almacenar-pienso-gallinas", "pedidos-semanales-huevos-lista-espera"):
        path = "../blog/" + article + ".html"
        assert html.links[path] == 1 and (DIR / path).is_file(), path
    locs = [x.text for x in XML.parse(ROOT / "sitemap.xml").iterfind(".//{*}loc")]
    assert locs.count("https://granjarentable.com/descargas/") == 1


def pdf(name, pages):
    result = subprocess.check_output(["pdfinfo", str(DIR / (name + ".pdf"))],
                                     env=dict(os.environ, LC_ALL="C"), text=True)
    assert re.search(rf"^Pages:\s+{pages}$", result, re.M), name
    assert re.search(r"^Page size:\s+84[12][.\d]* x 595[.\d]* pts", result, re.M), name
    assert re.search(r"^JavaScript:\s+no$", result, re.M), name


def libro(name, sheets):
    cells = {}
    with ZipFile(DIR / (name + ".xlsx")) as z:
        assert z.testzip() is None
        assert not any("vbaProject" in p or "externalLinks/" in p for p in z.namelist())
        book = XML.fromstring(z.read("xl/workbook.xml"))
        assert [x.get("name") for x in book.findall(".//{*}sheet")] == sheets
        for i, sheet in enumerate(sheets, 1):
            xml = XML.fromstring(z.read(f"xl/worksheets/sheet{i}.xml"))
            cells[sheet] = {}
            for c in xml.iterfind(".//{*}c"):
                key = c.get("r")
                assert c.get("t") != "e", (name, sheet, key)
                f = c.findtext("{*}f", "")
                assert "#REF!" not in f, (name, sheet, key)
                cells[sheet][key] = (f, c.findtext("{*}v", ""))
    return cells


def filas(sheet, start, end, inputs, outputs):
    for row in range(start, end + 1):
        for col in inputs:
            key = col + str(row)
            assert sheet.get(key, ("", "")) == ("", ""), key
        for col in outputs:
            key = col + str(row)
            assert sheet[key][0] and not sheet[key][1], key


def ejemplo(sheet, expected):
    for key, value in expected.items():
        formula, result = sheet[key]
        assert formula and float(result) == value, (key, result, value)


def hojas():
    feed = libro("control-pienso", ["Inventario", "Ejemplo"])
    filas(feed["Inventario"], 10, 40, "BCEFGI", "DHJK")
    ejemplo(feed["Ejemplo"], {"H10": 130, "J10": -2, "D11": 128, "J11": 0})
    orders = libro("pedidos-huevos", ["Pedidos", "Cobros", "Ejemplo"])
    filas(orders["Pedidos"], 11, 40, "BCDEGH", "FIJKLM")
    filas(orders["Cobros"], 11, 70, "BCDEF", "GH")
    for row in range(11, 41):
        formula = orders["Pedidos"][f"I{row}"][0]
        assert "SUMIF(Cobros!$C$11:$C$70" in formula and "Cobros!$G$11:$G$70" in formula
    ejemplo(orders["Ejemplo"], {"F11": 114, "I11": 30, "J11": 46, "K11": 16,
                                "L11": 0, "G15": 20, "G16": 10})


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Ejecuta Python sin -O para habilitar las comprobaciones.")
    pagina()
    pdf("control-pienso", 1)
    pdf("pedidos-huevos", 2)
    hojas()
    print("Correctos los enlaces, el sitemap, los A4 y la estructura y ejemplos de los XLSX.")
