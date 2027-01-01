# Bloque B: reevaluación de enlaces internos tras la PR #1300

**Corte:** 1 de enero de 2027, 00:37 UTC.
**Base comprobada:** `origin/main` en `ee21c73c649142b54ac658d31abb0fb4b03914ab`. Se usó el remoto tras `git fetch`; la referencia local `main` no coincidía y no se utilizó.
**Mapa de PR:** 392 PR abiertas; se recopilaron sus archivos mediante paginación, 4.974 entradas de archivo y sin errores de consulta. La PR #1300 estaba abierta y se incluyó en el mapa.

## Dictamen

No hay una oportunidad libre de solape entre las propuestas pertinentes de las auditorías #1265, #1267 y #1298. La candidata prioritaria de ponedoras sigue bloqueada en el destino; los destinos pilar de engorde y codornices también están en PR abiertas, y las fuentes alternativas citadas por las auditorías siguen bloqueadas o ya enlazan al destino. Las 73 páginas HTML comprobadas bajo `razas/` y `pollos/` (excepto `pollos/index.html`) aparecen tocadas por al menos una PR abierta: ninguna sirve ahora como extremo libre de una mejora entre fichas y guías.

Por ello, este tramo es solo documental. No se modifica contenido del sitio, HTML, `sitemap.xml` ni la PR #1300.

## Tabla actualizada de propuestas

| Orden | Propuesta / evidencia en `origin/main` | Solapes actuales | Dictamen |
|---|---|---|---|
| 1 · Ponedoras (#1265) | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` y `blog/gallinas-ponedoras.html` existen. La fuente no contiene un enlace directo al destino y no está tocada por PR abierta. | Destino: #24, #28, #30, #66 y #67. | **Bloqueada en destino.** Sigue siendo la primera propuesta para reevaluar cuando se despeje. |
| 2 · Engorde, guías (#1265) | Las fuentes `_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md` y `_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md` existen y no contienen el destino directo `pollos-engorde.html`. | Ambas fuentes: #923 y #925. Destino `pollos-engorde.html`: #80, #805, #888, #923, #925, #968, #973, #980, #986, #1272, #1292 y #1295. | **Bloqueada en ambos extremos.** No ejecutar. |
| 3 · Engorde, seguimiento (#1265) | `_articulos/2026-11-27-peso-pollos-engorde-seguimiento.md` ya contiene un enlace a `pollos-engorde.html`. | Fuente: #899, #1025 y #1217. | **Ya enlazada en `main`; no duplicar**, además de estar bloqueada. |
| 4 · Fichas de razas (#1267) | Hay 73 páginas HTML bajo `razas/` y `pollos/` (excepto `pollos/index.html`). La revisión del conjunto encontró 0 archivos libres de PR abiertas. | Todas las 73 fichas están tocadas por una o más PR abiertas. | **Sin pareja fuente-destino libre** en el cluster. No editar fichas ni índice. |
| 5 · Engorde, Cobb 500 (#1267) | La fuente `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` y el destino `pollos/cobb-500.html` existen; la fuente no contiene el enlace directo. | Fuente: #771, #876, #1025 y #1202. Destino: #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. | **Bloqueada en ambos extremos.** |
| 6 · Codornices, crianza y hub (#1265) | `_articulos/2026-11-09-criar-codornices-desde-cero.md` existe y no contiene el enlace directo a `blog/criar-codornices-desde-cero.html`. | Fuente: #66, #287 y #805. Destino: #66 y #67. | **Bloqueada en ambos extremos.** |
| 7 · Codornices, huevos y hub (#1265) | `_articulos/2026-12-07-huevos-codorniz-recoger-limpiar-conservar.md` existe y no contiene el enlace directo a `blog/criar-codornices-desde-cero.html`. | Fuente: #529, #574, #696, #923 y #925. Destino: #66 y #67. | **Bloqueada en ambos extremos.** |
| 8 · Codornices, puesta y cuidados (#1298) | La fuente `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md` no contiene el enlace en `origin/main`; el destino `blog/cuidados-codornices.html` existe. | La fuente está en la PR abierta #1300, donde se propone el enlace; el destino no aparece tocado por otra PR abierta. | **Ya presentado en #1300; no repetir ni editar el archivo mientras siga abierta.** |

La ausencia/presencia de enlaces se comprobó en los archivos de `origin/main`; los solapes se cruzaron contra las listas de archivos de las 392 PR abiertas. Las rutas mencionadas existen en esa base remota.

## Siguiente propuesta concreta, sin ejecutar

Cuando se resuelvan todas las PR que tocan `blog/gallinas-ponedoras.html` (#24, #28, #30, #66 y #67), reevaluar primero el enlace contextual desde `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` a `blog/gallinas-ponedoras.html`. Antes de ejecutarlo, volver a comprobar `origin/main`, la ausencia del enlace en la fuente y los solapes de ambos extremos contra el mapa completo de PR abiertas. Si el destino sigue bloqueado, no forzar la edición: reevaluar después las fuentes de engorde enumeradas arriba, sin duplicar el enlace ya existente en el artículo de seguimiento de peso.

**Alcance de esta PR documental:** un solo informe; no modifica archivos del sitio ni fusiona ninguna PR.
