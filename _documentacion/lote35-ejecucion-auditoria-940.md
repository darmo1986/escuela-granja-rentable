# Auditoría #940 — lote 35: revisión prudente de la cojera en gallinas

**Base:** `origin/main` en `2d17c313` (25 de diciembre de 2026). Rama nueva: `audit/lote35-cojera-con-fuentes-20261225`.

## Hallazgo atendido

Se atendió la fila 55 del inventario `_documentacion/auditoria-contenido-pobre-huerfanas-pre-adsense-2026-12-22.md`: contenido de la página publicada `blog/cojera-gallinas-causas-revision.html`, severidad media, con recomendaciones y plazos sin fuentes identificables. El manuscrito asociado es `_articulos/2026-11-26-cojera-gallinas-causas-revision.md`. La fila seguía pendiente en la base usada para esta rama y no fue incluida en los archivos de los lotes 1–34.

## Cambios realizados

Se sincronizó el HTML objetivo desde el manuscrito, planificando la generación en memoria y guardando solo `blog/cojera-gallinas-causas-revision.html`. La nueva versión presenta la cojera como signo, no como diagnóstico; orienta a observar al ave y al grupo sin sujetarla, registrar los cambios visibles y revisar el entorno sin examinar ni tratar la lesión. Se retiraron las afirmaciones causales no sustentadas, las instrucciones de manipulación o limpieza, los remedios y los plazos de espera arbitrarios. Se añadieron criterios explícitos de derivación veterinaria y las señales de urgencia indicadas por MSD. El manuscrito activa `sin_promociones: true` y no incorpora productos, tienda ni enlaces afiliados.

## Fuentes consultadas

- [Manual de veterinaria de MSD — Exploración física de las aves de traspatio](https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/exploraci%C3%B3n-f%C3%ADsica-de-las-aves-de-traspatio), actualización indicada en noviembre de 2024: observación del comportamiento y señales de urgencia. El artículo no reproduce procedimientos de exploración física.
- [Manual de veterinaria de MSD — Manejo de aves de traspatio](https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/manejo-de-aves-de-traspatio): cama húmeda y problemas de almohadillas plantares. No se trasladaron sus protocolos ni umbrales cuantitativos.
- [Ohio State University Extension — Performing a Physical Exam on a Chicken (VME-20)](https://ohioline.osu.edu/factsheet/vme-20), 19 de febrero de 2019: cambios de comportamiento observables. Se excluyeron las instrucciones de sujeción y examen.
- [Virginia Tech Extension — Leg and Foot Disorders in Domestic Poultry (APSC-193NP)](https://pubs.ext.vt.edu/APSC/apsc-193/apsc-193.html), 12 de octubre de 2023: factores ambientales relacionados con problemas de patas y pies. Se utilizó solo como contexto para observar el alojamiento, no para recomendar tratamientos.

## Validación y límites

La planificación `blog.generar.planificar(root)` terminó con **0 errores y 0 avisos**; se guardó únicamente el HTML objetivo desde la salida en memoria. `git diff --check` pasó. Se validaron los dos bloques JSON-LD, canonical y Open Graph, cuatro imágenes relacionadas y tres rutas internas citadas; todos los recursos locales revisados existen. La comprobación del HTML confirmó que no quedan las instrucciones de sujeción/limpieza ni el plazo de 2–3 días del texto anterior, y que no se añadieron promociones comerciales. No se ejecutó la suite integral del repositorio; esta entrega solo modifica un artículo y su informe.

Este lote no agota la auditoría #940: quedan hallazgos pendientes que requieren revisión y posibles fuentes, además de la fusión editorial de los artículos sobre ácaros, que continúa diferida. Por ello, no se añade documento de cierre de toda la auditoría.

No se modificaron otros artículos ni se tocó la rama o la PR del lote 34 (`#1051`). Esta entrega queda para revisión; no se fusiona.
