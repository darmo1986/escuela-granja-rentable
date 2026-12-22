# Lote 6 de ejecución de la auditoría #940

**Fecha:** 22 de diciembre de 2026  
**Rama:** `audit/lote6-contenido-pobre-20261222`  
**Alcance:** siguiente mejora priorizada pendiente, sobre una página ya publicada en `main`. No se modifican páginas de razas, `razas.html`, `sitemap.xml`, componentes globales ni archivos de otros PR.

## Acción aplicada

Se atendió el hallazgo de severidad media para `blog/cascara-huevos-blandos-rotos.html`, inventariado en la fila de la auditoría #940 que señala cifras, recomendaciones nutricionales y afirmaciones de salud sin referencias identificables. Se actualizó únicamente su fuente Markdown: `_articulos/2026-11-07-cascara-huevos-blandos-rotos.md`.

La guía ahora diferencia cáscara blanda, huevo sin cáscara y cáscara agrietada; presenta posibles causas con lenguaje de incertidumbre; evita convertir la apariencia del huevo en diagnóstico; recomienda registrar el contexto y consultar al veterinario si el problema persiste, se extiende al lote o aparece junto a otros signos. Se retiraron cifras nutricionales no generalizables, afirmaciones no respaldadas y el plan arbitrario de recuperación en 14 días. No se incorporaron dosis, tratamientos ni plazos de mejora.

Las siete referencias del frontmatter se expresaron como enlaces Markdown para que el generador las publique como una sección **Fuentes** enlazada. Las citas inline existentes también se conservaron. El artículo mantiene su título, imágenes y enlaces internos.

## Fuentes técnicas consultadas

- [University of Georgia Cooperative Extension, Circular 1255, *A Dozen Egg Abnormalities*](https://fieldreport.caes.uga.edu/publications/C1255/) (revisión indicada por la publicación: julio de 2026): distingue anomalías de cáscara y enumera causas posibles, no diagnósticos individuales.
- [Mississippi State University Extension, *4-H Poultry Judging*](https://extension.msstate.edu/publications/4-h-poultry-judging): describe puesta prematura y factores que pueden asociarse con huevos blandos o cáscaras finas.
- [Oregon State University Extension, PNW-477, *Feeding the Laying Hen*](https://extension.oregonstate.edu/catalog/pub/pnw477): alimento para ponedoras y uso de conchilla molida aparte en ciertos lotes.
- [Manual MSD, necesidades nutricionales en aves de producción](https://www.msdvetmanual.com/es/aves-de-corral/nutrici%C3%B3n-y-manejo-ave-de-corral/necesidades-nutricionales-en-aves-de-producci%C3%B3n) y [deficiencias de vitaminas](https://www.msdvetmanual.com/es/aves-de-corral/nutrici%C3%B3n-y-manejo-ave-de-corral/deficiencias-de-vitaminas-en-aves-de-producci%C3%B3n): contexto sobre variabilidad nutricional y vitamina D3.
- [Manual MSD, bronquitis infecciosa en pollos](https://www.msdvetmanual.com/es/aves-de-corral/bronquitis-infecciosa/bronquitis-infecciosa-en-pollos): anomalías de huevo que pueden acompañar a la enfermedad; no se usan para autodiagnóstico.
- [Utah State University Extension, *A Farmer’s Guide to Egg Quality, Safety, and Flock Health*](https://extension.usu.edu/small-acreage-livestock/research/a-farmers-guide-to-egg-quality-safety-and-flock-health): calidad del huevo, roturas y manejo.

Las fuentes respaldan explicaciones generales y posibles asociaciones; no permiten identificar la causa de un huevo concreto ni prometer que un cambio aislado resolverá el problema.

## Pendientes y diferidos de #940

| Grupo | Pendiente | Motivo/estado |
|---|---|---|
| Necesita fuente o cotejo | Afirmaciones sobre yema, picaje, sobras y reposición/descarte después de la muda; manejo específico de Indian River y Hubbard Redbro; costes fechados de criar 100 pollos. | Requieren fuentes verificables y/o datos fechados antes de proponer cambios. No se añadieron en este lote. |
| PR abiertos, sujetos a revisión | #943 (calcio/grit y Arbor Acres), #947 (Ross 708), #948 (Cobb 500) y #951 (contextualización de resultados de Kuroiler). | No se tocaron sus ramas ni archivos; revisión y fusión corresponden a jefe maestro. La actualización sobre cáscara de este Lote 6 no sustituye la revisión de #943 ni la cierra. |
| Fusión editorial diferida y documentada | Posible consolidación de los artículos de piojos/ácaro rojo. | Se mantiene aplazada; no se fusiona, redirige ni modifica contenido relacionado. |
| Comercial/noindex excluido | `blog/grandpas-feeders-comedero-pedal-guia.html`. | Se conserva la exclusión ya documentada; no se promueve ni se enlaza. |
| Sin acción según la auditoría | Páginas de codornices marcadas «sin hallazgo/dejar» y la página de coccidiosis, para la que el lote 1 no identificó acción verificable. | No se inventa una mejora ni se cambia su estado en este lote. |

**La ejecución de #940 no queda cerrada:** persisten los pendientes de fuente/cotejo y las decisiones editoriales indicadas. No se concluye que se hayan agotado todos los hallazgos aplicables.

## Verificación

- `blog/generar.py` ejecutado desde un worktree temporal con el artículo actualizado; finalizó con código 0. El worktree temporal se retiró.
- HTML generado comprobado: canonical `https://granjarentable.com/blog/cascara-huevos-blandos-rotos.html`, sección `Fuentes` presente y referencias UGA y Mississippi State enlazadas.
- Comprobado que la salida ya no contiene el plan/promesa de recuperación en 14 días.
- `git diff --check` y revisión final de archivos se ejecutan antes del commit.
- No se accedió a Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.

**Estado:** PR nuevo para revisión; no fusionar desde esta tarea.
