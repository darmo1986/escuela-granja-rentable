# Ejecución de la auditoría #940 — Lote 10

**Base:** `origin/main` en `f058f4e6`
**Rama:** `audit/lote10-contenido-pobre-20261223`
**Alcance:** siguiente acción priorizada sobre una página ya publicada en `main`. Sin cambios a la auditoría #940, componentes globales, sitemap, razas ni archivos de otros PR.

## Acción aplicada

La fila 38 de #940 marca `blog/ajo-cebolla-gallinas-limites.html` con contenido pobre y severidad media: cifras y afirmaciones de salud sin referencias visibles. El HTML de `main` conservaba recomendaciones antiguas sobre cantidades, frecuencia y ajo en el bebedero. La fuente editable `_articulos/2026-12-09-ajo-cebolla-gallinas-limites.md`, ya publicada en `main`, contiene desde su actualización del 17 de diciembre una versión prudente con las referencias enlazadas y sin esas recetas; el HTML no se había regenerado para reflejarla.

Se actualizó únicamente la salida `blog/ajo-cebolla-gallinas-limites.html` desde esa fuente, usando las funciones de renderizado del generador del blog y escribiendo solo el archivo objetivo. El cuerpo editorial no se amplió ni se le añadieron cifras. La única modificación adicional en la fuente fue `sin_promociones: true`, para evitar que la regeneración introduzca banners o accesos promocionales en esta página. No se modificaron plantillas ni componentes comunes.

El HTML actualizado muestra las citas inline que ya constaban en el Markdown, refleja `dateModified: 2026-12-17` y ya no contiene las dosis, periodicidades o recomendaciones de ajo en agua del HTML obsoleto.

## Fuentes verificadas y límites de uso

- [Estudio de 108 ponedoras sobre polvo de ajo y/o cebolla incorporado al alimento, *Bulletin of the National Research Centre* (2019)](https://link.springer.com/article/10.1186/s42269-019-0061-6). Es un ensayo de dietas preparadas; no evalúa ajo machacado en bebederos como prevención de infecciones ni autoriza trasladar una cantidad experimental a un corral doméstico. Se conserva la redacción prudente de la fuente Markdown; por la ambigüedad detectada en la presentación de algunos resultados, no se amplían sus conclusiones.
- [Estudio de ingestión de cebolla verde en gansos, *Journal of Veterinary Diagnostic Investigation* (2004)](https://pubmed.ncbi.nlm.nih.gov/15305744/). La especie estudiada son gansos, no gallinas; no se extrapola como umbral de toxicidad o dosis para gallinas.
- [University of Minnesota Extension, “Raising chickens for eggs”](https://extension.umn.edu/agriculture/animals-and-livestock/poultry/raising-chickens-for-eggs). Confirma la recomendación de acceso continuo a agua limpia y fresca y de utilizar alimento preparado equilibrado; no respalda añadir ajo al agua.
- [Texas A&M University CVM, “Backyard Chickens Part 2: Maintaining Healthy Birds” (2023)](https://stories.tamu.edu/news/2023/03/10/backyard-chickens-part-2-maintaining-healthy-birds/). Se cita para distinguir alimentos formulados según etapa y tipo de ave; no se usa para prescribir cantidades de ajo o cebolla.
- [U.S. FDA, “Reporting Problems with Horse or other Livestock Feed/Food”](https://www.fda.gov/animal-veterinary/report-problem/reporting-problems-horse-or-other-livestock-feedfood). Sustenta qué datos conservar ante una incidencia con alimento comercial (producto, envase/lote e historial de consumo); no es una guía de diagnóstico clínico.

No se añadió una dosis, tratamiento ni conclusión clínica. La orientación se mantiene educativa y deriva al veterinario ante una exposición preocupante.

## Pendientes de #940 y estado de la ejecución

**La ejecución no está agotada ni se declara cerrada.** La siguiente revisión de la primera ola de ponedoras debe continuar con los hallazgos que sigan elegibles en `main`, en particular `blog/alimento-casero-vs-balanceado.html`, `blog/gallinas-solo-maiz.html` y `blog/mezclar-pienso-maiz-proporciones.html`. Sus afirmaciones y referencias requieren cotejo específico antes de proponer cambios; este PR no las toca.

Las acciones que ya están en ramas/PR separados se excluyeron para no duplicarlas: #948 (Cobb 500), #962 (yema naranja), #964 (costes de 100 pollos, reposición tras muda, sobras e Indian River, entre otros) y #965 (aves de edades mezcladas). Siguen abiertos y no se modificaron. Los PR #941, #943, #947, #951 y #953 constan fusionados y no se repitieron sus archivos.

La posible fusión editorial entre `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` permanece **DIFERIDA**: no se fusionan, reescriben ni redirigen en este lote. Las páginas de codornices que #940 marca «sin hallazgo/dejar» no se fuerzan como cambios; el orden posterior de la auditoría permanece pendiente.

## Validación

- [x] Fuente del artículo cargada y validada por el generador; salida individual creada con su renderizador.
- [x] Las cinco fuentes enlazadas aparecen en el HTML actualizado; las afirmaciones se mantienen dentro de su alcance.
- [x] Ausentes del HTML generado las antiguas recomendaciones numéricas y el consejo de ajo en el bebedero.
- [x] Metadatos generados coherentes con la fuente; canónica del artículo conservada.
- [x] `sin_promociones: true` evita incorporar elementos promocionales a esta página.
- [x] **Compilación integral verificada:** la planificación global se detiene por cuatro imágenes de noticias ausentes en la base, ajenas a este lote: `img/blog/noticia-ayudas-salmonela-andalucia.webp`, `img/blog/noticia-huevo-mexico-navidad.webp`, `img/blog/noticia-gripe-aviar-zonas-riesgo.webp` y `img/blog/noticia-huevo-colombia-carton.webp`. No se modificaron ni se crearon esas imágenes, ni se escribió una salida global. El HTML de este artículo sí se generó y validó de forma aislada.
- [x] `git diff --check` sin errores; los 24 enlaces internos del área principal resuelven y las 4 imágenes presentes en la página tienen archivo y texto alternativo válidos. El diff se limita a la fuente del artículo, su HTML generado y este informe.
- [x] Sin acceso a Search Console, inicio de sesión de Google ni solicitud de AdSense.

La revisión y fusión del PR corresponden a jefe maestro.
