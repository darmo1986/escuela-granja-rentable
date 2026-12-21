"""Verifica los cuatro archivos, los ejemplos y sus enlaces después de generar el blog."""
import math
import os
import re
import subprocess
from collections import Counter
from datetime import date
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
    content = (DIR / "index.html").read_text(encoding="utf-8")
    html.feed(content)
    assert "Juan Pablo González García, creador educativo de avicultura" in content
    assert content.count("Ejemplo simulado.</strong>") == 2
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
    content = subprocess.check_output(["pdftotext", str(DIR / (name + ".pdf")), "-"], text=True)
    if name == "control-pienso":
        assert "Ejemplo simulado" in content
    else:
        assert all(code in content for code in ("H-001", "R-01", "R-02"))


def aviso(name, sheet, key):
    if name == "control-pienso":
        return key.startswith("K")
    if key == "C9" or key.startswith("M"):
        return True
    return ((sheet == "Cobros" and key.startswith("H")) or
            (sheet == "Ejemplo" and key in ("H15", "H16")))


def impresion(xml, book, i, sheet):
    setup = xml.find("{*}pageSetup")
    assert setup.get("paperSize") == "9" and setup.get("orientation") == "landscape", sheet
    assert setup.get("fitToWidth") == "1" and setup.get("fitToHeight") == "0", sheet
    assert xml.find("{*}sheetPr/{*}pageSetUpPr").get("fitToPage") == "1", sheet
    names = {x.get("name"): x.text for x in book.iterfind(".//{*}definedName")
             if x.get("localSheetId") == str(i - 1)}
    assert names["_xlnm.Print_Area"].startswith(f"'{sheet}'!$B$1:"), sheet
    if sheet != "Ejemplo":
        end = 9 if sheet == "Inventario" else 10
        assert names["_xlnm.Print_Titles"] == f"'{sheet}'!$1:${end}", sheet


def libro(name, sheets):
    cells = {}
    with ZipFile(DIR / (name + ".xlsx")) as z:
        assert z.testzip() is None
        assert not any("vba" in p.lower() or "externalLinks/" in p for p in z.namelist())
        assert b"macroEnabled" not in z.read("[Content_Types].xml")
        book = XML.fromstring(z.read("xl/workbook.xml"))
        assert [x.get("name") for x in book.findall(".//{*}sheet")] == sheets
        calc = book.find("{*}calcPr")
        assert calc.get("calcMode") != "manual" and calc.get("fullCalcOnLoad") == "1"
        sst = XML.fromstring(z.read("xl/sharedStrings.xml"))
        texts = ["".join(si.itertext()) for si in sst.findall("{*}si")]
        assert texts and int(sst.get("uniqueCount")) == len(set(texts)) == len(texts)
        used = []
        styles = XML.fromstring(z.read("xl/styles.xml"))
        xf = styles.find("{*}cellXfs")
        formats = {n.get("numFmtId"): n.get("formatCode") for n in styles.findall("{*}numFmts/{*}numFmt")}
        for i, sheet in enumerate(sheets, 1):
            xml = XML.fromstring(z.read(f"xl/worksheets/sheet{i}.xml"))
            impresion(xml, book, i, sheet)
            cells[sheet] = {}
            for c in xml.iterfind(".//{*}c"):
                key = c.get("r")
                kind = c.get("t", "n")
                where = (name, sheet, key)
                assert kind in ("n", "s", "str"), where
                f = c.findtext("{*}f", "")
                v = c.findtext("{*}v", "")
                style = xf[int(c.get("s", "0"))]
                if f:
                    assert "#REF!" not in f and c.find("{*}v") is not None, where
                    assert kind == ("str" if aviso(name, sheet, key) else "n"), where
                    assert v or '""' in f, where
                elif kind == "s":
                    idx = int(v)
                    assert 0 <= idx < len(texts), where
                    used.append(idx)
                    v = texts[idx]
                    if "\n" in v:
                        assert style.find("{*}alignment").get("wrapText") == "1", where
                        row = xml.find(f".//{{*}}row[@r='{key[1:]}']")
                        assert float(row.get("ht")) >= 30, where
                else:
                    assert kind == "n", where
                if kind == "n" and v:
                    assert math.isfinite(float(v)), where
                    if key.startswith("B"):
                        assert formats[style.get("numFmtId")] == "dd/mm/yyyy", where
                cells[sheet][key] = (f, v)
        assert len(used) == int(sst.get("count")) and len(set(used)) == len(texts), name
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
    assert feed["Ejemplo"]["I5"][1] == "P-01"
    assert feed["Ejemplo"]["K10"][1] == "Revisar diferencia"
    ejemplo(feed["Ejemplo"], {"H10": 130, "J10": -2, "D11": 128, "J11": 0})
    orders = libro("pedidos-huevos", ["Pedidos", "Cobros", "Ejemplo"])
    assert orders["Pedidos"]["C9"][1] == "Falta cabecera"
    assert orders["Cobros"]["C9"][1] == "Sin movimientos"
    assert [orders["Ejemplo"][key][1] for key in ("D15", "D16")] == ["R-01", "R-02"]
    for book, dates in [(feed, {"B10": 10, "B11": 11}), (orders, {"B11": 7, "B15": 7, "B16": 9})]:
        for key, day in dates.items():
            assert int(book["Ejemplo"][key][1]) == (date(2026, 12, day) - date(1899, 12, 30)).days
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
    print("Enlaces, entrada de Descargas, PDF, tipos de celda, ejemplos y ajustes A4 correctos.")
