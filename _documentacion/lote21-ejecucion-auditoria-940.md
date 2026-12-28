# Auditoría #940 — lote 21: pautas de crianza de pollitos con fuentes

**Fecha:** 23 de diciembre de 2026 · **Rama:** `audit/lote21-pollitos-al-nacer-20261223` · **PR:** nueva, sin fusionar.

## Hallazgo y selección

Se atiende la fila 81 del inventario de la auditoría #940: `blog/errores-pollitos-al-nacer.html`, clasificada como contenido pobre de severidad media porque presentaba pautas cuantitativas de agua, cama, temperatura y alimentación sin fuentes zootécnicas visibles. La ficha del inventario indica la acción «mejorar».

La página no figura entre los archivos tocados por los lotes 1–20 consultados al seleccionar este tramo, ni se repite el trabajo de las PR #941, #943, #947, #948, #951, #953, #962, #964, #965, #982, #984, #985, #987, #990, #991, #994, #995, #998, #1000 y #1003. La PR #1003 queda intacta y abierta. El presente cambio se limita al hallazgo identificado; no modifica otros artículos.

## Cambios aplicados

Se revisó el manuscrito `_articulos/2026-10-21-errores-pollitos-al-nacer.md` y se sincronizó solo su salida `blog/errores-pollitos-al-nacer.html`:

- Se enlazaron tres guías universitarias para sustentar la preparación de la zona, calor, agua, alimento, cama, espacio, ventilación y consulta veterinaria.
- Se retiraron indicaciones anteriores no respaldadas por fuentes visibles o presentadas como universales: temperatura fija del agua, agua con azúcar como rutina, densidad única, porcentajes/edades de alimento aplicables a todo lote e instrucción de que no habría bajas.
- Las cifras que permanecen se atribuyen a la guía y al contexto concretos. Se explicita que las recomendaciones de Minnesota y Mississippi difieren y no constituyen un protocolo universal; se remite a la guía de la línea y a orientación profesional local.
- Se conservó la fotografía editorial existente y su atribución CC BY-SA 4.0; no se añadieron ni reemplazaron imágenes.
- Se configuraron tres tarjetas relacionadas editoriales explícitas para impedir que el generador complete automáticamente la selección con una reseña de equipo Brinsea. La página resultante no enlaza a tienda, afiliados ni productos.
- Se actualizó `actualizado` a `2026-12-23`; el HTML refleja la fecha en `dateModified` y en la nota de revisión.

No se modificaron `blog/generar.py`, componentes globales, sitemap, navegación ni otros artículos.

## Fuentes contrastadas y uso

1. [University of Minnesota Extension — Raising layer chicks and pullets](https://extension.umn.edu/agriculture/animals-and-livestock/poultry/raising-layer-chicks-and-pullets). Guía para pequeños lotes de pollitas: describe ½ ft² (aprox. 0,046 m²) por pollito entre 1 día y 6 semanas, 90–95 °F medidos a 2 pulgadas del suelo bajo el borde del área calefaccionada, reducción gradual de temperatura, cama, alimento iniciador, agua limpia, ventilación y orientación de un veterinario o educador de extensión. El texto identifica esas cifras como una referencia de ese sistema, no una norma general.
2. [University of Minnesota Extension — Raising chickens for meat](https://extension.umn.edu/small-scale-poultry/raising-chickens-meat). Guía de pollos para carne a pequeña escala; respalda preparar un espacio limpio, calor, cama, acceso a agua/alimento y aire fresco, además de observar las aves y mantener seca la cama.
3. [Mississippi State University Extension — Grow Healthy Chicks](https://extension.msstate.edu/4-h/4-h-livestock-program/youth-poultry/grow-healthy-chicks). Material educativo 4-H: presenta 90 °F al inicio, descenso semanal de 5–7 °F, cama de 4–6 pulgadas y alimento iniciador completo hasta seis semanas en el contexto descrito. Se cita para mostrar que sus parámetros varían respecto a la guía de Minnesota, no para combinarlos en una receta única.

No se añadieron normas, precios, tratamientos, dosis ni protocolos clínicos. Las fuentes citadas son guías educativas estadounidenses y no se presentan como regulación aplicable a otros países.

## Render y verificaciones

- Se planificó el blog con `blog.generar.planificar` y se sustituyó temporalmente `cargar_noticias` por una función vacía solo en memoria, debido a fallos de imágenes de noticias ajenos a esta página. Se persistió exclusivamente `blog/errores-pollitos-al-nacer.html`; las otras 539 salidas planificadas no se escribieron y tampoco se procesaron salidas de borrado.
- La salida contiene exactamente las tres tarjetas seleccionadas (pollitos de 30 días, codornices en la primera semana y manejo del agua en pollos de engorde); no contiene la tarjeta Brinsea, enlaces `Amazon`, `sponsored` ni promoción de productos.
- Se comprobó `dateModified: 2026-12-23`, el bloque Fuentes y la atribución de la imagen. Se buscaron las afirmaciones anteriores sobre agua a 30 °C, azúcar, 50 aves/m², proteína universal de 20–22 % y promesa de cero bajas; no están en el HTML actualizado.
- `git diff --check` pasa. El cambio final de contenido comprende únicamente el manuscrito, su HTML y este informe. Se eliminó la caché local `blog/__pycache__/` antes de preparar el commit.
- No se consultó Search Console, no se inició sesión en Google y no se envió una solicitud de AdSense.

## Pendientes y estado de #940

Este lote **no cierra** la auditoría #940. Quedan otros hallazgos del inventario por priorizar y verificar, además de los que requieren nuevas fuentes específicas. La posible fusión editorial entre `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida; no se ejecutó ni se modificó ninguna de esas páginas. La revisión y fusión de esta PR corresponden a jefe maestro.
