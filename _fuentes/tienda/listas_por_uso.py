"""Atajos editoriales de la tienda: los destinos siempre salen del catálogo activo."""
from html import escape


SUBIR_A_LISTAS = '<p><a href="#listas-por-uso">Ver tres listas por uso: primer gallinero, incubar en casa y codornices</a></p>'
LISTAS = (
    (
        "Primer gallinero",
        "Empieza por el agua, el comedero y el cierre del corral. Mide antes de comprar y aprovecha lo que ya funcione.",
        (
            ("B07BH3ZXBR", "Bebedero Double-Tuf con patas desmontables",
             "Si puedes colocarlo estable, lavar el canal y comprobar que todas las aves llegan al agua.",
             "Si solo cabe en un sitio donde vuelca o si algunas aves no alcanzan el canal."),
            ("B07BH3VFTK", "Comedero Double-Tuf con patas desmontables",
             "Si el lote tiene acceso al pienso sin amontonarse y puedes desmontarlo para limpiarlo.",
             "Si la capacidad te basta pero no hay suficiente espacio para comer: busca más puntos de acceso."),
            ("B0CP83KPD2", "Malla soldada Land Guard",
             "Para reforzar aberturas, si las medidas del rollo, el hueco y las fijaciones encajan con ese tramo.",
             "Si esperas que la malla sola resuelva huecos bajo el corral, uniones débiles o puertas sin cierre."),
        ),
    ),
    (
        "Incubar en casa",
        "Elige primero la incubadora para tu especie y tu tanda. Haz una prueba sin huevos según el manual antes de decidir qué accesorios te faltan.",
        (
            ("B0793HHZ1L", "Incubadora Harris Farms Nurture Right 360",
             "Si quieres volteo automático y has verificado capacidad útil, bandeja y voltaje para tu caso.",
             "Si la bandeja no admite los huevos que vas a incubar o el equipo no es compatible con tu instalación eléctrica."),
            ("B004XNMHW4", "Termohigrómetro IncuTherm Plus con sonda",
             "Si necesitas contrastar lecturas y puedes situar la sonda según las indicaciones de tu incubadora.",
             "Si buscas un controlador: este aparato mide, pero no regula la incubadora."),
            ("B01LPXGZMM", "Ovoscopio LED recargable Magicfly",
             "Si quieres observar el interior de los huevos y puedes comprobar que apoyan bien sobre la luz.",
             "Si tu incubadora ya trae un ovoscopio que te sirve o si el apoyo deja escapar demasiada luz."),
        ),
    ),
    (
        "Codornices",
        "Son accesorios para incubación y recogida de huevos, no un kit de cría. Resuelve primero alojamiento, agua y alimentación.",
        (
            ("B09XYZBPDK", "Bandeja de huevos de codorniz para Nurture Right 360",
             "Si ya tienes ese modelo y confirmas en la ficha la compatibilidad exacta con tu versión.",
             "Si tienes otra incubadora o necesitas una incubadora completa: es solo una bandeja."),
            ("B0787TKGL1", "Ovoscopio portátil Incu-Bright",
             "Si necesitas observar huevos pequeños y puedes comprobar que el apoyo cubre el foco.",
             "Si el huevo no se asienta sin forzarlo o ya tienes una luz que cumple esa función."),
            ("B0D9M1Q7YT", "Estuches de pulpa para huevos de codorniz",
             "Si quieres organizar huevos recogidos y el tamaño de los huecos se ajusta al tuyo.",
             "Si necesitas un formato reutilizable o un envase con requisitos específicos de venta sin confirmar."),
        ),
    ),
)


def bloque_listas_por_uso(productos, raiz):
    por_asin = {p["asin"]: p["slug"] for p in productos}
    tarjetas = []
    for nombre, intro, articulos in LISTAS:
        lineas = []
        for asin, enlace, elige, descarta in articulos:
            if asin not in por_asin:
                raise ValueError(f"Listas por uso: falta {asin} en el catálogo. Revisa la selección editorial.")
            ficha = escape(f"{raiz}tienda/p/{por_asin[asin]}/", quote=True)
            lineas.append(
                f'<li><a href="{ficha}">{escape(enlace)}</a>'
                f'<br><strong>Elige si:</strong> {escape(elige)}'
                f'<br><strong>Descarta si:</strong> {escape(descarta)}</li>'
            )
        lista = "\n".join(lineas)
        tarjetas.append(
            f'<article class="t-card">\n<h3>{escape(nombre)}</h3>\n'
            f'<p class="t-nota">{escape(intro)}</p>\n<ul>\n{lista}\n</ul>\n</article>'
        )
    bloques = "\n".join(tarjetas)
    return f'''<section class="t-seccion" id="listas-por-uso" aria-labelledby="listas-por-uso-titulo">
<h2 id="listas-por-uso-titulo">Tres listas cortas para elegir material</h2>
<p class="t-nota">No son paquetes. Abre solo la ficha de lo que te falta y revisa medidas y compatibilidad.</p>
<div class="t-grid">
{bloques}
</div>
<p>¿Ninguna opción encaja? <a href="{escape(raiz, quote=True)}tienda/#amazon">Explora el catálogo completo</a> o <a href="{escape(raiz, quote=True)}contacto.html">contacta con Granja Rentable</a>.</p>
</section>'''
