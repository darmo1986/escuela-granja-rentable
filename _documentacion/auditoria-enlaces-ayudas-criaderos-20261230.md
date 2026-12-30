# Auditoría de enlaces pendientes: ayudas y criaderos

**Corte:** 30-12-2026, 22:43 UTC (23:43 CET).
**Base:** `main` remoto `8e9b27a71834fe1d1d0e6bca893299905bd4e315`.
**Alcance:** reevaluación de las candidatas de #1247 y auditoría documental de `ayudas/index.html` y `criaderos.html`. No se modificó ninguna página, HTML, artículo ni sitemap.

## Resultado ejecutivo

Ninguna candidata de especie queda libre y aplicable: las dos oportunidades ya resueltas están presentes en el `main` actual; la página de registros ya enlaza al hub normativo; las oportunidades restantes de engorde están bloqueadas por PR abiertas que tocan la página fuente o el destino; y las páginas de registro de codornices no ofrecen un contexto editorial claro para añadir un enlace. Por tanto, no forcé una edición y completo solo este inventario documental.

La referencia de `main` se comprobó con la API de GitHub y `git ls-remote`; ambas dieron el mismo SHA. La referencia local `origin/main` apuntaba a otro SHA (`bbda2656…`), por lo que no se utilizó como base. En la instantánea consultada constaban **354 PR abiertas**.

## Reevaluación de candidatas de #1247

| Prioridad | Candidata | Estado en el `main` remoto | Decisión |
|---|---|---|---|
| Ponedoras | `_articulos/2026-12-22-puedo-vender-huevos-gallinas-requisitos-paises.md` → guía/índice de ponedoras | #1240 está fusionada. La versión actual termina ofreciendo el «índice de artículos sobre gallinas ponedoras» con enlace a `gallinas-ponedoras.html`. | Resuelta en #1240; no duplicar. |
| Ponedoras | `_articulos/2026-10-29-registros-granja-avicola.md` → normativa por país | La guía ya enlaza `/normativa-avicola/index.html#capacidad` y advierte que los procedimientos varían por país. El archivo sigue afectado por #1001, #983, #876 y #513. | Ya enlazada y bloqueada por solapes; no editar. |
| Ponedoras | `blog/gallinas-ponedoras.html` | Sigue apareciendo en PR abiertas, entre ellas #67, #24, #30 y #28. | Bloqueada por solape. |
| Engorde | `normativa-avicola/index.html` → `pollos-engorde.html` | La página normativa está en #1256, #1125, #1027, #968, #888 y otras PR abiertas; el índice de engorde aparece, entre otras, en #80, #805, #986, #980, #973, #968 y #925. | Bloqueada en fuente y destino; no editar. #1232 y #1230 ya se fusionaron, pero no liberan estos archivos. |
| Codornices | `_articulos/2026-12-21-codornices-requisitos-legales-venta-huevos-envasado.md` → normativa por país | #1245 está fusionada. La guía actual contiene el enlace «normativa avícola por país y escala» a `/normativa-avicola/index.html`. | Resuelta en #1245; no duplicar. |
| Codornices | `registro-codorniz-huevos.html` y `registro-codorniz-carne.html` | Cada página es una portada breve con un solo enlace para abrir su herramienta. No contiene un pasaje editorial que justifique un enlace contextual a una guía nacional. | Sin oportunidad clara; no forzar. |

La PR #1247 ya consta fusionada en GitHub. La página `normativa-avicola/index.html` sigue teniendo solapes abiertos, así que el estado de #1245 no la libera para nuevas modificaciones.

## Enlaces pendientes observados

Las prioridades reflejan la cercanía entre el texto actual y la guía de destino, el orden acordado de especies y el posible valor de navegación. Son propuestas para revisar tras liberar los archivos; **no son cambios aplicados**.

| Prioridad | Página y contexto comprobado | Enlace contextual que falta | Ancla propuesta y destino existente | Estado/nota |
|---|---|---|---|---|
| **P1 · alta** | `ayudas/index.html#razas`: el texto afirma que las fichas de pollos de engorde tienen «su propio índice», pero los enlaces de esa sección llevan a Leghorn, Sasso y el índice general de razas. | Enlace directo desde esa sección al índice que el texto ya menciona. Hay un enlace al índice de engorde en el pie global, pero no en el bloque temático. | «Índice de pollos de engorde» → `/pollos-engorde.html`. El destino existe en `main`. | `ayudas/index.html` está en #1256; esperar resolución de la PR antes de editar. |
| **P2 · ponedoras** | `criaderos.html`, introducción: ya enlaza a qué pedir al criadero, compra/envío de huevos fértiles, curso y comparación de razas. No enlaza desde esa introducción a una guía general de ponedoras. | Añadir, si se conserva un pequeño grupo de recursos previos a contactar proveedores, una referencia a la guía de la especie; no repetirla en cada ficha de proveedor. | «Guía de gallinas ponedoras» → `/blog/gallinas-ponedoras.html`. El destino existe en `main`. | `criaderos.html` está en #1252 y #1256; propuesta bloqueada por solape. |
| **P2 · engorde** | La introducción de `criaderos.html` tampoco ofrece un acceso contextual al pilar de engorde, pese a que el directorio contiene proveedores que describen pollitos y líneas de engorde. | En el mismo grupo breve de recursos de la introducción, enlace único al índice/pilar; evitar añadir el mismo enlace en cada ficha. | «Índice de pollos de engorde» → `/pollos-engorde.html`. El destino existe en `main`. | Bloqueada por #1252/#1256 en `criaderos.html` y por varias PR abiertas en `pollos-engorde.html` (#80, #805, #986, #980, #973, entre otras). |
| **P2 · codornices** | La introducción de `criaderos.html` enlaza las guías de compra y la comparación de razas, pero no la guía existente para empezar a criar codornices. No hallé enlaces internos a ella en la página. | Añadir solo si se mantiene el grupo de recursos introductorios; no enlazar repetidamente desde las fichas de proveedores. | «Criar codornices desde cero» → `/blog/criar-codornices-desde-cero.html`. El destino existe en `main`. | `criaderos.html` está en #1252/#1256; propuesta bloqueada por solape. |
| **P3 · complementaria** | `ayudas/index.html#normativa`: se explica que el hub se centra en huevo de gallina para consumo y ya se enlaza al hub normativo. No se ofrece una ruta a la guía general de ponedoras. | Enlace complementario de manejo/especie, claramente separado de los requisitos legales y sin sugerir que sustituye la normativa. | «Guía de gallinas ponedoras» → `/blog/gallinas-ponedoras.html`. El destino existe en `main`. | Opcional, de menor urgencia que el enlace directo al índice de engorde; `ayudas/index.html` está en #1256. |

### Enlaces que ya funcionan como contexto

En la introducción de `criaderos.html` ya existen enlaces a «qué pedir al criadero al comprar gallinas», «qué preguntar si compras huevos fértiles por envío», el temario del curso y la comparación de razas. Las fichas también enlazan perfiles de razas en varios casos y algunas incluyen enlaces a registros oficiales de su país. No recomiendo duplicar esos enlaces ni añadir enlaces de normativa a fichas que no contengan una mención contextual a requisitos.

En particular, la revisión del `main` actual **no encuentra un bloque general que diga que hay que comprobar registros** en la introducción de criaderos. Por eso no traslado esa sugerencia preliminar como hallazgo confirmado ni propongo insertar allí un enlace legal sin una frase de partida adecuada.

## Bloqueos y siguiente paso

- `ayudas/index.html` aparece en #1256.
- `criaderos.html` aparece en #1252 y #1256.
- `normativa-avicola/index.html` y `pollos-engorde.html` tienen varias PR abiertas; las listas de archivos de #1256, #1125, #1027, #968, #888 y las PR del pilar confirman el solape.
- #1240, #1245 y #1247 constan fusionadas; no se tocaron. #1252 y #1256 siguen abiertas.

Tras la revisión/fusión de las PR que tocan esos archivos, el siguiente paso seguro es volver a inspeccionar el `main` resultante y, si siguen faltando, ejecutar **un solo enlace en un solo archivo**, primero el enlace contextual de `ayudas/index.html#razas` al índice de engorde; después, revisar las propuestas de criaderos en el orden ponedoras → engorde → codornices. La sugerencia complementaria de `ayudas/index.html#normativa` queda al final por ser menos directa.
