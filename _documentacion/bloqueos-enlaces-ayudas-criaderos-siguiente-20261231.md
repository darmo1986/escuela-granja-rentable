# Bloqueos de enlazado: ayudas y criaderos; siguiente bloque propuesto

**Corte:** 31-12-2026, 00:40 CET (23:40 UTC del 30-12).
**`main` remoto:** `8e9b27a71834fe1d1d0e6bca893299905bd4e315`.
**PR #1262:** abierta, sin fusionar; es documental y no modifica los archivos de contenido revisados.

## Resultado

No hay una propuesta de #1262 que pueda ejecutarse ahora sin solapar con PR abiertas. La primera candidata, el enlace contextual desde `ayudas/index.html#razas` al índice de pollos de engorde, está bloqueada tanto en la página de origen como en el destino. Las propuestas siguientes desde `criaderos.html` también están bloqueadas en la página de origen y, según la especie, en sus destinos. No edité páginas ni sitemap; este PR contiene solo la tabla de reevaluación y el siguiente bloque sugerido.

Comprobé el SHA de `main` mediante la API de GitHub y `git ls-remote`, con el mismo resultado. La referencia local `origin/main` seguía en `bbda2656…`; no la utilicé. Se contaron **356 PR abiertas** y se inspeccionaron sus listas de archivos frente a las páginas fuente y destinos de las propuestas, sin errores de consulta.

## Revaluación de cada propuesta de #1262

| Orden | Propuesta / ancla | Fuente y destino | Bloqueo actual | Decisión |
|---|---|---|---|---|
| 1 | Ayudas: «Índice de pollos de engorde» | `ayudas/index.html#razas` → `/pollos-engorde.html` | Fuente: #1116, #1125, #1131, #1145, #1203, #1217, #1218 y #1256. Destino: #80, #805, #888, #925, #968, #973, #980 y #986. | **Bloqueada** en ambos extremos; no editar. |
| 2 | Criaderos/ponedoras: «Guía de gallinas ponedoras» | `criaderos.html` → `/blog/gallinas-ponedoras.html` | Fuente `criaderos.html`: #133, #136, #517, #573, #603, #679, #810, #816, #888, #923, #927, #961, #966, #970, #1027, #1036, #1126, #1129, #1142, #1193, #1207, #1211, #1215, #1217, #1252 y #1256. Destino: #24, #28, #30, #66 y #67. | **Bloqueada**; no editar. |
| 3 | Criaderos/engorde: «Índice de pollos de engorde» | `criaderos.html` → `/pollos-engorde.html` | Mismos bloqueos de `criaderos.html` de la fila anterior; destino bloqueado por #80, #805, #888, #925, #968, #973, #980 y #986. | **Bloqueada**; no editar. |
| 4 | Criaderos/codornices: «Criar codornices desde cero» | `criaderos.html` → `/blog/criar-codornices-desde-cero.html` | `criaderos.html` mantiene los solapes indicados; destino en #66 y #67. | **Bloqueada**; no editar. |
| 5 | Ayudas/normativa: «Guía de gallinas ponedoras» | `ayudas/index.html#normativa` → `/blog/gallinas-ponedoras.html` | Fuente: #1116, #1125, #1131, #1145, #1203, #1217, #1218 y #1256. Destino: #24, #28, #30, #66 y #67. | **Bloqueada**; además, es complementaria y de menor prioridad que la primera propuesta. |

Los destinos de las filas se comprobaron en el `main` remoto. La lista de bloqueos corresponde a archivos tocados por PR abiertas al corte; una PR que se cierre o fusione no libera automáticamente las demás que afectan al mismo archivo.

## Candidatas del cierre #1247: cambios desde el corte anterior

| Área | Estado vigente comprobado | Decisión de este tramo |
|---|---|---|
| Ponedoras: guía de venta de huevos por país (`_articulos/2026-12-22-puedo-vender-huevos-gallinas-requisitos-paises.md`) | #1240 está fusionada y la versión actual enlaza al índice de artículos sobre gallinas ponedoras. | Resuelta; no duplicar. |
| Ponedoras: registros de granja (`_articulos/2026-10-29-registros-granja-avicola.md`) | La versión actual ya enlaza `/normativa-avicola/index.html#capacidad`; el archivo sigue en #513, #876, #983 y #1001. | Enlace existente y archivo bloqueado. |
| Ponedoras: hub `blog/gallinas-ponedoras.html` | Sigue en #24, #28, #30, #66 y #67. | Bloqueada. |
| Engorde: hub normativo → pilar de engorde | `normativa-avicola/index.html` sigue tocado, entre otras, por #658, #794, #795, #796, #797, #799, #800, #801, #834, #888, #923, #968, #1027, #1125 y #1256. `pollos-engorde.html` sigue en #80, #805, #888, #925, #968, #973, #980 y #986. #1230 y #1232 constan fusionadas, pero no eliminan los solapes que quedan. | Bloqueada en fuente y destino. |
| Codornices: guía legal de venta de huevos/envasado | #1245 está fusionada y la guía ya enlaza al hub normativo por país. | Resuelta; no duplicar. |
| Codornices: `registro-codorniz-huevos.html` y `registro-codorniz-carne.html` | Son portadas breves que conducen a sus herramientas; no contienen un pasaje editorial idóneo para añadir un enlace contextual a una guía. | Sin mejora clara; no forzar. |

## Siguiente bloque de enlazado propuesto (no ejecutado)

Cuando jefe maestro resuelva las PR abiertas que afectan a estas rutas, hacer una nueva auditoría de enlaces internos **fuera de `ayudas/index.html` y `criaderos.html`**, tomando como páginas de referencia —en este orden—:

1. `blog/gallinas-ponedoras.html` y sus artículos relacionados, para ponedoras.
2. `pollos-engorde.html` y sus artículos relacionados, para engorde.
3. `blog/criar-codornices-desde-cero.html` y las guías relacionadas de codornices.

El objetivo sería detectar una sola primera oportunidad contextual libre de solape hacia las guías/pilares de especie, sin repetir enlaces existentes. Al iniciar ese bloque habrá que volver a contrastar cada archivo fuente y destino con el estado entonces vigente de `main` y de todas las PR abiertas. No se propone ahora ningún archivo nuevo para editar ni se ejecuta ningún enlace en esas páginas.
