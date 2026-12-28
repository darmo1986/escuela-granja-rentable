# Seguimiento documental de P1 del cierre #1146

**Corte:** 2026-12-28 02:41 UTC
**Base examinada:** `origin/main` = `eae7db1d32a52c2f5a6ad16cbea26e455ce34f7b`
**Alcance:** diagnóstico de los cuatro P1 solicitados en #1146. Este cambio añade solo este informe; no modifica HTML, sitemap, metadatos, textos legales ni ninguna PR abierta.

## Resumen de dictámenes

| P1 | Dictamen al corte | Resultado breve |
|---|---|---|
| Canonical de `criaderos.html` | **Aprobado en `main` y en vivo** | La etiqueta autorreferenciada correcta ya está en el código y la respuesta pública. No requiere parche nuevo. |
| `/zona-academica/` | **Suspenso; corrección bloqueada por solapes** | Sigue en HTTP 404. Existe `/zona-academica-avicola/` con archivo, sitemap y canonical propios; las cuatro páginas que enlazan la ruta 404 están en PR abiertas. |
| Diez destinos locales que el corte #1119 no resolvió | **Suspenso; sin reparación segura en este tramo** | Cuatro son páginas educativas publicadas (200) pero sin fuente en `main`; una es la ruta académica 404; cinco son rutas comerciales 404. Las causas y límites se detallan abajo. |
| Siete páginas públicas sin archivo fuente en `main` | **Suspenso de reproducibilidad** | Las siete dan HTTP 200, pero no están en el árbol ni en el sitemap de `main`, y no hay PR abierta que añada esos siete archivos. Falta identificar la fuente reproducible de publicación. |

## 1. Canonical de Criaderos

`origin/main:criaderos.html` contiene `<link rel="canonical" href="https://granjarentable.com/criaderos.html">`. La URL pública `/criaderos.html` respondió **200** y devolvió la misma canonical autorreferenciada al consultar el HTML. El hallazgo histórico de ausencia de canonical queda resuelto en la base actual; no añado otra etiqueta ni cambio el archivo.

**Solape:** hay PR abiertas que tocan `criaderos.html`, entre ellas #1152, #1142, #1129, #1126, #1027, #927 y otras (inventario consultado por archivo el 28-12). No se modifica el archivo. La etiqueta ya presente no sustituye la revisión de las propuestas abiertas ni certifica que sus cambios sean correctos.

## 2. Diagnóstico de `/zona-academica/`

La ruta `/zona-academica/` respondió **404** y no devolvió canonical. En `origin/main` sí existe `zona-academica-avicola/index.html`; `/zona-academica-avicola/` respondió **200**, tiene canonical autorreferenciada y figura en `sitemap.xml`. Es una alternativa real existente, no una página que haya que inventar. La evidencia no prueba que la sustitución de ruta sea editorialmente aceptada ni autoriza a crear redirección.

La ruta 404 aparece en cuatro archivos de `main`: `index.html`, `razas/leghorn.html`, `pollos/sasso.html` y `lecciones/l01.html`. Los cuatro tienen PR abiertas que solapan con el archivo correspondiente: `index.html` (entre ellas #1129 y #1116); `razas/leghorn.html` (#980, #975, #957, #900, #880); `pollos/sasso.html` (#1147, #1118, #1026, #980, #888); `lecciones/l01.html` (#1123, #1035, #1027, #1002, #957, #923, entre otras). Por ese solape no cambié los enlaces ni el destino.

**Pendiente seguro:** cuando se resuelvan esas PR, elegir con el responsable si se actualizan los cuatro enlaces a `/zona-academica-avicola/`, se redirige la ruta antigua o se retiran los enlaces. No crear contenido ni redirecciones sin esa decisión, y comprobar luego el resultado público.

## 3. Diagnóstico individual de las diez referencias locales de #1119

El texto de #1119 no presenta una tabla de diez filas. El conjunto de diez destinos se puede cotejar con sus citas: cuatro páginas públicas de sus refs. [36]–[39], la ruta académica de la ref. [29] y las cinco rutas comerciales de las refs. [9]–[13]. La tabla explicita ese mapeo para no confundir destinos distintos. Los estados HTTP siguientes se volvieron a comprobar en esta pasada; los archivos se cotejaron contra el `origin/main` indicado arriba.

| # | Destino | HTTP actual | ¿Archivo en `main` / sitemap? | Diagnóstico y acción segura |
|---:|---|---|---|---|
| 1 | [`/blog/gallina-clueca-quitar-cluequez.html`](https://granjarentable.com/blog/gallina-clueca-quitar-cluequez.html) | 200 | No / no | Pública, pero sin fuente reproducible en `main`. Se enlaza desde `guias.html` e `index.html`; ambas rutas origen están cubiertas por PR abiertas. No sustituirla ni retirar el enlace mientras se desconoce la fuente de despliegue. |
| 2 | [`/blog/ventilacion-amoniaco-gallinero.html`](https://granjarentable.com/blog/ventilacion-amoniaco-gallinero.html) | 200 | No / no | Pública, sin archivo fuente. Sus enlaces aparecen en `guias.html`, `material-profesional/alimentacion-automatica.html` y `medir/ventilacion-avicola.html`; esos archivos tienen PR abiertas (#1140/#1126/#923; #1125/#1016/#980/#923; #1036/#1019/#977/#923, respectivamente, entre otras). No tocar. |
| 3 | [`/noticias/ayudas-salmonela-andalucia.html`](https://granjarentable.com/noticias/ayudas-salmonela-andalucia.html) | 200 | No / no | Pública, sin archivo fuente. El enlace está en `normativa-avicola/index.html`, que se solapa con PR abiertas como #1125, #1027 y #888. No inventar o reconstruir la noticia. |
| 4 | [`/blog/patos-costes-margen-engorde-carne-desplumado.html`](https://granjarentable.com/blog/patos-costes-margen-engorde-carne-desplumado.html) | 200 | No / no | Pública, sin archivo fuente. Se enlaza desde `index.html`, que tiene varias PR abiertas. No cambiar el enlace por una página supuestamente equivalente. |
| 5 | [`/zona-academica/`](https://granjarentable.com/zona-academica/) | 404 | No / no | Existe la alternativa `/zona-academica-avicola/` (200 y en sitemap), pero los cuatro archivos origen están solapados por PR abiertas; véase §2. |
| 6 | [`/afiliados.html`](https://granjarentable.com/afiliados.html) | 404 | No / no | Ruta heredada comercial inactiva. Su retirada o sustitución afecta a la contradicción de afiliación que #1151 dejó expresamente pendiente de decisión de Juan; no cambiar etiquetas, enlaces globales ni texto legal desde este tramo. |
| 7 | [`/afiliados-condiciones.html`](https://granjarentable.com/afiliados-condiciones.html) | 404 | No / no | Ruta heredada comercial inactiva; mismo bloqueo de decisión que la fila 6. Las PR abiertas #918 y #1027 además solapan en páginas legales y generadores relacionados. |
| 8 | [`/tienda/`](https://granjarentable.com/tienda/) | 404 | No / no | Ruta de tienda heredada; no reactivarla ni añadir otra referencia comercial. La limpieza global debe seguir la decisión pendiente de Juan y coordinarse con los cambios legales/generadores abiertos; no se hizo aquí. |
| 9 | [`/tienda/merchandising/`](https://granjarentable.com/tienda/merchandising/) | 404 | No / no | Ruta heredada de merchandising, con HTTP 404. No reemplazarla por otra oferta ni editar los enlaces afectados mientras sigue pendiente el criterio global de afiliación/tienda. |
| 10 | [`/tienda/p/comedero-de-pedal-grandpa-s-feeders-20-lb-antirratas/`](https://granjarentable.com/tienda/p/comedero-de-pedal-grandpa-s-feeders-20-lb-antirratas/) | 404 | No / no | Ficha de producto heredada, inactiva. Eliminarla/sustituirla en numerosos enlaces sería una limpieza editorial global y requiere la decisión ya documentada en #1151; no se creó ningún enlace nuevo. |

Las filas 6–10 son simultáneamente fallos de navegación y parte del riesgo de confianza/comercial pendiente. Esta entrega no cambia esa política: la instrucción previa de no parchear la contradicción sin la decisión de Juan sigue vigente. La situación se documentó en #1151 y no se reabrió aquí.

## 4. Siete páginas públicas sin fuente reproducible en `main`

Las siete URLs de la lista del cierre #1146 respondieron **200** en la comprobación HTTP de esta pasada. Ninguna tiene archivo correspondiente en `origin/main`, entrada en el sitemap de ese `main` ni PR abierta que añada su ruta exacta. Los primeros cuatro destinos coinciden con las filas 1–4 de la tabla anterior; las últimas tres se citan aquí para cerrar expresamente el inventario de siete.

| Página pública | HTTP | Archivo en `main` | En `sitemap.xml` de `main` | PR abierta que añada el archivo | Fuente que falta verificar |
|---|---:|---|---|---|---|
| [`blog/patos-vs-gallinas-ponedoras-comparativa-real.html`](https://granjarentable.com/blog/patos-vs-gallinas-ponedoras-comparativa-real.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |
| [`blog/patos-errores-comunes-agua-pienso-cama.html`](https://granjarentable.com/blog/patos-errores-comunes-agua-pienso-cama.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |
| [`blog/patos-costes-margen-venta-huevos-pato.html`](https://granjarentable.com/blog/patos-costes-margen-venta-huevos-pato.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |
| [`blog/gallina-clueca-quitar-cluequez.html`](https://granjarentable.com/blog/gallina-clueca-quitar-cluequez.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |
| [`blog/ventilacion-amoniaco-gallinero.html`](https://granjarentable.com/blog/ventilacion-amoniaco-gallinero.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |
| [`blog/patos-costes-margen-engorde-carne-desplumado.html`](https://granjarentable.com/blog/patos-costes-margen-engorde-carne-desplumado.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |
| [`noticias/ayudas-salmonela-andalucia.html`](https://granjarentable.com/noticias/ayudas-salmonela-andalucia.html) | 200 | No | No | No | Archivo/build fuente que produce la página pública. |

**No se interpretó HTTP 200 como prueba de que exista una fuente editorial o una compilación reproducible.** No se copiaron contenidos del sitio servido ni se inventó una fuente. El siguiente paso es identificar la fuente de publicación (repositorio/artefacto/generador autorizado) y reconciliarla con `main`; luego validar metadatos, sitemap y enlaces. Hasta entonces estas rutas no son arreglables de forma fiable desde este repositorio.

## Causa común, alcance y siguientes pasos

- **Diferencia publicación–repositorio:** siete rutas responden 200 fuera del árbol de `main`; la procedencia exacta no se identificó en la evidencia revisada. No se añade contenido al repo a ciegas.
- **Destino académico obsoleto:** el slug enlazado devuelve 404 aunque hay un centro académico alternativo, accesible y canonicalizado. La modificación de cada fuente está bloqueada por solapes de PR.
- **Rutas comerciales inactivas y política no cerrada:** cinco destinos devuelven 404; cualquier limpieza global debe respetar la decisión de Juan sobre afiliación/Amazon/ebooks y coordinarse con #918/#1027 y PR que afecten las páginas origen. No se añadió ni reactivó contenido comercial.
- **Canonicals:** Criaderos ya está arreglado en el `main` actual; las PR que tocan el archivo necesitan revisión sin sobrescribir esa etiqueta correcta.

Al despejar solapes y decisiones: (1) fijar/confirmar fuente de verdad; (2) resolver un destino para la zona académica y actualizar los cuatro enlaces; (3) definir la limpieza de los cinco destinos comerciales conforme a la decisión de Juan; (4) reconstruir/verificar las siete páginas solo desde fuente verificable; (5) repetir rastreo de enlaces y estado público sobre el `main` fusionado. No se usó Search Console ni se solicitó acceso a Google. No se envió solicitud de AdSense.

## Evidencia y validaciones

- PR #1146, cierre y tabla P1: <https://github.com/darmo1986/escuela-granja-rentable/pull/1146>.
- PR #1119, conteo de diez referencias, citas de los cuatro destinos públicos y cinco rutas comerciales: <https://github.com/darmo1986/escuela-granja-rentable/pull/1119>.
- Main fijado a `eae7db1d32a52c2f5a6ad16cbea26e455ce34f7b`; comprobación de existencia de archivos/URLs en `sitemap.xml`; consulta de archivos de las PR abiertas para establecer solapes.
- HTTP directo con seguimiento de redirecciones: siete URLs públicas, `/zona-academica/`, cinco rutas comerciales, `/criaderos.html` y `/zona-academica-avicola/`. Las tablas reflejan estados y URL final observados.
- El cambio propuesto es documental; no se cambió código ni contenido editorial.
- `git diff --check` sobre el archivo añadido (tras `git add`): limpio.
