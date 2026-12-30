# Estado del bloque de enlazado profesional por país y especie

**Fecha de comprobación:** 30-12-2026, 10:38 UTC.
**Base revisada:** `origin/main` `e4175e0823a0d023a2236ad25dcacb6d97841422`.
**PR abiertas consultadas:** 369. Se comprobaron sus listas de archivos; no se modificó ninguna PR abierta.

## Resultado

No encontré una corrección nueva que cumpla simultáneamente el orden de prioridad (ponedoras, engorde y codornices), el alcance de enlazar guías profesionales por país con sus hubs y la condición de no solapar con PR abiertas. Por eso no se cambió ninguna página del sitio. La PR #1245 sigue abierta y sin fusionar; se registra solo como el enlace ya propuesto en el tramo anterior.

## Candidatas revisadas

| Orden / especie | Página y destino pertinente | Estado comprobado | Decisión |
|---|---|---|---|
| 1. Ponedoras | `_articulos/2026-12-22-puedo-vender-huevos-gallinas-requisitos-paises.md` → índice de ponedoras | La fuente aparece en la PR #1240, abierta. | Bloqueada por solape; no editarla. |
| 2. Ponedoras | `_articulos/2026-10-29-registros-granja-avicola.md` → normativa por país/escala | La fuente ya enlaza `/normativa-avicola/index.html#capacidad` en `main` (sección sobre trámites españoles y confirmación local). Además, la fuente figura en #1001, #983, #876 y #513; su HTML asociado figura en #67. | Sin mejora de enlace clara y con solapes; no repetir ni editar. |
| 3. Ponedoras | `blog/gallinas-ponedoras.html` | Tiene solapes con #67, #66, #30, #28 y #24. | No editar el hub. |
| 4. Engorde | `normativa-avicola/index.html` → `pollos-engorde.html` | El hub nacional existe en `main`, con título «Normativa avícola por país y escala», pero su archivo está en #1232, #1230, #1125, #1027, #968, #888, #834, #801, #800, #799, #797, #796, #795, #794 y #658. El pilar `pollos-engorde.html` también está en #986, #980, #973, #968, #925, #888, #805 y #80; el hub de blog `blog/pollos-de-engorde.html`, en #67, #66, #30, #28 y #24. En el barrido de rutas y fuentes de `main` no apareció una guía independiente de trámites de engorde por país fuera del hub compartido. | Bloqueada por solapes; no editar. No se inventa una ruta alternativa. |
| 5. Codornices | `_articulos/2026-12-21-codornices-requisitos-legales-venta-huevos-envasado.md` → normativa por país/escala | La fuente es la única modificada por #1245, abierta y sin fusionar. | Ya propuesta en #1245; no duplicar ni tocar esa PR. |
| 6. Codornices | `registro-codorniz-huevos.html` y `registro-codorniz-carne.html` | No aparecen en los archivos de las PR abiertas comprobadas, pero el contenido de `main` consiste en una portada breve con un enlace para abrir la herramienta de registro correspondiente; no presenta trámites por país ni una sección profesional que justifique un enlace contextual a un hub nacional. | Libres de solape, pero fuera del alcance aplicable; no forzar un enlace. |

La referencia nacional común es el hub `normativa-avicola/index.html`; el inventario de PR confirma que está siendo modificado en varias ramas. No se tocó. Para ponedoras, el enlace a la guía pilar ya está propuesto en #1240. Para engorde, la página de seguimiento semanal ya fue comprobada en el cierre #1242 como enlazada desde su fuente a `../pollos-engorde.html`; no se repite ese enlace.

## PR del ciclo comprobadas y preservadas

Al consultar GitHub seguían abiertas #1227, #1229, #1231, #1233, #1235, #1237, #1238, #1240, #1242 y #1245. Se dejaron intactas. En particular, #1245 sigue pendiente de revisión/fusión y su fuente no puede volver a elegirse en este tramo.

## Siguiente bloque propuesto (no ejecutado)

Después de que jefe maestro revise y fusione las PR pertinentes, actualizar el inventario desde el nuevo `main` y comprobar cada ruta de salida y destino. Mantener este orden: (1) ponedoras, empezando por verificar el resultado de #1240 y buscando otra guía nacional solo si existe en `main` y no duplica enlaces; (2) engorde, cuando el hub nacional y el pilar estén libres de cambios concurrentes; (3) codornices, tras verificar la publicación de #1245. Para España, México, Perú, EE. UU., Argentina y Colombia, registrar únicamente los destinos que existan y estén servidos; una vez elegido el primer archivo libre, hacer un solo enlace contextual en un solo archivo. No se propone ni se ejecuta una edición hasta esa comprobación.
