# Cierre del inventario de enlazado interno post-20-dic-2026

**Base del inventario:** `origin/main` en `72cd2109bbe12ddae9316f90e196abf3baa0cead`.  
**Alcance:** las 13 rutas identificadas en la PR [#1227](https://github.com/darmo1986/escuela-granja-rentable/pull/1227), y las ocho mejoras de enlazado presentadas después. Este documento no cambia páginas, artículos, HTML ni sitemap.

## Estado de las 13 rutas

Las ocho mejoras están propuestas en PR abiertas. Ninguna está fusionada en la base de este inventario. Por eso, sus cambios cuentan como entregados para revisión, pero aún no como enlaces incorporados a `main` ni publicados.

| # | Ruta en el inventario | Estado al cierre y evidencia |
|---:|---|---|
| 1 | `ayudas/index.html` | **Sin mejora en este ciclo.** La PR #1227 la registró como página HTML presente y excluida por solapes con #1218, #1217, #1203, #1145, #1131, #1125 y #1116. Las siete siguen abiertas al consultar GitHub. La ruta no se modificó en las ocho PR de este inventario; revisar su resultado después de resolver esos solapes. |
| 2 | `blog/cuantas-gallinas-necesito-vivir-huevos.html` | **Ya enlazada en `main`.** El HTML contiene una miga de navegación a `gallinas-ponedoras.html` dentro de `/blog/` (enlace visible en la ruta de navegación, línea 150 del archivo en la base). La PR #1227 también la marcó como revisada en #1194. No se repitió el enlace. |
| 3 | `_articulos/2026-12-26-gallinas-de-guinea-pintadas.md` | **Sin mejora aplicable en este ciclo.** En la base existe la fuente, pero no un HTML de igual slug ni una entrada de sitemap. Además, la PR #1228 sigue abierta y modifica esta misma fuente. No se cambió ni se generó una página. |
| 4 | `_articulos/2026-12-22-puedo-vender-huevos-gallinas-requisitos-paises.md` | **Enlace propuesto en [#1240](https://github.com/darmo1986/escuela-granja-rentable/pull/1240), abierta y mergeable.** Añade el enlace contextual al índice de gallinas ponedoras `gallinas-ponedoras.html`. La fuente ya contenía un enlace local a la guía de coste por docena, pero no al índice. |
| 5 | `_articulos/2026-12-21-calendario-vacunacion-avicola-engorde-ponedoras-codornices.md` | **Enlace propuesto en [#1231](https://github.com/darmo1986/escuela-granja-rentable/pull/1231), abierta y mergeable.** Añade un enlace contextual al índice de ponedoras; la descripción de la PR identifica el punto de documentación e historial de aves. |
| 6 | `_articulos/2026-12-21-pollo-engorde-semana-a-semana-peso-consumo-conversion.md` | **Ya enlazada en la fuente de `main`.** Incluye `../pollos-engorde.html`, y ese destino existe en la base. La PR #1229 comprobó el enlace y lo omitió para no duplicarlo. No se afirma aquí que el HTML generado de este artículo esté publicado: no hay un archivo HTML de igual slug en el árbol de esta base. |
| 7 | `_articulos/2026-12-21-que-tiene-mi-gallina-guia-sintomas.md` | **Enlace propuesto en [#1233](https://github.com/darmo1986/escuela-granja-rentable/pull/1233), abierta y mergeable.** Añade el enlace al índice de ponedoras tras enlaces a fichas de enfermedades existentes. |
| 8 | `_articulos/2026-12-21-criar-gallinas-ponedoras-primer-huevo.md` | **Enlace propuesto en [#1227](https://github.com/darmo1986/escuela-granja-rentable/pull/1227), abierta y mergeable.** Añade un enlace al índice pilar de ponedoras en la sección de continuación de lectura. |
| 9 | `_articulos/2026-12-21-pienso-casero-gallinas-ponedoras.md` | **Enlace propuesto en [#1229](https://github.com/darmo1986/escuela-granja-rentable/pull/1229), abierta y mergeable.** Añade el enlace al índice de ponedoras junto a los enlaces de continuación al final de la sección práctica. |
| 10 | `_articulos/2026-12-21-gallinero-casero-medidas-plano-errores.md` | **Enlace propuesto en [#1235](https://github.com/darmo1986/escuela-granja-rentable/pull/1235), abierta y mergeable.** Convierte en enlace contextual la referencia a la guía de pollos de engorde, con destino `../pollos-engorde.html`, que existe en la base. La misma fuente ya enlazaba a guías de ponedoras y codornices. |
| 11 | `_articulos/2026-12-21-cuanto-cuesta-montar-granja-gallinas.md` | **Enlace propuesto en [#1237](https://github.com/darmo1986/escuela-granja-rentable/pull/1237), abierta y mergeable.** Añade un enlace contextual al índice de artículos sobre ponedoras en el cierre editorial. |
| 12 | `_articulos/2026-12-21-cuantas-gallinas-necesito-vivir-huevos.md` | **Sin mejora adicional aplicable.** Es la fuente asociada a la ruta HTML de la fila 2. La página publicada ya enlaza al índice por su miga de navegación y fue revisada en #1194, según el inventario de #1227. No se duplicó el enlace desde la fuente. |
| 13 | `_articulos/2026-12-21-incubadora-casera-como-hacerla-y-que-funcione.md` | **Enlace propuesto en [#1238](https://github.com/darmo1986/escuela-granja-rentable/pull/1238), abierta y mergeable.** Añade un enlace contextual al hub publicado `/blog/incubacion.html`; la fuente ya enlazaba a guías específicas de incubación, pero no a ese índice. |

### Lectura del estado

En el inventario hay ocho cambios de fuente esperando revisión y fusión. Dos rutas ya tienen navegación hacia su índice pilar: la página publicada de cuántas gallinas hacen falta y la fuente de engorde semana a semana. Una ruta HTML, Ayudas, quedó fuera por solapes documentados. La fuente de gallina de Guinea está cubierta por una PR distinta y no tenía una página generada equivalente en la base. La fuente de cuántas gallinas hacen falta corresponde a la página ya enlazada de la fila 2.

## Orden recomendado para revisar y fusionar

Las ocho PR están abiertas, son mergeable y modifican archivos fuente distintos. No se detectó solape entre ellas ni con otras PR abiertas en sus respectivos archivos fuente al crear cada PR. La secuencia conserva el orden de trabajo y la prioridad editorial aplicada. Revisar y fusionar una PR cada vez; no fusionar automáticamente.

| Orden | PR | Ruta y enlace | Comprobación después de fusionar |
|---:|---:|---|---|
| 1 | [#1227](https://github.com/darmo1986/escuela-granja-rentable/pull/1227) | Primer huevo → índice de ponedoras | Confirmar que el diff quedó en la fuente correcta; tras la publicación, abrir el artículo y comprobar que el enlace lleva a `blog/gallinas-ponedoras.html`. |
| 2 | [#1229](https://github.com/darmo1986/escuela-granja-rentable/pull/1229) | Pienso casero → índice de ponedoras | Comprobar el nuevo enlace junto a la sección práctica y verificar el destino publicado. |
| 3 | [#1231](https://github.com/darmo1986/escuela-granja-rentable/pull/1231) | Calendario de vacunación → índice de ponedoras | Revisar el contexto de documentación e historial de aves y abrir el destino para descartar 404 o redirección inesperada. |
| 4 | [#1233](https://github.com/darmo1986/escuela-granja-rentable/pull/1233) | Guía de síntomas → índice de ponedoras | Confirmar que el enlace acompaña la salida de lectura y que el texto no altera el contenido de salud existente. |
| 5 | [#1235](https://github.com/darmo1986/escuela-granja-rentable/pull/1235) | Gallinero → guía de engorde | Confirmar que la referencia se resuelve desde la página del blog a `pollos-engorde.html` en la raíz, sin romper los enlaces ya presentes a ponedoras y codornices. |
| 6 | [#1237](https://github.com/darmo1986/escuela-granja-rentable/pull/1237) | Costes de granja → índice de ponedoras | Confirmar el enlace en el cierre del artículo y verificar el destino `blog/gallinas-ponedoras.html`. |
| 7 | [#1238](https://github.com/darmo1986/escuela-granja-rentable/pull/1238) | Incubadora casera → hub de incubación | Confirmar que el enlace lleva a `/blog/incubacion.html` y que siguen funcionando los enlaces a guías de incubación específicas. |
| 8 | [#1240](https://github.com/darmo1986/escuela-granja-rentable/pull/1240) | Requisitos de venta de huevos → índice de ponedoras | Confirmar que el enlace añadido es navegación temática y que no altera las referencias oficiales del artículo; probar `blog/gallinas-ponedoras.html`. |

Después de cada fusión, revisar el estado del despliegue antes de probar la URL pública. Hacer una comprobación breve de escritorio y móvil del enlace y su destino. Si falla la generación o el destino, detener la siguiente fusión hasta resolverlo. Los diffs de estas ocho PR son independientes entre sí; una modificación concurrente a cualquiera de sus fuentes sería el conflicto previsible que exigiría rebase y nueva revisión.

## Siguiente bloque propuesto

Tras la revisión y publicación de las ocho PR, hacer primero una verificación post-fusión de esos enlaces en las rutas generadas. Después, iniciar un inventario separado de enlazado entre guías profesionales por país y sus hubs, con prioridad para España, México, Perú, Estados Unidos, Argentina y Colombia. Elegir una sola corrección clara y documentada para el siguiente tramo; esta propuesta no afirma que exista ya un hueco concreto ni ejecuta cambios.
