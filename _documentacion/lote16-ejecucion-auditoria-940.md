# Lote 16 — ejecución de la auditoría #940

**Fecha:** 23 de diciembre de 2026
**Rama:** `audit/lote16-azolla-fuentes-20261223`
**Estado:** cambio acotado para revisión; no se declara cierre de #940.

## Hallazgo atendido

Se atendió el hallazgo de severidad baja de la fila 45 del [inventario de la auditoría #940](auditoria-contenido-pobre-huerfanas-pre-adsense-2026-12-22.md#L45), sobre `blog/azolla-aves.html`: las referencias de «Fuentes» estaban escritas con sintaxis Markdown literal y no aparecían como enlaces HTML.

En `_articulos/2026-12-06-azolla-aves.md`, las tres referencias técnicas del frontmatter ahora usan enlaces Markdown a FAO, Indian Journal of Poultry Science y MITECO. La función `html_fuentes()` de `blog/generar.py` convirtió esas referencias en tres anchors HTML. Se reemplazó únicamente el bloque «Fuentes» de `blog/azolla-aves.html`.

El bloque anterior mezclaba enlaces Markdown no renderizados con resúmenes de cifras. No se trasladaron esos resúmenes al frontmatter. Las cifras sobre crecimiento y materia seca que corresponden al contenido siguen citadas junto a sus afirmaciones en el cuerpo del artículo. Los enlaces legales al Real Decreto 630/2013 y a la Ley 42/2007 permanecen en el cuerpo, sin cambios.

## Fuentes verificadas

- La revisión técnica de FAO identifica el rango de proteína bruta de Azolla en materia seca y la duplicación de biomasa en 3–10 días, según las condiciones [1].
- El ensayo de Balaji y colaboradores en pollos de engorde estudia *Azolla pinnata* seca y molida [2].
- La memoria técnica de MITECO describe la inclusión de *Azolla spp.* en el catálogo español, su propagación y condiciones de crecimiento [3].

Estas referencias respaldan las citas que ya aparecen en el artículo; no se añadieron afirmaciones al cuerpo.

## Comprobaciones

- `html_fuentes()` produjo tres anchors HTTPS; la sección final no contiene sintaxis Markdown literal.
- Una comparación con `HEAD` confirma que el resto de `blog/azolla-aves.html` permanece idéntico. Canonical y `robots` no cambiaron.
- `git diff --check` pasó.
- `python3 blog/generar.py` terminó con código 0 en una copia temporal limpia. No se aplicó la salida integral: el HTML regenerado de Azolla difería del archivo versionado fuera del bloque de fuentes e incluía cambios globales ajenos al lote, entre ellos navegación comercial. Se conservó el alcance solicitado y solo se usó la salida aislada de `html_fuentes()`.
- No se modificaron generador, metadatos, contenido del cuerpo, imágenes, enlaces internos ni otras páginas.

## Pendientes y alcance

Este lote atiende un solo hallazgo y no agota los pendientes de #940. La ejecución permanece abierta. La posible fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida; no se ejecutó. Los demás hallazgos no se reabrieron ni duplicaron en este lote y quedan para los siguientes tramos de jefe maestro.

No se accedió a Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.

## References

[1]: https://www.fao.org/4/i1141e/i1141e.pdf "Hasan y Chakrabarti, FAO Technical Paper 531, 2009"
[2]: https://indianjournals.com/article/ijps-44-2-010 "Balaji et al., Effect of dietary inclusion of Azolla on broiler chicken, 2009"
[3]: https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/conservacion-de-especies/mtjazollasppactualizada_tcm30-69812.pdf "MITECO, memoria técnica de Azolla spp."
