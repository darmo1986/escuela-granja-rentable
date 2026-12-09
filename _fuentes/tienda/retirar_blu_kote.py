"""Conserva las URL de Blu-Kote como avisos, no como recomendaciones."""
import json
import re
from collections import Counter
from pathlib import Path

FICHAS = {
    "blu-kote-de-dr-naylor-pulverizador-de-4-oz": (
        "B000HHS6YS", "76f27e86-a8c6-decc-c987-a06b7462ad53"),
    "blu-kote-de-dr-naylor-en-aerosol-128-g": (
        "B078YGGTGJ", "0eac2ecf-e454-59fe-3bb1-a409a182f969"),
}

def actualizar_recuentos_portada(html):
    """Cuenta las tarjetas del catálogo, sin duplicar las destacadas."""
    por_categoria = Counter()
    por_seccion = Counter()
    for apertura in re.findall(r'<article\b[^>]*\sdata-t-card(?=\s|>)[^>]*>', html):
        atributos = dict(re.findall(r'\b(data-cat|data-sec)="([^"]+)"', apertura))
        if {"data-cat", "data-sec"} <= atributos.keys():
            por_categoria[atributos["data-cat"]] += 1
            por_seccion[atributos["data-sec"]] += 1
    if not por_categoria:
        return html

    def opciones(select):
        def opcion(m):
            clave = m[2]
            cantidad = por_seccion[clave.removeprefix("familia-")] if clave.startswith("familia-") else por_categoria[clave]
            return f"{m[1]}{cantidad}{m[3]}"
        return re.sub(r'(<option value="([^"]+)">[^<]*\()\d+(\)</option>)',
                      opcion, select[0])

    html = re.sub(r'<select id="t-categoria"[^>]*>.*?</select>', opciones, html, count=1, flags=re.S)
    return re.sub(r'(<a href="[^"]*tienda/#([^"]+)"><strong>[^<]+</strong><span>)\d+( referencias</span></a>)',
                  lambda m: f"{m[1]}{por_seccion[m[2]]}{m[3]}", html)


def retirar_blu_kote(raiz):
    def editar(ruta, fn):
        original = ruta.read_text(encoding="utf-8")
        nuevo = fn(original)
        if nuevo != original:
            ruta.write_text(nuevo, encoding="utf-8")

    catalogo = raiz / "tienda/catalogo.json"
    datos = json.loads(catalogo.read_text(encoding="utf-8"))
    asins = {asin for asin, _ in FICHAS.values()}
    activos = [p for p in datos if p["asin"] not in asins]
    if len(activos) != len(datos):
        catalogo.write_text(json.dumps(activos, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for archivo, categoria in [("tienda/index.html", None),
                               ("tienda/c/salud-y-botiquin/index.html", "salud-y-botiquin")]:
        def quitar_tarjetas(html):
            def lista(m):
                try:
                    d = json.loads(m[1])
                except ValueError:
                    return m[0]
                if not isinstance(d, dict) or d.get("@type") != "ItemList":
                    return m[0]
                items = d["itemListElement"]
                nuevos = [i for i in items if not any(s in str(i) for s in FICHAS)]
                if len(nuevos) == len(items):
                    return m[0]
                for n, item in enumerate(nuevos, 1):
                    item["position"] = n
                d.update(itemListElement=nuevos, numberOfItems=len(nuevos))
                return '<script type="application/ld+json">' + json.dumps(
                    d, ensure_ascii=False, separators=(",", ":")) + "</script>"
            html = re.sub(r'<article class="t-card"[^>]*>.*?</article>\n?', lambda m:
                          "" if any(s in m[0] for s in FICHAS) else m[0], html, flags=re.S)
            html = re.sub(r'<script type="application/ld\+json">(.*?)</script>', lista, html, flags=re.S)
            if categoria:
                n = sum(p["categoria_slug"] == categoria for p in activos)
                html = re.sub(r'\b\d+ productos(?= de avicultura|\. El precio|</p>)', f"{n} productos", html)
            else:
                html = re.sub(r'\b\d+(?= referencias con ficha| productos</p>)', str(len(activos)), html)
                html = re.sub(r'(?<=Buscar entre )\d+(?= productos)', str(len(activos)), html)
                html = actualizar_recuentos_portada(html)
            return html
        editar(raiz / archivo, quitar_tarjetas)

    for slug, (_, label_id) in FICHAS.items():
        def ficha(html):
            aviso = (
                '<section class="t-bloque" data-aviso-blu-kote>'
                '<h2>No recomendado para ponedoras ni aves de carne</h2>'
                '<p>La etiqueta estadounidense de esta presentación indica uso en caballos y perros; '
                'no incluye aves de corral. Granja Rentable no lo recomienda para gallinas ponedoras '
                'ni para aves destinadas a carne. Si un ave tiene una herida, consulta con un veterinario.</p>'
                f'<p><a href="https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid={label_id}">'
                'Consultar la etiqueta de esta presentación (DailyMed)</a> · '
                '<a href="https://ask.extension.org/kb/faq.php?id=755976">Orientación específica para aves</a></p>'
                '</section>\n'
            )
            if "data-aviso-blu-kote" in html:
                return html
            html = re.sub(r'<section class="t-bloque" data-recomendacion>.*?</section>\s*', "", html, flags=re.S)
            html = re.sub(r'<section class="t-larga" data-descripcion-larga>.*?</section>\s*', "", html, flags=re.S)
            html = re.sub(r'<section class="t-compra">.*?</section>\s*', "", html, flags=re.S)
            html = re.sub(r'(<h1>.*?</h1>\n)', lambda m: m[1]+aviso, html, count=1)
            html = re.sub(r'<p class="t-vet">.*?</p>\s*', "", html)
            texto = "Ficha de referencia: Blu-Kote no se recomienda para ponedoras ni aves de carne. Consulta la etiqueta de esta presentación."
            html = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*', lambda m:m[1]+texto, html)
            return html
        editar(raiz / "tienda/p" / slug / "index.html", ficha)

    for p in (raiz / "tienda/p").glob("*/index.html"):
        editar(p, lambda html: re.sub(r'<li><a href="[^"]*/tienda/p/(?:' +
               "|".join(map(re.escape, FICHAS)) + r')/">[^<]*</a></li>\n?', "", html))

if __name__ == "__main__":
    retirar_blu_kote(Path(__file__).resolve().parents[2])
