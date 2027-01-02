# Consolidación post-#1309 del bloque B

**Dictamen:** no se ejecuta la propuesta condicionada de la #1309. Su fuente y destino están libres de solapes, pero `blog/codornices-limpieza-cama.html` conserva cuatro enlaces a productos de tienda, un banner de ebooks y enlaces de afiliados/tienda. No cumple la regla de excluir destinos comerciales. [1] [2]

## Corte actual

`origin/main` sigue en `ee21c73c649142b54ac658d31abb0fb4b03914ab`. El mapa completo y paginado consultado el 1 de enero de 2027 a las 04:36 UTC contiene 400 PR abiertas y 5.019 rutas de archivo, sin errores de paginación. Las PR #1265, #1267, #1298, #1300, #1302, #1304, #1306 y #1309 siguen abiertas y sin fusionar. [3]

## Enlaces preparados en PR abiertas

En las tres filas siguientes, el ancla y enlace aparecen como una adición en el diff de la PR indicada. Ninguno está en `main` mientras la PR siga abierta sin fusionar. [4] [5] [6]

| PR | Fuente | Destino | Ancla/contexto añadido | Estado al corte |
|---|---|---|---|---|
| #1300 | `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md` | `blog/cuidados-codornices.html` | «grupo de puesta» | Abierta, sin fusionar; no duplicar. |
| #1304 | `_articulos/2026-12-16-codorniz-japonesa-comparar-tandas-incubacion.md` | `blog/huevos-fertiles-guardar-antes-incubar.html` | «días almacenados» | Abierta, sin fusionar; no duplicar. |
| #1306 | `_articulos/2026-12-21-incubadora-casera-como-hacerla-y-que-funcione.md` | `blog/volteo-huevos-incubadora.html` | «volteo» | Abierta, sin fusionar; no duplicar. |

## Pares bloqueados o descartados

Los números en la columna de solapes son PR abiertas que incluyen el archivo fuente o el destino, según el mapa actual, salvo donde se indica expresamente que el motivo es un enlace ya existente o una referencia comercial. Las PR citadas en las auditorías anteriores siguen abiertas al corte. [3] [7] [8] [9] [10]

| Auditoría | Fuente → destino | Motivo comprobado al corte |
|---|---|---|
| #1265 | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html` | Fuente libre y sin enlace directo; destino bloqueado por #24, #28, #30, #66 y #67. Sigue siendo la primera candidata de ponedoras cuando se libere el destino. |
| #1265 | `_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md` y `_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md` → `pollos-engorde.html` | Cada fuente está bloqueada por #923 y #925. El destino está bloqueado por #80, #805, #888, #923, #925, #968, #973, #980, #986, #1272, #1292 y #1295. |
| #1265 | `_articulos/2026-11-27-peso-pollos-engorde-seguimiento.md` → `pollos-engorde.html` | Ya enlaza a `pollos-engorde.html`; no duplicar. La fuente también está en #899, #1025 y #1217, y el destino conserva sus solapes anteriores. |
| #1265 | `_articulos/2026-11-09-criar-codornices-desde-cero.md` → `blog/criar-codornices-desde-cero.html` | Fuente bloqueada por #66, #287 y #805; destino por #66 y #67. |
| #1265 | `_articulos/2026-12-07-huevos-codorniz-recoger-limpiar-conservar.md` → `blog/criar-codornices-desde-cero.html` | Fuente bloqueada por #529, #574, #696, #923 y #925; destino por #66 y #67. |
| #1267 | 73 páginas bajo `razas/` y `pollos/` | La auditoría encontró las 73 rutas tocadas por PR abiertas. No había pareja libre entre fichas y guías. No tratar como ficha de raza una página que el repositorio no publica. |
| #1267 | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html` | Fuente bloqueada por #771, #876, #1025 y #1202. Destino bloqueado por #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. |
| #1298 | `_articulos/2026-12-21-codornices-huevos-cascara-blanda-calcio-vitamina-d.md` → `blog/codornices-ponedoras-cuidados.html` | Fuente en #888 y destino en #870; bloqueada en ambos extremos. |
| #1298 / #1302 | `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md` → `blog/cuidados-codornices.html` | La propuesta de #1298 pasó a la #1300. La fuente está en #1300; no crear una segunda edición ni duplicar el enlace. |
| #1302 | `_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md` y `_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md` → `pollos-engorde.html` | Fuentes en #923 y #925; destino en #80, #805, #888, #923, #925, #968, #973, #980, #986, #1272, #1292 y #1295. |
| #1302 | `_articulos/2026-11-27-peso-pollos-engorde-seguimiento.md` → `pollos-engorde.html` | El enlace ya existe en `main`; fuente en #899, #1025 y #1217. No duplicar. |
| #1302 | Fuentes y destinos de fichas de `razas/` y `pollos/` | Las 73 fichas auditadas tenían solape abierto; el artículo de Cobb conserva los bloqueos enumerados arriba. |
| #1302 | `_articulos/2026-11-09-criar-codornices-desde-cero.md` y `_articulos/2026-12-07-huevos-codorniz-recoger-limpiar-conservar.md` → `blog/criar-codornices-desde-cero.html` | Solapes de fuente y destino indicados en las dos filas de #1265; no hay extremo libre. |
| #1309 | `_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md` → `blog/codornices-limpieza-cama.html` | Ambos extremos sin PR abierta, pero el destino contiene cuatro productos de tienda, un banner de ebooks y navegación de afiliados/tienda. Descartado hasta que el destino deje de ser comercial. |
| #1309 | La misma fuente → `blog/codornices-senales-enfermedad.html` | Destino en #874 y dos enlaces a productos en el cuerpo; no elegible por solape y regla no comercial. |
| #1309 | `_articulos/2026-12-21-cuanto-cuesta-montar-granja-gallinas.md` → `blog/gastos-gallinero-registro-simple.html` | Ambos extremos libres y sin enlace directo, pero el destino incluye tres enlaces a productos de tienda; no elegible. |
| #1309 | `_articulos/2026-11-24-volteo-huevos-incubadora.md` → `blog/limpiar-desinfectar-incubadora-tandas.html` | Fuente en #899 y mención de incubadora de marca en la fuente; no elegible en este tramo. |
| #1309 | `_articulos/2026-11-25-huevos-fertiles-guardar-antes-incubar.md` → `blog/limpiar-desinfectar-incubadora-tandas.html` | Fuente en #876 y #973, con mención de incubadora de marca; no elegible en este tramo. |

## Orden de ejecución cuando se liberen las rutas

1. **Ponedoras:** reevaluar primero `juntar-pollitas` → `blog/gallinas-ponedoras.html` tras resolver #24, #28, #30, #66 y #67. Comprobar de nuevo ambos extremos y que la fuente siga sin enlace.
2. **Engorde:** tras liberar los extremos, reevaluar primero los artículos de agua y manejo del frío hacia `pollos-engorde.html`, resolviendo los bloqueos de fuente y destino enumerados arriba. Omitir el artículo de seguimiento del peso porque ya enlaza al pilar. Después, revisar la fuente de líneas Cobb hacia `pollos/cobb-500.html` cuando se resuelvan las PR que la tocan.
3. **Codornices:** reevaluar solo cuando cada extremo concreto esté libre. No repetir la propuesta de puesta por hembra-día mientras #1300 siga abierta. La candidata respiratoria → limpieza queda diferida hasta que el destino esté sin tienda/afiliados y el mapa confirme ambos extremos libres.

Antes de cada cambio, actualizar `origin/main`, regenerar el mapa completo de PR abiertas y comprobar presencia del enlace directo y el contexto. Cada ejecución será un enlace en un archivo, en su propia rama y PR.

## Pendiente para cerrar el bloque B

Revisar y fusionar o cerrar las PR abiertas #1300, #1304 y #1306; validar después sus tres enlaces en `main` y volver a contrastar las rutas afectadas contra el mapa de PR abiertas. Resolver por separado los solapes de ponedoras y engorde antes de ejecutar las candidatas de mayor prioridad. La propuesta de codornices de la #1309 solo podrá reconsiderarse si se retiran primero del destino los elementos comerciales; este informe no propone ni aplica esa limpieza.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/blog/codornices-limpieza-cama.html "Destino propuesto por la PR #1309, incluidos sus enlaces de tienda y navegación"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/1309/files "Exploración y propuesta condicionada de la PR #1309"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pulls "Mapa de pull requests del repositorio"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/1300/files "Diff de la PR #1300"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/1304/files "Diff de la PR #1304"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/1306/files "Diff de la PR #1306"
[7]: https://github.com/darmo1986/escuela-granja-rentable/pull/1265/files "Auditoría de enlaces de hubs de especie, PR #1265"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/1267/files "Auditoría de enlaces a fichas de razas, PR #1267"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/1298/files "Auditoría de bloqueos tras la PR #1284"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/1302/files "Reevaluación de bloqueos del bloque B, PR #1302"
