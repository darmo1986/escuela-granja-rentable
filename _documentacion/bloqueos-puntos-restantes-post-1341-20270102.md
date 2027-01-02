# Reevaluación de bloqueos de #1341: puntos 3–10

**Corte:** 2 de enero de 2027, 03:35 UTC.
**Base comprobada:** `origin/main` y `refs/heads/main` coinciden en `2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9`.
**Resultado:** no se modifica el sitio. Ningún punto pendiente es ejecutable ahora como corrección mecánica, segura y libre de solape. Se propone una sola oportunidad futura de enlazado interno, condicionada a resolver sus bloqueos; no se ejecuta.

## Revalidación

Se volvió a consultar la lista completa y paginada de PR abiertas y los archivos de cada PR. El corte contiene **432 PR abiertas, 5.547 registros de archivos modificados y 2.118 rutas únicas**. Frente al mapa de 428 PR usado para #1340, se incorporaron al recálculo #1339, #1340, #1341 y #1342; no había IDs del mapa anterior que hubieran dejado de estar abiertos. La PR #1341 continúa **OPEN, sin fusionar**. El mapa incluye de forma expresa sus propios archivos y los de #1342.

La rama de este informe parte del SHA de `origin/main`. Solo se añadirá este documento. El cambio local preexistente en `_articulos/2026-12-16-codorniz-japonesa-comparar-tandas-incubacion.md` se conserva y no se incluirá en el commit.

## Reevaluación en el orden de #1341

| Punto | Elemento pendiente | Revalidación frente al main y al mapa actual | Dictamen |
|---:|---|---|---|
| 3 | `afiliados.html` y páginas legales asociadas | Los conflictos comerciales entre la página de afiliación y los textos legales siguen requiriendo confirmar la actividad real (programa, Amazon, ebooks, formularios y comisiones). Además, todos los archivos enumerados abajo están en PR abiertas. | **Bloqueado:** decisión editorial/comercial más solapes; no hay corrección mecánica autónoma. |
| 4 | `cookies.html`, `privacidad.html`, `condiciones-venta.html` | Su contenido depende de qué pagos, servicios y mediciones estén realmente activos; los tres archivos tienen solapes. Cambiar cláusulas sin esos hechos sería redactar/inferir texto legal. | **Bloqueado:** decisión y validación legal/editorial, más solapes. |
| 5 | `sitemap.xml` y fechas `lastmod` | El archivo sigue pisado por 44 PR abiertas. Persiste la necesidad de localizar el origen de las URL públicas extra y de aprobar un criterio de fecha; la PR #1155 es inventario, no parche. | **Bloqueado:** solape masivo y criterio/fuente pendientes. No se edita sitemap. |
| 6 | Nueve referencias a fragmentos inexistentes en seis fuentes HTML | Cada fuente de los ocho pares enumerados abajo está directamente afectada por PR abierta. En seis de los nueve enlaces el destino también está afectado; las tres referencias a `nidos-gallinas-ponedoras.html` apuntan a un destino libre, pero sus fuentes no. | **Bloqueado:** ningún `href` se puede corregir sin solape en la fuente. |
| 7 | Encabezados repetidos en `pollos/hubbard-efficiency-plus.html` | El archivo continúa solapado; #1342 se añadió al mapa desde el corte de #1341. Además, decidir qué bloque consolidar/eliminar requiere lectura editorial, no un cambio puramente mecánico. | **Bloqueado:** solape y decisión editorial. |
| 8 | Inicialización de búsqueda global | `blog/index.html` y `js/blog-buscar.js` están en PR abiertas. #1148 sigue `CLOSED` y sin fusionar; su arreglo no está en `main`. | **Bloqueado:** ambos extremos del cambio están solapados. |
| 9 | Preferencias de cookies en `js/app.js` | `js/app.js` sigue en 19 PR abiertas; #1148 continúa cerrada sin merge. El gestor y las categorías de consentimiento tampoco se pueden decidir por inferencia. | **Bloqueado:** solape y definición técnica/legal pendiente. |
| 10 | Metadatos fuera del inventario granular | La base y el hallazgo de #1341 no aportan una lista validada URL por URL con el valor correcto para cada página. Sin clasificación entre indexables, alias y `noindex`, los conteos agregados no autorizan una edición puntual. | **Bloqueado:** falta inventario granular y clasificación, no hay parche mecánico identificable. |

### Detalle verificable de los bloqueos

**Punto 3 — afiliación y textos asociados.** Solapes actuales: `afiliados.html` — #66, #30, #29, #28, #27, #25, #24, #23, #22, #8; `aviso-legal.html` — #1256, #1027, #923, #918, #66, #30, #29, #28, #27, #25, #24, #23, #22, #17, #8, #1; `condiciones-venta.html` — #1256, #1027, #923, #918, #144, #122, #66, #34; `privacidad.html` — #1256, #1027, #923, #918, #260, #254, #144, #122, #66, #30, #29, #28, #27, #25, #24, #23, #22, #21, #17, #8, #1. La prioridad sigue siendo obtener una decisión factual de jefe maestro sobre mantener, suspender o retirar afiliación; no se cambia la descripción legal.

**Punto 4 — cookies, privacidad y condiciones de venta.** `cookies.html` está tocado por #1256, #1125, #1027, #923, #918, #144, #66, #30, #29, #28, #27, #25, #24, #23, #22, #17, #8, #1. Los solapes de `privacidad.html` y `condiciones-venta.html` son los indicados para el punto 3. Para cualquier modificación hace falta confirmar qué actividades, pagos y mediciones existen realmente y aprobar el texto con quien corresponda; este informe no redacta cláusulas legales.

**Punto 5 — sitemap.** Continúan sin `lastmod` en `main` las siete entradas identificadas por #1341: `normativa-avicola/index.html`, `zona-academica-avicola/`, `datos-del-lote/`, `material-profesional/alimentacion-automatica.html`, `blog/comprar-huevos-fertiles-envio.html`, `blog/cuantos-nidales-para-gallinas.html` y `noticias/`. `sitemap.xml` tiene solape con #1326, #1287, #1182, #1141, #1118, #1099, #1020, #921, #918, #917, #900, #878, #851, #848, #847, #846, #844, #836, #834, #826, #821, #804, #803, #802, #680, #653, #638, #580, #532, #291, #274, #257, #163, #155, #145, #80, #66, #30, #28, #24, #22, #21, #8 y #1. #918 y #1020 constan `CONFLICTING`. Las discrepancias del sitemap público y los `lastmod` descritos en #1155 siguen siendo un diagnóstico: no se corrige una fecha ni se elimina una URL sin fuente de publicación y criterio aprobados.

**Punto 6 — referencias a fragmentos.** La fuente está solapada en cada caso:

| Fuente → destino y fragmento | Solape de la fuente | Estado del destino |
|---|---|---|
| `blog/cuantos-nidales-para-gallinas.html` → `nidos-gallinas-ponedoras.html#apartado-como-saber-si-el-cambio-ayudo` | #1338, #1315, #1285, #1280, #1256, #1159, #1122, #923, #826, #809, #603 | Destino sin PR que lo toque; fuente bloqueada. |
| `criaderos.html` → `blog/cuarentena-gallinas-nuevas.html#apartado-que-pedirle-al-criadero` | #1320, #1270, #1256, #1252, #1217, #1215, #1211, #1207, #1193, #1142, #1129, #1126, #1036, #1027, #970, #966, #961, #927, #923, #888, #816, #810, #679, #603, #573, #517, #136, #133 | `blog/cuarentena-gallinas-nuevas.html`: #1003, #67, #66, #30. |
| `enfermedades/acaro-rojo.html` → `blog/acaros-piojos-cama-humeda.html#apartado-ejemplo-de-una-anotacion-util` | #1338, #1327, #1322, #1288, #1216, #1182, #1118, #980, #957, #923, #638, #580, #66, #30, #29, #28, #27, #25, #24, #23, #22 | Destino: #67, #66, #30. |
| `enfermedades/coccidiosis.html` → `blog/coccidiosis-pollitos.html#apartado-que-observar-en-la-cama` | #1338, #1327, #1322, #1288, #1216, #1118, #980, #957, #923, #638, #580, #66, #30, #29, #28, #27, #25, #24, #23, #22 | Destino: #1023, #67, #66, #30. |
| `enfermedades/coccidiosis.html` → `blog/registros-granja-avicola.html#apartado-que-anotar-en-cada-ronda` | Los mismos del renglón anterior. | Destino: #67, #66. |
| `enfermedades/coriza.html` → `blog/cuarentena-gallinas-nuevas.html#apartado-que-pedirle-al-criadero` | #1338, #1327, #1288, #1216, #1115, #980, #957, #923, #638, #580, #66, #30, #29, #28, #27, #25, #24, #23, #22 | Destino: #1003, #67, #66, #30. |
| `enfermedades/coriza.html` → `blog/bioseguridad-10-puntos-granja.html#apartado-diez-preguntas-para-recorrer-la-granja` | Los mismos del renglón anterior. | Destino: #1218, #841, #530, #67, #66, #30. |
| `razas/canela-preta.html` → dos referencias a `blog/nidos-gallinas-ponedoras.html#apartado-como-saber-si-el-cambio-ayudo` | #1330, #1322, #1217, #1182, #1159, #1122, #1118, #980, #975, #923, #826, #809 | Destino sin PR que lo toque; fuente bloqueada. |

No se añade un encabezado ni se edita ninguna de estas páginas; primero debe liberarse cada fuente y volver a comprobarse el fragmento real del destino.

**Punto 7 — ficha Hubbard.** `pollos/hubbard-efficiency-plus.html` está tocado por #1342, #1330, #1118, #1026, #1014, #1002, #980, #966, #925, #923, #888 y #80. Las repeticiones documentadas son «Producción orientativa del lote», «Ventajas» y «Desventajas». Hace falta decidir editorialmente qué sección es redundante antes de suprimir o consolidar contenido.

**Punto 8 — búsqueda.** `blog/index.html` está tocado por #1099, #530, #157, #66, #30, #28 y #24; `js/blog-buscar.js`, por #970, #133 y #123. La consulta de prueba de #1341 no puede considerarse reparada en `main`: #1148 está `CLOSED`, `mergedAt: null`. No se toca el formulario, la página ni el script.

**Punto 9 — preferencias.** `js/app.js` está tocado por #1028, #1016, #1002, #966, #871, #868, #867, #858, #845, #155, #144, #27, #25, #23, #22, #17, #9 y #8. La reparación propuesta en #1148 no llegó a `main`. Además del solape, la solución depende de definir gestor/categorías y de aprobar el texto mínimo; no se inventa una interfaz ni una descripción legal.

**Punto 10 — metadatos.** El SHA remoto coincide con la base examinada por #1341, por lo que no hay cambios en `main` que conviertan los recuentos agregados en una lista URL a URL. La conclusión de #1341 permanece: antes de corregir hay que identificar cada URL, clasificar indexables frente a alias/productos/auxiliares/noindex y cotejar el estado servido. No se selecciona un archivo aislado a partir de un porcentaje o un recuento.

## Propuesta única para el siguiente paso del bloque (b), no ejecutada

Reevaluar, cuando se resuelvan las condiciones de abajo, un enlace contextual desde `_articulos/2026-12-16-consumo-agua-pollos-contador-fugas.md` hacia la sección `#agua` de `/calculadoras.html`, con ancla descriptiva propuesta **«calculadora de agua para aves»**. El artículo explica cómo contrastar lecturas de contadores de agua en pollos de engorde; la página destino contiene una herramienta titulada «Agua que beben al día». El enlace de destino no existe ya en la fuente. La pareja no aparece en las auditorías excluidas (#1265, #1267, #1298, #1331, #1333, #1334, #1336) ni repite los pares ejecutados en #1300, #1304 o #1306.

**No es una autorización ni una candidata ejecutable hoy:** la fuente no está tocada por PR abierta, pero `calculadoras.html` sí está solapada con #1328, #1323, #1307, #1282, #1258, #1256, #1253, #1218, #1030, #1027, #923, #917, #515, #260, #254, #66, #30, #29, #28, #27, #25, #24, #23, #22 y #8. Además, el estado actual de esa página contiene referencias comerciales heredadas (entre ellas banners/textos de afiliación, Amazon y ebooks). Por tanto, no se debe enlazar ahí hasta que jefe maestro resuelva esos solapes y apruebe la limpieza/estado del destino; después hay que revalidar ambos extremos y su contexto en el `main` vigente. Esta propuesta se limita a mantener una oportunidad concreta para una pasada futura, no sugiere mantener ni promocionar contenido comercial.

## Conclusión

Los puntos 3–10 quedan bloqueados por los motivos específicos indicados; no se editó ningún HTML, `js/app.js` ni `sitemap.xml`. La única oportunidad propuesta para el bloque (b) queda sin ejecutar y condicionada a la liberación y limpieza del destino. La PR #1341 y las demás PR abiertas no se modifican ni fusionan. La revisión y fusión corresponden a jefe maestro.

### Referencias

- [PR #1341 — bloqueos de correcciones pendientes tras #1340](https://github.com/darmo1986/escuela-granja-rentable/pull/1341).
- [PR #1148 — búsqueda y preferencias de cookies, cerrada sin fusionar](https://github.com/darmo1986/escuela-granja-rentable/pull/1148).
- [PR #1151 — diagnóstico de afiliación y enlaces comerciales](https://github.com/darmo1986/escuela-granja-rentable/pull/1151).
- [PR #1155 — inventario de sitemap y `lastmod`](https://github.com/darmo1986/escuela-granja-rentable/pull/1155).
