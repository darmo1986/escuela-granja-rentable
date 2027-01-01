# Codornices post-#1312: no hay pareja de enlazado elegible

No queda una pareja fuente→destino de codornices que supere a la vez los filtros de solape, enlace inexistente y destino sin referencias comerciales. No se modificó contenido del sitio. El corte usa `origin/main` en `2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9`.[1]

**Mapa de PR:** consulta completa y paginada a las 22:37 UTC: 420 PR abiertas, 5.350 rutas de archivo registradas y 0 errores. #1310, #1311 y #1312 seguían abiertas; se revalidó después que las tres continúan abiertas. #1315 también permanece abierta.[2] [3] [4] [5] [19]

## Reevaluación prioritaria de Cobb

La pareja `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html` sigue bloqueada en ambos extremos. El artículo fuente está afectado por #771, #876, #1025, #1202 y #1315. El destino está afectado por #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026, #1118, #1322 y #1330. Se pasa a codornices sin editar ninguno de esos archivos.[2] [5] [19]

## Parejas de codornices descartadas

| Fuente → destino | Comprobación en `origin/main` | Motivo del descarte |
|---|---|---|
| `_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md` → `blog/codornices-limpieza-cama.html` | Sin solape en los extremos y sin enlace directo. | El destino conserva navegación a afiliados, ebooks y tienda, banner de ebooks, cuatro enlaces de producto y pie comercial. No cumple el filtro de destino limpio.[6] [7] |
| El mismo artículo respiratorio → `blog/codornices-senales-enfermedad.html` | Sin enlace directo; el destino está afectado por #874. | El destino incluye navegación comercial, banner de ebooks y enlaces a productos. Falla por solape y por contenido comercial.[2] [8] |
| `_articulos/2026-12-21-codornices-vacio-sanitario-desinfeccion-jaulas-bandejas.md` → `blog/codornices-limpieza-cama.html` | Ya existe el enlace directo. | Sería duplicado; el destino también contiene los elementos comerciales indicados arriba.[7] [9] |
| `_articulos/2026-12-21-codornices-parasitos-externos-acaros-piojos-higiene.md` → `blog/codornices-cuarentena-bioseguridad.html` | Ya existe el enlace directo. | Sería duplicado. El destino conserva navegación comercial, banner de ebooks y enlaces de productos.[10] [14] |
| `_articulos/2026-11-13-codornices-agua-bebederos.md` → `blog/codornices-alojamiento-seguro.html` | Sin enlace directo. | La fuente ya incluye recomendaciones de productos y el destino tiene navegación comercial, banner de ebooks y productos. Se descarta, aunque no haya solape en esta pareja.[11] [12] |
| `_articulos/2026-12-21-codornices-splay-leg-patas-abiertas-polluelos-arranque.md` → `blog/codornices-primeros-siete-dias.html` | Ya existe el enlace directo. | Sería duplicado; el destino incluye banner de ebooks, navegación comercial y enlaces a productos.[13] [15] |
| `_articulos/2026-12-21-codornices-newcastle-gripe-aviar-protocolo-alerta.md` → `blog/codornices-cuarentena-bioseguridad.html` | Ya existe el enlace directo a cuarentena en el artículo. | Sería duplicado; el destino conserva navegación comercial, banner de ebooks y productos.[14] [16] |

Las 14 páginas HTML de codornices del directorio `blog/` son: `codornices-agua-bebederos`, `codornices-alimentacion-por-etapas`, `codornices-alojamiento-seguro`, `codornices-calor-frio-ventilacion`, `codornices-cuarentena-bioseguridad`, `codornices-grupos-picaje`, `codornices-limpieza-cama`, `codornices-no-ponen-causas`, `codornices-ponedoras-cuidados`, `codornices-primeros-siete-dias`, `codornices-senales-enfermedad`, `criar-codornices-desde-cero`, `cuidados-codornices` y `huevos-codorniz-recoger-limpiar-conservar`. Las 14 conservan referencias globales a afiliados, ebooks o tienda, así que ninguna es un destino limpio. Las dos páginas de registro-app también incluyen banner de ebooks. Sus wrappers canonizan a esas páginas y tampoco sirven como destino limpio.[1] [17] [18] [20] [21]

## Siguiente candidata condicional

Reevaluar `_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md` → `blog/codornices-alojamiento-seguro.html`. No hay enlace directo ni solape de PR en los extremos comprobados. La sección existente «Ventilación sin corrientes directas» ofrece un contexto relacionado. No se ejecuta porque el destino conserva navegación a afiliados, ebooks y tienda, banner de ebooks, enlaces a productos y pie comercial.[6] [12]

Reconsiderar este par solo después de limpiar las referencias comerciales del destino y volver a comprobar `origin/main`, el solape de ambos extremos y la ausencia de un enlace directo. No se propone ninguna otra edición en este tramo.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/commit/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9 "origin/main al corte"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pulls?q=is%3Aopen "Índice de PR abiertas"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/1310 "PR #1310"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/1311 "PR #1311"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/1312 "PR #1312"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md "Guía sobre problemas respiratorios de codornices"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/blog/codornices-limpieza-cama.html "Limpieza de cama en codornices"
[8]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/blog/codornices-senales-enfermedad.html "Señales de enfermedad en codornices"
[9]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-codornices-vacio-sanitario-desinfeccion-jaulas-bandejas.md "Artículo sobre vacío sanitario"
[10]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-codornices-parasitos-externos-acaros-piojos-higiene.md "Artículo sobre parásitos externos"
[11]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-11-13-codornices-agua-bebederos.md "Artículo sobre agua y bebederos"
[12]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/blog/codornices-alojamiento-seguro.html "Alojamiento seguro para codornices"
[13]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-codornices-splay-leg-patas-abiertas-polluelos-arranque.md "Artículo sobre patas abiertas en polluelos"
[14]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/blog/codornices-cuarentena-bioseguridad.html "Cuarentena y bioseguridad de codornices"
[15]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/blog/codornices-primeros-siete-dias.html "Primeros siete días de codornices"
[16]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-codornices-newcastle-gripe-aviar-protocolo-alerta.md "Artículo sobre Newcastle y gripe aviar en codornices"
[17]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/app-codornices/carne/index.html "Registro-app de carne"
[18]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/app-codornices/huevos/index.html "Registro-app de huevos"
[19]: https://github.com/darmo1986/escuela-granja-rentable/pull/1315 "PR #1315"
[20]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/registro-codorniz-carne.html "Alias de registro de carne"
[21]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/registro-codorniz-huevos.html "Alias de registro de huevos"
