# Inventario de salud · 16 de diciembre de 2026

Borrador de #638 sobre la cabeza `2ebe4186`. Todas las rutas de este inventario quedan en `noindex,follow` y fuera del sitemap. La clasificación A/B/C describe la situación editorial heredada. Ninguna letra equivale a aprobación veterinaria. Las rutas se indican para localizar archivos en el borrador.

El recuento de palabras usa los campos de `textoDe` del constructor. Excluye navegación, textos comunes, referencias y nota editorial. Los enlaces específicos no incluyen la lista compartida de la OMSA y no son necesariamente estudios independientes.

| Ruta bajo `enfermedades/` | Clase | Población | Aviso | Palabras | Enlaces específicos |
| --- | :---: | --- | --- | ---: | ---: |
| `coriza.html` | B | gallinas | sin-aviso-especifico | 520 | 2 |
| `micoplasma.html` | B | gallinas | lista-segun-pais | 511 | 2 |
| `bronquitis.html` | B | gallinas | lista-segun-pais | 494 | 2 |
| `gripe-aviar.html` | A | alerta | inmediato | 488 | 2 |
| `newcastle.html` | A | alerta | inmediato | 529 | 3 |
| `marek.html` | B | gallinas | sin-aviso-especifico | 547 | 2 |
| `coccidiosis.html` | B | cria-crecimiento | sin-aviso-especifico | 526 | 2 |
| `acaro-rojo.html` | B | gallinas | sin-aviso-especifico | 429 | 2 |
| `piojos.html` | B | gallinas | sin-aviso-especifico | 512 | 2 |
| `lombrices.html` | B | gallinas | sin-aviso-especifico | 477 | 2 |
| `digestivas.html` | C | gallinas | sin-aviso-especifico | 433 | 2 |
| `carencias.html` | C | mixta | sin-aviso-especifico | 460 | 2 |
| `huevo-retenido.html` | A | puesta | sin-aviso-especifico | 317 | 2 |
| `prolapso.html` | A | puesta | sin-aviso-especifico | 342 | 2 |
| `pododermatitis.html` | C | gallinas | sin-aviso-especifico | 478 | 2 |
| `sarna-patas.html` | A | gallinas | sin-aviso-especifico | 387 | 2 |
| `pollitos.html` | C | cria | sin-aviso-especifico | 560 | 3 |
| `gumboro.html` | B | cria-crecimiento | lista-segun-pais | 529 | 3 |
| `salmonela-ponedoras.html` | B | huevos | sin-aviso-especifico | 609 | 5 |
| `laringotraqueitis.html` | B | gallinas | lista-segun-pais | 367 | 2 |
| `colera-aviar.html` | B | gallinas | sin-aviso-especifico | 317 | 2 |
| `viruela-aviar.html` | B | gallinas | sin-aviso-especifico | 299 | 2 |
| `colibacilosis.html` | B | gallinas | sin-aviso-especifico | 301 | 2 |
| `enteritis-necrotica.html` | B | engorde | sin-aviso-especifico | 316 | 2 |
| `coccidiosis-codorniz-japonesa.html` | B | codorniz | sin-aviso-especifico | 352 | 2 |
| `lesiones-codorniz-japonesa.html` | B | codorniz | sin-aviso-especifico | 369 | 2 |
| `primera-semana-engorde.html` | B | engorde-inicial | sin-aviso-especifico | 334 | 2 |
| `muerte-subita-engorde.html` | B | engorde-crecimiento | sin-aviso-especifico | 334 | 2 |
| `ascitis-engorde.html` | B | engorde-final | sin-aviso-especifico | 342 | 2 |

## Índices y anexos

La portada `enfermedades.html` contiene las vías de aviso, 14 signos de gallinas y pollos, el grupo aparte de codorniz japonesa y el parte de observación por recinto. Cada índice tiene fichas y ninguna URL coincide con otra del inventario.

| Ruta de categoría bajo `enfermedades/categoria/` | Fichas |
| --- | ---: |
| `respiratorias.html` | 5 |
| `viricas.html` | 4 |
| `parasitarias.html` | 4 |
| `digestivas.html` | 4 |
| `carencias.html` | 1 |
| `puesta.html` | 2 |
| `patas.html` | 3 |
| `pollitos.html` | 1 |
| `codorniz.html` | 2 |
| `engorde-fases.html` | 3 |

| Anexo de bienestar bajo `enfermedades/` | Alcance |
| --- | --- |
| `bienestar-codorniz-japonesa-golpes-recinto.html` | Golpes en el recinto de la codorniz japonesa |
| `bienestar-codorniz-japonesa-picaje-reproductoras.html` | Picaje en codornices japonesas reproductoras |
| `bienestar-pollo-engorde-arranque-agua.html` | Acceso al agua al arrancar pollos de engorde |
| `bienestar-pollo-engorde-crecimiento-cojera.html` | Cojera durante el crecimiento del pollo |
| `bienestar-pollo-engorde-final-calor.html` | Señales de calor al final del engorde |
| `bienestar-gallina-ponedora-picaje.html` | Picaje y daño de plumaje en ponedoras |
| `bienestar-codorniz-japonesa-lesiones-plantares.html` | Lesiones plantares en codorniz japonesa |
| `bienestar-pollo-engorde-sindrome-ascitico.html` | Frío temprano y registro ambiental en engorde |

## Conciliación del XML

En relación con `2ebe4186`, se retira exclusivamente `/enfermedades.html`. Frente a la base `eca6b96` también faltan, de forma deliberada, las fichas de ácaro rojo, coccidiosis y coriza y la guía de coriza en el blog, que ya estaban excluidas en ese borrador. La redirección de `/enfermedades/index.html` es independiente y sigue sin indexación. El generador del blog se prueba por separado para no absorber en esta entrega los ajustes de URLs y fechas de otras secciones.
