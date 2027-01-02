# Reevaluación post-#1310: agua y frío en pollos de engorde

**Corte:** 2027-01-01, 05:41 UTC.
**Base remota:** `origin/main` en `ee21c73c649142b54ac658d31abb0fb4b03914ab`.
**Dictamen:** no ejecutar enlace en este tramo. Ninguna de las dos parejas cumple los requisitos de extremos libres y destino sin referencias comerciales.

## Mapa actual de PR abiertas

Se volvió a consultar el listado paginado de PR abiertas y los archivos de cada PR: **402 PR abiertas, 5.030 rutas de archivo y cero errores de paginación/consulta**. La PR #1310 continúa abierta. La nueva #1311 también está abierta y toca `pollos-engorde.html`.

## Parejas revisadas

| Pareja fuente → destino | Enlace directo en la fuente | Solapes abiertos actuales | Referencias comerciales verificadas en el destino | Dictamen |
|---|---|---|---|---|
| `_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md` → `pollos-engorde.html` | No encontrado en `origin/main`. | Fuente: #923 y #925. Destino: #80, #805, #888, #923, #925, #968, #973, #980, #986, #1272, #1292, #1295 y #1311. | Sí: navegación «Afiliados» (línea 102), «Ebooks» (163), «Tienda» y «Material avícola en Amazon» (179–185), pie «Ebooks y tienda» y enlaces a productos/tienda (377–382), «Afiliados» y «Condiciones de afiliados» (404 y 410). | **Descartada por ahora:** solape en ambos extremos y destino no limpio de referencias comerciales. |
| `_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md` → `pollos-engorde.html` | No encontrado en `origin/main`. | Fuente: #923 y #925. Destino: #80, #805, #888, #923, #925, #968, #973, #980, #986, #1272, #1292, #1295 y #1311. | Las mismas referencias comerciales del destino indicadas en la fila anterior. Además, la fuente recomienda un producto de marca: «Termohigrómetro Govee H5075 con Bluetooth» (línea 46), lo que tampoco encaja con el criterio de este tramo. | **Descartada por ahora:** solape en ambos extremos, destino no limpio y referencia de producto de marca en la fuente. |

La ausencia de enlace directo se comprobó contra el contenido de ambas fuentes en la base remota; no elimina los bloqueos por PR abiertas ni la condición comercial del destino. No se editó HTML ni contenido editorial.

## Siguiente pareja candidata

La siguiente candidata de engorde que #1310 deja en el orden de revisión es:

`_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html`

A fecha de corte, la fuente no contiene enlace directo a ese destino, pero **ambos extremos siguen bloqueados**: fuente por #771, #876, #1025 y #1202; destino por #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. Por ello queda como siguiente candidata para reevaluar después de que esas PR se fusionen o cierren; no se propone ejecutarla ahora. La elegibilidad comercial del destino deberá comprobarse nuevamente al liberar los extremos.

## Evidencia y comprobaciones

- [Base remota `origin/main` en el SHA revisado](https://github.com/darmo1986/escuela-granja-rentable/tree/ee21c73c649142b54ac658d31abb0fb4b03914ab)
- [Orden de reevaluación de engorde en la PR #1310](https://github.com/darmo1986/escuela-granja-rentable/pull/1310)
- [Listado actual de PR abiertas](https://github.com/darmo1986/escuela-granja-rentable/pulls?q=is%3Aopen)
- Fuentes: [agua](https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md), [frío](https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md) y [destino `pollos-engorde.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/pollos-engorde.html).
- Solapes: [#923](https://github.com/darmo1986/escuela-granja-rentable/pull/923), [#925](https://github.com/darmo1986/escuela-granja-rentable/pull/925), [#1311](https://github.com/darmo1986/escuela-granja-rentable/pull/1311). Bloqueos de la siguiente candidata: [#771](https://github.com/darmo1986/escuela-granja-rentable/pull/771), [#876](https://github.com/darmo1986/escuela-granja-rentable/pull/876), [#1025](https://github.com/darmo1986/escuela-granja-rentable/pull/1025), [#1202](https://github.com/darmo1986/escuela-granja-rentable/pull/1202), [#80](https://github.com/darmo1986/escuela-granja-rentable/pull/80), [#888](https://github.com/darmo1986/escuela-granja-rentable/pull/888), [#948](https://github.com/darmo1986/escuela-granja-rentable/pull/948), [#966](https://github.com/darmo1986/escuela-granja-rentable/pull/966), [#980](https://github.com/darmo1986/escuela-granja-rentable/pull/980), [#1002](https://github.com/darmo1986/escuela-granja-rentable/pull/1002), [#1014](https://github.com/darmo1986/escuela-granja-rentable/pull/1014), [#1026](https://github.com/darmo1986/escuela-granja-rentable/pull/1026) y [#1118](https://github.com/darmo1986/escuela-granja-rentable/pull/1118).

**Alcance del cambio:** solo este informe documental; no se modifica ninguna página del sitio, sitemap ni otra PR.
