# Lote 17 — ejecución de la auditoría #940

**Fecha:** 23 de diciembre de 2026
**Rama:** `audit/lote17-muda-fuentes-20261223`
**Estado:** cambio acotado para revisión; la ejecución de #940 sigue abierta.

## Hallazgo atendido

Se atendió parcialmente el hallazgo de severidad baja de la fila 129 del inventario #940, sobre `blog/muda-gallinas-otono.html`: la duración de la muda y las recomendaciones aparecían respaldadas solo por una frase genérica, sin autor, publicación ni enlace.

La referencia del frontmatter de `_articulos/2026-10-31-muda-gallinas-otono.md` ahora identifica y enlaza Mississippi State University Extension, *Culling Hens*, apartados «Molt» y «Estimating Duration of Molt». Se sustituyó únicamente el bloque «Fuentes» de `blog/muda-gallinas-otono.html` por la salida de `html_fuentes()`.

## Alcance de la fuente y pendientes

La fuente universitaria describe que la mayoría de las gallinas dejan de producir huevos hasta completar la muda. Distingue mudas tempranas, que pueden durar cuatro a seis meses, y mudas tardías, que suelen completarse en dos a tres meses. También describe la secuencia de caída de plumas [1].

La misma fuente no respalda las recomendaciones del artículo sobre cambiar la proteína de la ración, reducir el estrés, intervenir ante el picaje o usar luz artificial durante la muda. Esas recomendaciones no se cambiaron ni se amplió su alcance; quedan pendientes de fuentes específicas verificables. Tampoco se editó el resto del cuerpo, los metadatos, imágenes, enlaces o material comercial preexistente.

## Comprobaciones

- `html_fuentes()` generó un único anchor HTTPS a la fuente primaria; el bloque ya no contiene una referencia genérica sin enlace.
- La comparación con `HEAD` confirma que `blog/muda-gallinas-otono.html` no cambió fuera del bloque «Fuentes» y conserva canonical y `robots`.
- El cambio Markdown se limita a la entrada de bibliografía en el frontmatter.
- `git diff --check` pasó. La compilación integral en una copia temporal terminó con código 0, pero regeneró diferencias de metadatos, recursos y contenido fuera del bloque de fuentes. No se aplicó esa salida; la página y su texto quedaron limitados al hallazgo del lote.
- No se añadió ni modificó material comercial. El contenido comercial preexistente quedó intacto.
- No se tocaron las PR abiertas #876 ni #992. Sus cambios de bibliografía en artículos de forraje y Moringa quedan fuera de este lote.
- El cambio no cierra #940. La fusión editorial de los artículos de ácaros sigue diferida y no se ejecutó.
- No se accedió a Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.

## References

[1]: https://extension.msstate.edu/agriculture/livestock/poultry/culling-hens "Mississippi State University Extension, Culling Hens"
