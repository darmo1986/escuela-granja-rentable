# Auditoría de enlazado: ayudas y trámites por país

**Corte:** 1 de enero de 2027, 23:44 UTC. **Base:** `origin/main` `2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9`. **Resultado:** no se ejecuta ningún enlace; las parejas comprobadas no satisfacen todos los filtros a la vez.

## Inventario y solapes

El inventario automático por nombres de archivo encontró 35 rutas Markdown/HTML que contienen términos de ayuda, subvención, trámite, requisitos, normativa, legal, permiso, registro, criadero, venta de huevos o país. Es un censo de rutas candidatas por nombre, no una afirmación de que las 35 páginas se hayan leído íntegramente. La selección y descarte explícitos de este informe se limitan a las parejas y rutas siguientes.

Al corte se revalidó el mapa completo: **423 PR abiertas, 5.372 registros de archivos modificados y 2.100 rutas únicas**, sin errores de obtención. La PR #1333 del clúster de aves está incluida en el mapa; solo toca su documento de auditoría y no cambia ninguno de los extremos candidatos descritos aquí. El `origin/main` consultado conserva el SHA indicado.

| Ruta candidata | Solape abierto actual | Evidencia/estado |
|---|---:|---|
| `_articulos/2026-12-22-puedo-vender-huevos-gallinas-requisitos-paises.md` | Ninguno | Publicada (`borrador:false`, `sin_promociones:true`); no contiene enlace directo al artículo legal de codornices. |
| `_articulos/2026-12-21-codornices-requisitos-legales-venta-huevos-envasado.md` | Ninguno | Publicada; no contiene enlace directo de vuelta a la guía de venta de huevos de gallina. |
| `_noticias/2026-12-19-ayudas-salmonela-andalucia.md` | #873, #1320 | La noticia enlaza a la normativa española y a la guía de salmonela, no al índice de ayudas. |
| `ayudas/index.html` | #1116, #1125, #1131, #1145, #1203, #1217, #1218, #1256, #1280, #1294, #1322 | Destino bloqueado. Además, el HTML actual muestra «Ebooks» en navegación y pie (líneas 199 y 469 del archivo de `origin/main`): no pasa el filtro de destino limpio. |
| `normativa-avicola/index.html` | #658, #794, #795, #796, #797, #799, #800, #801, #834, #888, #923, #968, #1027, #1125, #1256, #1280 | Hub por país bloqueado por 16 PR abiertas. |
| `blog/registros-granja-avicola.html` | #66, #67 | Página de trámites/registro bloqueada. |
| `_articulos/2026-11-13-negocio-venta-huevos-fertiles.md` → `blog/negocio-venta-huevos-fertiles.html` | Ninguno | La página generada enlaza a `/afiliados.html` desde su navegación; destino no limpio, por lo que se descarta aunque los archivos estén libres. |
| `_articulos/2026-12-06-gastos-gallinero-registro-simple.md` → `blog/gastos-gallinero-registro-simple.html` | Fuente: #511, #873; destino: ninguno | La fuente está bloqueada; el HTML destino también conserva navegación a afiliados. |

## Parejas revisadas y dictamen

### 1. Guía de venta de huevos de gallina → requisitos legales de venta de codorniz

**Par:** `_articulos/2026-12-22-puedo-vender-huevos-gallinas-requisitos-paises.md` → `_articulos/2026-12-21-codornices-requisitos-legales-venta-huevos-envasado.md`. Ambos extremos existen en `origin/main`, están publicados, no tienen solape abierto y no hay enlace directo entre ellos. La fuente declara `sin_promociones:true`.

**No se edita.** El destino, aunque es una guía normativa y no muestra enlaces a afiliados, tienda o ebooks en el contenido Markdown, sí contiene referencias comerciales explícitas: enlaza a «costes reales y margen en huevos de codorniz» y a una guía de rentabilidad; habla de «clientes recurrentes de mayor margen» y de «profesionalizar tu granja». Dado el filtro estricto de no añadir enlaces a destinos con referencias comerciales, no lo considero elegible. El hecho de que el tema sea legal no elimina esas referencias presentes en el destino.

### 2. Noticia de ayuda de Andalucía → índice de ayudas

**Par condicional:** `_noticias/2026-12-19-ayudas-salmonela-andalucia.md` → `ayudas/index.html`. El contexto es pertinente y el enlace no está ya en la fuente, pero la fuente está solapada por #873 y #1320; el destino, por once PR enumeradas arriba, y además contiene enlaces visibles a «Ebooks». **Descartado ahora** por solape en ambos extremos y por el filtro comercial; no se insertó nada.

### 3. Venta de huevos fértiles y registro de gastos

La ruta libre de huevos fértiles no habilita un enlace seguro: el HTML destino conserva un enlace visible a `/afiliados.html`. En el otro ejemplo, la fuente de registro de gastos está solapada por #511 y #873 y su HTML destino también conserva navegación a afiliados. Se descartan sin edición.

## Siguiente candidata condicional

Cuando se resuelvan los solapes de la noticia (#873, #1320) y de `ayudas/index.html` (#1116, #1125, #1131, #1145, #1203, #1217, #1218, #1256, #1280, #1294, #1322), revalidar primero el par **noticia de ayudas de Andalucía → índice de ayudas**. Solo sería elegible si ambos extremos siguen publicados y libres, el enlace no existe ya y la versión resultante del destino deja de mostrar referencias a ebooks/afiliación/tienda. Si cualquiera de esas condiciones falla, no forzar el enlace; pasar al siguiente par solo tras revisar sus dos extremos.

La pareja de venta de huevos de gallina → requisitos legales de codorniz no se propone como siguiente enlace mientras el destino conserve los enlaces y menciones a costes, margen y rentabilidad; cambiar esa condición exigiría una limpieza editorial previa revisada por jefe maestro.

## Límite del trabajo

Se revisaron rutas y fragmentos textuales de `origin/main` y el mapa completo de PR abiertas. No se modificaron artículos, noticias, hubs, HTML, sitemap ni fuentes legales; no se actualizó ni inventó ningún trámite, importe, norma o recomendación. `git diff --check` se verificó sobre el documento. El cambio local preexistente en `_articulos/2026-12-16-codorniz-japonesa-comparar-tandas-incubacion.md` se preservó sin tocarlo.
