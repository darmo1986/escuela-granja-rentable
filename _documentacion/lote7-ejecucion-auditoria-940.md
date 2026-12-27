# Lote 7 de ejecución de la auditoría #940

**Fecha:** 22 de diciembre de 2026 · **Base:** `origin/main` en `0f738ac67fc50b00070acde889370c4e2602793e` · **Rama:** `audit/lote7-contenido-pobre-20261222`

**Alcance:** siguiente mejora priorizada de la primera ola de ponedoras, sobre una página publicada en `main`. No se tocaron otros artículos, razas, el sitemap, componentes globales ni ramas/archivos de PR abiertos.

## Hallazgo atendido

`blog/yema-naranja-que-darles.html` — severidad media según la auditoría #940. El título prometía indicar cantidades, mientras que el texto recomendaba una cantidad imprecisa y presentaba afirmaciones de pigmentación sin fuentes visibles suficientes. Los informes de los lotes anteriores habían dejado expresamente este artículo pendiente de cotejo.

## Cambios aplicados

Se actualizaron únicamente la fuente `_articulos/2026-11-22-yema-naranja-que-darles.md` y su salida generada `blog/yema-naranja-que-darles.html`.

- Se ajustaron título, título SEO y descripción para que no prometan una cantidad universal que las fuentes no respaldan.
- Se enlazaron cuatro referencias visibles y se precisó su alcance: ficha histórica de Minnesota (1968), estudios experimentales de Kljak et al. y Ortiz et al. (2021), y guía revisada de Oregon State University Extension.
- Se contextualizó el ensayo de Ortiz: 360 ponedoras Novogen White, 31 días y dietas experimentales que diferían en el tipo de maíz. El máximo observado hacia el día 12 se presenta como resultado de esas condiciones, no como plazo garantizado para cualquier lote.
- Se retiraron cifras históricas de concentración de ingredientes usadas como si fueran valores actuales, recomendaciones no verificadas sobre pimentón/apetito y la inferencia de que una yema pálida puede señalar por sí misma problemas digestivos o parasitarios.
- Se añadió la cautela de no convertir proporciones experimentales en recetas ni sustituir el alimento completo por un ingrediente. El artículo remite a orientación profesional si se pretende formular o modificar una dieta.
- Se conservan la imagen y su crédito, la ruta/canonical, el vídeo relacionado y los enlaces internos existentes. Se actualizó `actualizado` a `2026-12-22` para el JSON-LD.

No se añadieron cantidades, fórmulas, dosis ni protocolos clínicos.

## Fuentes verificadas

- [Speers, G. M. (1968), *Egg Yolk Pigmentation*, University of Minnesota Agricultural Extension Service](https://conservancy.umn.edu/server/api/core/bitstreams/0159cd29-80f9-4cd4-bd15-1ba3ae998c9f/content). La fuente identifica la variabilidad entre ingredientes; por su antigüedad se etiqueta en el artículo como boletín histórico y no se usan sus valores como análisis actual ni receta.
- [Kljak et al. (2021), *Plant Carotenoids as Pigment Sources in Laying Hen Diets*, *Foods* 10(4), 721](https://pmc.ncbi.nlm.nih.gov/articles/PMC8066449/). Consultada para la variación por fuente y dieta en ensayos de ponedoras; no se extrapolan proporciones experimentales al corral.
- [Ortiz et al. (2021), *Biofortified orange corn increases xanthophyll density and yolk pigmentation in egg yolks from laying hens*, *Poultry Science* 100(7), 101117](https://pmc.ncbi.nlm.nih.gov/articles/PMC8187250/). Consultada para el ensayo de dietas con distinto tipo de maíz y la acumulación observada en el contexto experimental.
- [Hermes, *How to feed your laying hens*, Oregon State University Extension, PNW 477 (publicado en 2016; revisado en 2024)](https://extension.oregonstate.edu/catalog/pub/pnw477). Consultada para describir los alimentos completos y la posibilidad de diluir una ración formulada al desplazarla con granos o complementos.

## Pendientes de #940 que siguen diferidos

La ejecución **no queda cerrada**. Esta lista refleja los diferidos anotados en los informes de ejecución anteriores y no reabre una auditoría completa de las 205 rutas.

| Grupo | Pendiente | Motivo/estado |
|---|---|---|
| Ponedoras — necesita fuentes/cotejo | `blog/picaje-ponedoras.html`, `blog/sobras-cocina-gallinas.html` y `blog/reposicion-descarte-tras-muda.html`. | Afirmaciones sanitarias, nutricionales o de seguridad deben cotejarse con fuentes específicas antes de cambiar el contenido. |
| Ponedoras — ya revisados en tramos previos, sin repetir aquí | `blog/ajo-cebolla-gallinas-limites.html`, `blog/alimento-casero-vs-balanceado.html`, `blog/gallinas-solo-maiz.html` y `blog/mezclar-pienso-maiz-proporciones.html`. | Los informes anteriores documentan fuentes/orientación existentes o cotejos previos; no se duplicaron cambios sin una nueva carencia verificable. La cáscara de huevo ya se atendió en el lote 6/#953. |
| Pollos de engorde — necesita fuente/datos | `pollos/indian-river.html` y `pollos/hubbard-redbro-ja57.html`; además `blog/cuanto-cuesta-criar-100-pollos-engorde.html`. | Las fichas requieren guía pertinente o contextualización verificable; los costes requieren datos fechados. No se inventaron precios. |
| PR abierto que no se toca | PR #948, ficha Cobb 500. | Sigue fuera de esta rama; no se modificó ni se duplicó su trabajo. |
| Fusión editorial diferida | `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html`. | La consolidación, preservación de contenido y cualquier redirección requieren decisión editorial del responsable. No se ejecutó fusión ni redirección. |
| Comercial/noindex excluido | `blog/grandpas-feeders-comedero-pedal-guia.html`. | Se mantiene excluido según los lotes anteriores; no se promovió ni se enlazó. |
| Sin acción verificable en #940 | Guías `blog/criar-codornices-desde-cero.html`, `blog/cuidados-codornices.html` y la página de coccidiosis registrada en el lote 6. | No se forzó una mejora donde la auditoría o los informes previos no documentaron una acción concreta. |

## Verificación

- [x] `blog/generar.py` ejecutado en una copia temporal con el artículo actualizado; terminó con código 0.
- [x] Salida HTML generada para `blog/yema-naranja-que-darles.html`; canonical propio conservado y sección visible de Fuentes presente.
- [x] Los dos bloques JSON-LD del HTML generado se validaron con `json.loads`; fecha de actualización coherente.
- [x] La salida copiada coincide byte a byte con la salida temporal validada (SHA-256 `bd240e61743ece92e78a1322c8ba92055a66b4bfff98b98d4fced2ebdb1bca94`).
- [x] `git diff --check` sin errores; solo cambiaron la fuente y el HTML generado de esta página antes de añadir este informe.
- [x] No se accedió a Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.

El lote se entrega en rama y PR nuevos para revisión; no se fusiona a `main` desde esta tarea.
