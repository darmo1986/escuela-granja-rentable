"""Inspección local del HTML ya construido. No inicia sesiones ni hace peticiones."""
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit

ORIGEN = "https://granjarentable.com/"
SECCIONES = (
    "index.html", "guias.html", "blog/*.html", "enfermedades.html",
    "enfermedades/**/*.html", "normativa-avicola/*.html", "datos-del-lote/*.html",
    "zona-academica-avicola/*.html", "granja-avicola-escalas/*.html",
    "material-profesional/*.html",
)


class Pagina(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.destinos = []
        self.ids = Counter()
        self.nombres = set()
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if d.get("id"):
            self.ids[d["id"]] += 1
        if tag == "a" and d.get("name"):
            self.nombres.add(d["name"])
        if tag in {"a", "area"}:
            enlace = d.get("href")
        elif tag in {"script", "img", "source", "video", "audio"}:
            enlace = d.get("src")
        elif tag == "link" and {"stylesheet", "icon"} & set((d.get("rel") or "").lower().split()):
            enlace = d.get("href")
        else:
            return
        if enlace is not None:
            self.destinos.append(enlace.strip())


def comprobar(sitio):
    sitio = sitio.resolve(strict=True)
    documentos = {}
    errores = defaultdict(set)
    referencias = fragmentos = 0

    def leer(f):
        if f not in documentos:
            documentos[f] = Pagina(f)
        return documentos[f]

    paginas = sorted({p for patron in SECCIONES for p in sitio.glob(patron) if p.is_file()})
    if not paginas:
        raise ValueError("No hay páginas editoriales en la salida de Jekyll.")
    for p in paginas:
        origen = p.relative_to(sitio).as_posix()
        pagina = leer(p)
        for id_, veces in pagina.ids.items():
            if veces > 1:
                errores["ID duplicado #" + id_].add(origen)
        for destino in pagina.destinos:
            url = urlsplit(urljoin(ORIGEN + origen, destino))
            if url.scheme not in {"https", "http"} or url.hostname != "granjarentable.com":
                continue
            referencias += 1
            ruta = (sitio / unquote(url.path).lstrip("/")).resolve()
            if not ruta.is_relative_to(sitio):
                errores["Fuera del sitio " + destino].add(origen)
                continue
            if ruta.is_dir():
                ruta /= "index.html"
            if not ruta.is_file():
                errores["Sin archivo " + url.path].add(origen)
                continue
            ancla = unquote(url.fragment.split(":~:", 1)[0])
            if ancla and ruta.suffix.lower() == ".html":
                fragmentos += 1
                otra = leer(ruta)
                if ancla not in otra.ids and ancla not in otra.nombres and ancla.lower() != "top":
                    errores["Sin ancla " + url.path + "#" + ancla].add(origen)
    print("### Enlaces internos de las páginas editoriales")
    print(f"- {len(paginas)} páginas de origen, {referencias} referencias locales y {fragmentos} anclas HTML.")
    print(f"- {len(errores)} problemas distintos. No se consultan destinos externos.")
    for mensaje, fuentes in sorted(errores.items()):
        print(f"- {mensaje} en {len(fuentes)} página(s), por ejemplo {min(fuentes)}")
    return errores


if __name__ == "__main__":
    sys.exit(bool(comprobar(Path(sys.argv[1]))))
