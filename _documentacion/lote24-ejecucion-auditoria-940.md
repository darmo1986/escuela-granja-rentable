# Ejecución escalonada de la auditoría #940 — lote 24

**Fecha:** 23 de diciembre de 2026

**Alcance:** una acción de enlazado interno justificada por el inventario de la auditoría #940.

## Acción aplicada

La fila 67 del inventario identifica `blog/cuantas-gallinas-necesito-vivir-huevos.html` como página huérfana de severidad media, con la acción recomendada «enlazar» y cero enlaces entrantes editoriales o de navegación. La página fue publicada en main mediante el PR #897. La guía `blog/cuantas-gallinas-para-30-huevos.html` es un origen contextual pertinente porque distingue el cálculo de una meta de puesta del cálculo de un objetivo económico.

El manuscrito `_articulos/2026-11-03-cuantas-gallinas-para-30-huevos.md` ya contenía esa referencia contextual, pero el HTML publicado no la reflejaba. Se añadió al HTML una sola mención editorial con enlace relativo a `cuantas-gallinas-necesito-vivir-huevos.html`, junto a la explicación inicial. No se modificaron título, metadatos, datos, imágenes ni el resto del contenido; tampoco se añadieron afirmaciones externas, promociones ni enlaces comerciales.

## Comprobaciones

- La ruta de destino existe en `origin/main` y corresponde al artículo publicado por el PR #897.
- Antes del cambio, el HTML del artículo de origen no contenía el enlace; el manuscrito ya tenía el texto equivalente.
- El enlace relativo desde `/blog/cuantas-gallinas-para-30-huevos.html` resuelve a `/blog/cuantas-gallinas-necesito-vivir-huevos.html`.
- El cambio queda limitado al párrafo enlazado y a este informe de ejecución.

## Pendientes y límites del lote

Este lote **no cierra** la ejecución de la auditoría #940: quedan filas aplicables que requieren priorización o comprobación de fuentes en tramos posteriores. No se alteraron páginas adicionales.

La posible fusión editorial entre `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue **diferida** para decisión del jefe maestro; no se fusionó ni reescribió ninguno de esos artículos.

No se consultó Search Console, no se inició sesión en Google y no se envió ninguna solicitud de AdSense.
