# Ejecución de la auditoría #940 — Lote 12

**Base:** `origin/main` en `f058f4e6`
**Rama:** `audit/lote12-picaje-ponedoras-20261223`
**Alcance:** una página elegible de gallinas ponedoras, seleccionada después de excluir cambios ya cubiertos en los lotes 1–11. No se modifica ningún PR abierto ni se declara cerrada la auditoría #940.

## Hallazgo aplicado

**Inventario #940, fila de `https://granjarentable.com/blog/picaje-ponedoras.html` (severidad media; mejorar).** El archivo Markdown actual (`_articulos/2026-11-14-picaje-ponedoras.md`) ya contenía una versión revisada con fuentes enlazadas y orientación general. En cambio, el HTML de `main` seguía mostrando una versión anterior: porcentajes de proteína, un plan diario fijo, afirmaciones causales categóricas y recomendaciones de separación/reincorporación como protocolo. El HTML también incluía módulos de ebooks y productos de tienda que no estaban en la fuente vigente.

Se sincronizó únicamente el HTML con su fuente actual. Se actualizó el `dateModified` a 2026-12-23 y se añadió `sin_promociones: true` a la fuente para excluir los módulos promocionales propios del artículo. No se reescribió la guía con nueva pauta clínica ni se añadieron porcentajes, fechas o dosis. La versión sincronizada diferencia observaciones conductuales, propone registrar qué ocurre y remite decisiones sanitarias al veterinario.

## Fuentes ya citadas en la versión sincronizada y verificadas

- **Hy-Line, guía de manejo de ponedoras en español:** su apartado “Picoteo de las plumas” enumera factores dietarios y ambientales, entre ellos cambios de alimento, iluminación, calor, cama, densidad y ectoparásitos. El apartado de alimentación de postura trata consumo y composición dietaria. La guía no respalda una única causa aplicable a todos los lotes. [1]
- **Gobierno del Reino Unido, recomendaciones de bienestar avícola:** los apartados 54–55 distinguen picoteo de plumas, picoteo lesivo y agresión dirigida a cabeza/cuello. El 46 indica, en el marco británico, atención sin demora a las aves heridas y separación en alojamiento adecuado cuando sea necesaria; el artículo identifica expresamente esto como referencia del Reino Unido, no como norma universal. El 57 recomienda registrar el plumaje y los episodios y acordar planes con un veterinario; el 58 enumera medidas de manejo y observación. [2]
- **NC State Cooperative Extension:** indica que la pérdida de plumas también puede deberse a muda, apareamiento, parásitos u otros factores; la zona por sí sola no identifica la causa. [3]
- **MSD Veterinary Manual:** incluye la hemorragia aguda y la debilidad entre las situaciones que requieren atención veterinaria de emergencia. [4]

No se incorporó como prescripción ninguna recomendación de tratamiento de esas fuentes. Juan se presenta como creador de contenido educativo, no como veterinario ni avicultor.

## Validaciones y límites

- Fuente cargada por el generador y HTML de destino regenerado de forma aislada.
- Se comprobó un H1, canonical propio, `og:image`, fecha modificada, imagen local con alt y fuentes externas enlazadas en el contenido.
- Se comprobó que el cuerpo del artículo ya no contiene el módulo de ebook, precio ni enlaces a productos de tienda que aparecían en el HTML antiguo.
- Los ocho archivos auxiliares temporales para planificar no se conservaron en el worktree ni en el diff.
- `git diff --check` pasa.
- La compilación integral sigue sin poder planificarse mientras `main` carezca de imágenes de cuatro noticias y variantes OG. Los errores del planificador enumeran los cuatro archivos principales: `img/blog/noticia-ayudas-salmonela-andalucia.webp`, `img/blog/noticia-huevo-mexico-navidad.webp`, `img/blog/noticia-gripe-aviar-zonas-riesgo.webp` e `img/blog/noticia-huevo-colombia-carton.webp`. No se incorporaron imágenes ajenas al lote.
- La ejecución de #940 **no está agotada**. Permanecen otros hallazgos por revisar; esta PR no es un documento de cierre.
- La posible fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue **DIFERIDA** y no se ejecutó.
- No se consultó Search Console, no se inició sesión en Google ni se envió una solicitud de AdSense.

## Referencias

[1]: https://www.hyline.com/filesimages/Hy-Line-Products/Hy-Line-Product-PDFs/NA/Leghorn%20Guide%20Spanish.pdf "Hy-Line, guía de manejo de ponedoras"
[2]: https://www.gov.uk/government/publications/poultry-on-farm-welfare/poultry-welfare-recommendations "GOV.UK, Poultry welfare recommendations"
[3]: https://richmond.ces.ncsu.edu/news/backyard-chicken-feather-loss/ "NC State Cooperative Extension, Backyard Chicken Feather Loss"
[4]: https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/exploraci%C3%B3n-f%C3%ADsica-de-las-aves-de-traspatio "MSD Veterinary Manual, exploración física de aves de traspatio"
