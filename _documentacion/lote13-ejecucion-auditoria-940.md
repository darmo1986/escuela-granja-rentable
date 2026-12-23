# Lote 13 de la auditoría #940: calor y amoníaco en el gallinero

**Estado:** preparado para revisión de jefe maestro; no fusionado.
**Base:** `origin/main` en `f058f4e6f8da61b75f46e1c6ed54ba705c024eef`.
**Rama:** `audit/lote13-calor-amoniaco-20261223`.

## Hallazgo atendido

La fila de [la auditoría #940](auditoria-contenido-pobre-huerfanas-pre-adsense-2026-12-22.md) clasifica `blog/calor-tropical-amoniaco-gallinero.html` como contenido pobre, severidad media, acción «mejorar». Señala afirmaciones de salud y umbrales de actuación sin citas visibles.

La ruta y su fuente `_articulos/2026-11-08-calor-tropical-amoniaco-gallinero.md` no figuran entre los cambios de los lotes 1–12: PR #941, #943, #947, #948, #951, #953, #962, #964, #965, #982, #984 y #985. La revisión de las PR abiertas #983, #986, #981, #980, #977, #975, #973 y #966 tampoco encontró cambios en esos dos archivos. No se modificó ninguna de esas PR.

## Cambios de este lote

Se conservó el contenido editorial ya revisado en la fuente. Solo se actualizó `actualizado` a `2026-12-23` y se añadió `sin_promociones: true` al frontmatter. Se regeneró `blog/calor-tropical-amoniaco-gallinero.html` desde esa fuente. La salida ya presenta sus citas, corrige el contenido antiguo sin respaldo que estaba publicado y omite los módulos de productos, tienda y afiliados. No se alteraron otros artículos, navegación global, sitemap ni imágenes.

La fotografía editorial existente se conserva con su crédito a Geoffrey McKim y licencia CC BY-SA 2.0. La ficha de Wikimedia Commons confirma autoría y licencia [9]. Los dos archivos locales se verificaron como WebP válidos: imagen principal de 1200 × 675 y OG de 1200 × 630.

## Fuentes y límites de las afirmaciones

El artículo describe el jadeo y las alas separadas como señales compatibles con estrés térmico y recomienda atender el acceso a sombra y agua [1]. La extensión de Minnesota explica que humedad y temperatura interactúan y que importa el movimiento de aire a la altura de las aves [2].

El ejemplo de ventilación se mantiene como lectura de una tabla de Hy-Line: para 1.000 ponedoras Hy-Line Brown de 19 semanas o más, la figura 6 indica 9.340–12.000 m³/h a 32 °C. El texto aclara que esa fila no fija un umbral universal de actuación ni garantiza protección [3].

La Universidad de Georgia relaciona la humedad y temperatura de la cama con la liberación de amoníaco y su efecto irritante en ojos y vías respiratorias [4]. Su boletín técnico recomienda revisar fugas y comprobar el aire con un medidor adecuado; también advierte que el olfato pierde sensibilidad tras exposición repetida [5]. La hoja de auditoría de American Humane registra el máximo y el promedio de amoníaco medidos a la altura de las gallinas en varios puntos. Se cita como ejemplo de registro de una auditoría, no como norma universal [8].

La indicación de alejarse y respirar aire fresco ante una exposición a amoníaco corresponde a seguridad de personas, según CDC [6]. La recomendación de atención veterinaria inmediata ante debilidad o dificultad respiratoria marcada se sustenta en el Manual Veterinario MSD [7].

## Comprobaciones

- La página conserva su canonical, título, metadatos y marcado JSON-LD; `dateModified` queda en `2026-12-23`.
- Los enlaces a Arizona, Minnesota, Hy-Line, Georgia, CDC, MSD y American Humane están visibles en el HTML generado.
- Se comprobó que el enlace complementario a ventilación y amoníaco carga públicamente, y que las rutas de calculadora, curso y artículos relacionados existen en el repositorio.
- La búsqueda de módulos comerciales en la página generada no encontró enlaces a tienda, afiliados, Amazon, productos, ebooks ni merchandising.
- `git diff --check` pasó. Los placeholders WebP temporales usados para planificar la generación se retiraron; no forman parte del diff.
- La planificación integral sin esos temporales sigue detenida por cuatro imágenes ausentes de noticias ajenas al lote: `img/blog/noticia-ayudas-salmonela-andalucia.webp`, `img/blog/noticia-huevo-mexico-navidad.webp`, `img/blog/noticia-gripe-aviar-zonas-riesgo.webp` e `img/blog/noticia-huevo-colombia-carton.webp`. No se reemplazaron esas imágenes ni se declaró que la compilación completa pase.

## Auditoría pendiente

Este lote no agota los hallazgos aplicables de #940 y no declara cerrada la auditoría. La posible fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida y documentada; no se ejecutó.

No se consultó Search Console, no se inició sesión en Google y no se envió ninguna solicitud de AdSense.

## Referencias

[1]: https://extension.arizona.edu/news/managing-chickens-extreme-heat "Managing Chickens During Extreme Heat, University of Arizona Extension"
[2]: https://es.extension.umn.edu/agricultura/animales-y-ganado/las-aves-de-corral/Prevenci%C3%B3n-del-estr%C3%A9s-por-calor-en-aves-de-corral "Prevención del estrés por calor en aves de corral, University of Minnesota Extension"
[3]: https://www.hyline.com/Upload/Resources/TU%20HEAT%20SPN.pdf "Manejo de ponedoras durante el clima cálido, Hy-Line"
[4]: https://peqh.uga.edu/2023/05/air-quality-and-its-management/ "Air Quality and Its Management, University of Georgia"
[5]: https://poultry.caes.uga.edu/content/dam/caes-subsite/poultry/documents/archived-poultry-tips/TIS-THE-SEASON-FOR-AMMONIA-IN-HIGH-RISE-LAYER-HOUSES-JAN-05.pdf "Tis the Season for Ammonia in High-Rise Layer Houses, University of Georgia Cooperative Extension"
[6]: https://www.cdc.gov/chemical-emergencies/chemical-fact-sheets/ammonia.html "Ammonia Chemical Fact Sheet, CDC"
[7]: https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/exploraci%C3%B3n-f%C3%ADsica-de-las-aves-de-traspatio "Exploración física de las aves de traspatio, Manual Veterinario MSD"
[8]: https://www.americanhumane.org/wp-content/uploads/2025/02/AHS-Layers-Cage-Free-Audit-Tool-2025.pdf "Animal Welfare Standards Audit Tool: Laying Hens, American Humane"
[9]: https://commons.wikimedia.org/wiki/File:Chickens_seeking_shade.jpg "Chickens seeking shade, Geoffrey McKim, Wikimedia Commons"
