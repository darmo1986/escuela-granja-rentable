# Enlazado de ponedoras y fichas de razas: bloqueos actuales

**Corte:** 31-12-2026, 01:37 UTC.
**`main` remoto:** `8e9b27a71834fe1d1d0e6bca893299905bd4e315`.
**PR abiertas:** 359; #1262, #1264 y #1265 siguen abiertas. Las tres son documentales.

## Dictamen

La primera candidata condicional de #1265 sigue bloqueada en el destino. Pasé entonces al cluster de fichas de razas, pero no encontré una pareja fuente-destino libre de solape: las 73 páginas HTML revisadas bajo `razas/` y `pollos/` (excluyendo `pollos/index.html`) están tocadas por PR abiertas. No añadí enlaces ni modifiqué archivos del sitio o `sitemap.xml`.

## Verificación del main y de solapes

El SHA de `main` se comprobó con la API de GitHub y `git ls-remote`; coincidieron. Se obtuvieron las listas de archivos de las 359 PR abiertas sin errores y se comprobó que #1265 permanece abierta y sin fusionar. También se revisó el árbol remoto de archivos contra el que se hizo el cotejo. No se usó la referencia local desactualizada ni Search Console.

| Orden | Candidata / ruta | Bloqueos o estado en main | Decisión |
|---|---|---|---|
| 1. Ponedoras, primera según #1265 | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html` | La fuente no tiene solape y aún no contiene el enlace. El destino continúa afectado por #24, #28, #30, #66 y #67. | No editar mientras el destino esté bloqueado. Mantenerla como primera candidata cuando se libere y tras volver a comprobar ambas rutas. |
| 2. Fichas de razas | 73 páginas HTML bajo `razas/` y `pollos/` revisadas; ninguna está libre de PR abiertas. Todos los archivos del conjunto aparecen tocados por al menos una de #975 o #980, además de otros solapes por ficha. `razas.html` también tiene numerosos solapes, entre ellos #8, #67, #80, #880, #925, #966, #968, #973, #975, #980, #1199, #1203, #1215, #1257, #1259 y #1263. | No hay ficha destino libre para enlazar desde un artículo, ni una ficha fuente libre para enlazar hacia artículos. No tocar el índice ni las fichas. |
| 2a. Ponedoras, artículo que cita razas | `_articulos/2026-10-26-mejores-razas-gallinas-ponedoras.md` enlaza actualmente a `razas/leghorn.html`, `razas/sussex.html`, `razas/plymouth-rock.html` y `razas/australorp.html`. | La fuente está en #67, #771, #900 y #923; las fichas enlazadas también siguen en PR abiertas. | Los enlaces contextuales ya existen; no duplicar. |
| 2b. Engorde, artículo que cita líneas | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` menciona Cobb 500 y no tiene enlace a una ficha de línea. | Fuente: #771, #876, #1025 y #1202. Destino `pollos/cobb-500.html`: #80, #888, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. | Hay contexto para revisar un enlace futuro a la ficha Cobb 500, pero ambos extremos están bloqueados ahora. No editar. |
| 2c. Codornices | No aparece una ficha individual de codorniz en las rutas HTML bajo `razas/` o `pollos/`. La guía de referencia `blog/criar-codornices-desde-cero.html` sigue en #66 y #67. | No se presume ni se crea una ficha de raza inexistente; destinos relacionados que sí existen se deben reevaluar por separado tras despejar sus PR. | Sin pareja elegible en este bloque. |

## Siguiente bloque concreto propuesto (no ejecutado)

Mantener el orden acordado: primero, reevaluar la candidata de ponedoras de #1265 (`juntar-pollitas` → `blog/gallinas-ponedoras.html`) cuando el destino quede libre. Después, al desbloquearse ambos extremos, revisar como primera candidata nueva de engorde el enlace contextual desde `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` a `pollos/cobb-500.html`; confirmar antes que siga sin enlace y que no haya cambiado el contexto. Para codornices, proponer enlaces solo entre páginas existentes y verificadas, sin tratar las líneas o variedades como fichas que el repositorio no tiene. Cada paso requiere una nueva comprobación de `main`, del enlace existente y de todas las PR abiertas; ninguno se ejecutó en este tramo.
