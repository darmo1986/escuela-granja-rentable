# Diagnóstico de afiliación y enlaces comerciales heredados

**Corte:** 28-12-2026, 01:38–01:43 UTC.
**Base inspeccionada:** `origin/main` en `eae7db1d32a52c2f5a6ad16cbea26e455ce34f7b`.
**Alcance de esta PR:** diagnóstico documental. No modifica páginas del sitio ni textos legales.

## Dictamen

El conflicto de afiliación sigue en `origin/main`. El aviso legal, privacidad y cookies afirman que Granja Rentable no participa en programas de afiliación. En cambio, condiciones de venta contempla enlaces que generan comisiones y la portada promociona enlaces de Amazon con comisión. Las páginas de afiliados aún contienen una lista de espera y condiciones de comisión.

Las rutas públicas `/afiliados.html`, `/afiliados-condiciones.html`, `/tienda/` y `/tienda/merchandising/` respondieron `404` en la comprobación HTTP. `origin/main` conserva las páginas HTML de afiliados y tienda, y conserva enlaces hacia esas rutas. `/ebooks/` respondió `200`.

No apliqué un parche parcial. Las páginas legales están solapadas por las PR abiertas #918 y #1027. La portada, las páginas de afiliación y de tienda también aparecen en otras PR abiertas. Además, retirar o mantener un programa de afiliación y sus condiciones requiere confirmar la decisión comercial/legal de Juan. La evidencia no determina cuál redacción debe reemplazar las afirmaciones actuales.

## Afirmaciones comprobadas en `origin/main`

| Archivo y líneas | Texto o función vigente | Resultado |
|---|---|---|
| `aviso-legal.html:152` | Dice que la web no vende equipamiento físico ni participa en programas de afiliados. | Contradice la sección de afiliados de condiciones de venta y la portada. |
| `privacidad.html:154` | Dice que ningún enlace de la web genera comisión por compras externas. | Contradice `condiciones-venta.html:162–163` y `index.html:327`. |
| `cookies.html:152` | Dice que la web ya no participa en programas de afiliación. | Contradice `condiciones-venta.html:162–163` y `index.html:327`. |
| `condiciones-venta.html:160–163` | Mantiene el encabezado «Enlaces externos y afiliados» y explica comisiones de Amazon. | Afirmación incompatible con aviso legal, privacidad y cookies. |
| `index.html:214–226` | Promociona merchandising de Fourthwall y contiene enlaces a fichas de productos. | Oferta comercial heredada; el enlace interno de merchandising devuelve `404`. |
| `index.html:244–249`, `305`, `320–327` | Promociona la tienda Amazon y afirma que los enlaces pueden generar comisión. | Afirmación comercial y de afiliación que contradice los textos legales citados; `/tienda/` devuelve `404`. |
| `afiliados.html:139–160` | Publica una lista de espera, un plan de comisiones y un formulario. | Contenido del programa conservado en `main`; la ruta pública devuelve `404`. |
| `afiliados-condiciones.html:138–150` | Publica un borrador de condiciones y fija una comisión de referencia. | Condiciones comerciales conservadas en `main`; la ruta pública devuelve `404`. |

La discrepancia antigua sobre el canal de pago de los ebooks ya no se confirma en este corte. `contacto.html:231` y `condiciones-venta.html:156` indican pago con tarjeta en Stripe. La ruta pública `/ebooks/` responde `200`. Amazon aparece en la portada como tienda y afiliación, no como forma de pago de esos ebooks.

## Rutas probadas en producción

Se hicieron solicitudes HTTP `GET` con redirecciones habilitadas. No hubo redirección en las rutas listadas.

| URL | Estado | Lectura |
|---|---:|---|
| `https://granjarentable.com/afiliados.html` | 404 | Ruta no disponible en producción. |
| `https://granjarentable.com/afiliados-condiciones.html` | 404 | Ruta no disponible en producción. |
| `https://granjarentable.com/tienda/` | 404 | Ruta no disponible en producción. |
| `https://granjarentable.com/tienda/merchandising/` | 404 | Ruta no disponible en producción. |
| `https://granjarentable.com/ebooks/` | 200 | Página disponible. |
| `https://granjarentable.com/aviso-legal.html`, `/condiciones-venta.html`, `/contacto.html`, `/privacidad.html`, `/cookies.html`, `/quienes-somos.html` | 200 cada una | Páginas legales y de contacto accesibles; el diagnóstico de afirmaciones anterior corresponde al contenido de `origin/main`, no se da por equivalente al HTML desplegado. |

## Solapes y coordinación de PR

La consulta paginada de GitHub devolvió 316 PR abiertas en el repositorio al hacer este corte. La lista incluye PR antiguas; se comprobaron los solapes por archivo, no se asumió que todas sigan siendo trabajo activo.

- **#918 — abierta, `DIRTY`:** toca `aviso-legal.html`, `condiciones-venta.html`, `contacto.html`, `cookies.html`, `premium.html`, `privacidad.html`, `quienes-somos.html` y `sitemap.xml`. Es el solape principal para resolver el texto legal.
- **#1027 — abierta, `DIRTY`:** toca `aviso-legal.html`, `condiciones-venta.html`, `cookies.html`, `privacidad.html` y `quienes-somos.html`, además de archivos de navegación y generación. Se superpone con #918 en las páginas legales.
- **#1146 — abierta, `CLEAN`:** solo añade su cierre documental. No la modifiqué.
- **#1148 — abierta, `DIRTY`:** solo toca `js/app.js`. No la modifiqué.
- **Otros solapes de archivos comerciales:** `index.html` aparece en varias PR abiertas, entre ellas #1129 y #1116; `afiliados.html` y `afiliados-condiciones.html` también aparecen en PR abiertas. `tienda/index.html` y `tienda/merchandising/index.html` tienen solapes propios. No se editó ninguno de esos archivos.

### Orden recomendado

1. **Juan define el estado real de afiliación y tienda.** Debe decidir si se retiraron todos los enlaces de afiliación, incluido Amazon, y si el programa de afiliados a ebooks quedó cancelado o solo pendiente. También debe confirmar si las tiendas físicas deben desaparecer del sitio. No se deben conservar dos versiones legales incompatibles.
2. **Resolver y revisar #918 primero**, después de esa decisión. Sus cambios de confianza y legales definen el texto que debe quedar en las páginas compartidas.
3. **Rebasar y resolver #1027 sobre el resultado de #918**, preservando migas y cambios del generador. #1027 ya figura `DIRTY`; no fusionarla con las páginas legales tomadas de una base antigua.
4. **Preparar una PR de retirada de enlaces/rutas comerciales** después de resolver los solapes de los archivos que toque. Debe cubrir las copias repetidas de navegación y las referencias de portada como un conjunto, no retirar un solo enlace mientras los demás siguen apuntando a `404`.
5. Revisar #1146 y #1148 por sus propios méritos. No son dependencias de esta decisión legal; #1148 requiere resolver sus solapes de `js/app.js` con #1002, #1016 y #1028, como ya indica esa PR.

## Decisiones pendientes de Juan

- Confirmar si la afirmación actual debe ser «no participamos en afiliados» para todos los enlaces o si Amazon sigue generando comisiones.
- Confirmar si se cancela la lista de espera y el programa de afiliados a ebooks. No publicar ni mantener como vigentes porcentajes, plazos, cookies o condiciones del borrador sin esa validación.
- Confirmar el destino de las tiendas Amazon y Fourthwall. Las rutas públicas probadas dan `404`, pero la portada de `origin/main` todavía las promociona.
- Aprobar la redacción legal final en las PR #918/#1027. Este documento no propone texto legal sustitutivo.

## Pruebas y límites de esta entrega

- `git show origin/main:<archivo>` confirmó las afirmaciones y enlaces citados.
- `gh pr view` confirmó estados y listas de archivos de #918, #1027, #1117, #1146 y #1148. La consulta paginada detectó los solapes adicionales indicados arriba.
- HTTP `GET` comprobó las seis rutas listadas en producción. No se usó Search Console ni se inició sesión en Google.
- `git diff --check` se ejecutará sobre el único documento de esta PR antes del commit.
- No se editaron archivos del sitio; por tanto, no aplica prueba visual o funcional de cambios.

## Pendiente para la verificación en vivo del 2–4 de enero de 2027

Después de la decisión de Juan y de las fusiones/rebases acordados, comprobar desde una sesión pública que las páginas desplegadas coinciden con `main`, que los enlaces de cabecera, portada y pie ya no conducen a destinos comerciales retirados ni a `404`, y que el aviso legal, privacidad, cookies y condiciones publican una posición coherente. La decisión de presentar AdSense entre el 5 y el 9 de enero corresponde a Juan; esta PR no envía la solicitud.
