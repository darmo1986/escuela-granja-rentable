# Lote 18 — ejecución de la auditoría #940

**Fecha:** 23 de diciembre de 2026  
**Rama:** `audit/lote18-calcio-grit-20261223`  
**Base:** `origin/main` en `88690890f33750169e02449d7a4f07fd9a892305`  
**Estado:** cambio acotado, abierto para revisión; no fusionado.

## Hallazgo atendido

Se atendió el hallazgo de severidad media de la fila 50 del inventario #940, sobre `blog/calcio-grit-gallinas-diferencias.html`: la orientación sobre cuándo ofrecer grit era genérica y no identificaba un respaldo específico.

En el HTML, el párrafo genérico se reemplazó por una descripción ceñida a la guía PNW-477 de Oregon State University Extension: recomienda grit insoluble cuando se ofrecen granos tipo *scratch*; señala que las aves con acceso al suelo suelen encontrar pequeñas piedras o guijarros; y explica que la conchilla de ostra no sustituye al grit porque es demasiado blanda para ayudar a triturar. Se enlazó la fuente directamente en el párrafo. En `_articulos/2026-11-07-calcio-grit-gallinas-diferencias.md` se actualizó el destino de ese enlace para que use la misma URL verificada.

## Fuente y límites

La página fuente de Oregon State Extension fue consultada directamente. El texto nuevo se limita a las afirmaciones que la guía hace sobre los granos tipo *scratch*, el acceso al suelo y la diferencia funcional de la conchilla. No se añadieron recomendaciones de dosis, tamaño de grit ni protocolos.

## Comprobaciones

- `git diff --check` pasó.
- Un validador específico confirmó que el enlace externo figura una vez como `href` en el HTML y también en el manuscrito.
- Comparada con `origin/main`, la página HTML difiere únicamente en el párrafo del apartado «Cuándo preguntar por grit insoluble»; canonical, metadatos, imágenes y demás texto permanecen iguales.
- No se tocaron otros artículos ni PR abiertas; no se añadió material comercial.
- No se cierra #940: quedan hallazgos del inventario para evaluar en lotes posteriores. La fusión editorial entre los dos artículos de ácaros continúa diferida y no se ejecutó.
- No se consultó Search Console, no se inició sesión en Google ni se envió solicitud de AdSense.

## Fuente

- Oregon State University Extension, *How to Feed Your Laying Hens* (PNW-477): https://extension.oregonstate.edu/catalog/pnw-477-how-feed-your-laying-hens
