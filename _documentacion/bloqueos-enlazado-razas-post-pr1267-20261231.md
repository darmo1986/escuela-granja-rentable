# Bloqueos de enlazado tras la PR #1267

**Fecha de comprobación:** 31 de diciembre de 2026, 02:37 UTC.
**Dictamen:** las dos candidatas priorizadas siguen bloqueadas por solapes. En este tramo no se modifica ninguna página del sitio; se entrega solo este informe.

## Base y alcance de la comprobación

La referencia remota `origin/main` se comprobó con `git ls-remote` y coincide con el commit [`8e9b27a71834fe1d1d0e6bca893299905bd4e315`](https://github.com/darmo1986/escuela-granja-rentable/commit/8e9b27a71834fe1d1d0e6bca893299905bd4e315). La lista actual contiene 361 PR abiertas. Se cotejaron los archivos de todas ellas; el inventario de rutas no tuvo errores. La lista se refrescó justo antes de preparar este documento y no cambió respecto del escaneo de archivos.

Las PR [#1262](https://github.com/darmo1986/escuela-granja-rentable/pull/1262), [#1264](https://github.com/darmo1986/escuela-granja-rentable/pull/1264), [#1265](https://github.com/darmo1986/escuela-granja-rentable/pull/1265), [#1267](https://github.com/darmo1986/escuela-granja-rentable/pull/1267) y [#1268](https://github.com/darmo1986/escuela-granja-rentable/pull/1268) constan abiertas y sin fusionar. La #1268 no toca los cuatro archivos de las candidatas.

## Estado de las dos candidatas

| Orden | Fuente y destino en `main` | Estado del enlace y del contexto | PR abiertas que tocan los extremos | Dictamen |
|---|---|---|---|---|
| 1. Ponedoras | [`_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md) → [`blog/gallinas-ponedoras.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/gallinas-ponedoras.html) | La fuente no contiene un enlace a ese destino. El texto trata de integrar pollitas con gallinas adultas y ofrece un contexto adecuado para el enlace. | Fuente: ninguna. Destino: [#24](https://github.com/darmo1986/escuela-granja-rentable/pull/24), [#28](https://github.com/darmo1986/escuela-granja-rentable/pull/28), [#30](https://github.com/darmo1986/escuela-granja-rentable/pull/30), [#66](https://github.com/darmo1986/escuela-granja-rentable/pull/66), [#67](https://github.com/darmo1986/escuela-granja-rentable/pull/67). | **Bloqueada:** el destino sigue solapado; no añadir el enlace hasta que esas PR dejen de estar abiertas o ya no toquen el archivo. |
| 2. Engorde | [`_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md) → [`pollos/cobb-500.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/pollos/cobb-500.html) | La fuente no contiene un enlace a `cobb-500.html` ni a `pollos/cobb`. Su introducción distingue líneas genéticas de razas y menciona Cobb 500 y Ross 308; el contexto no muestra un cambio que invalide la candidata. | Fuente: [#771](https://github.com/darmo1986/escuela-granja-rentable/pull/771), [#876](https://github.com/darmo1986/escuela-granja-rentable/pull/876), [#1025](https://github.com/darmo1986/escuela-granja-rentable/pull/1025), [#1202](https://github.com/darmo1986/escuela-granja-rentable/pull/1202). Destino: [#80](https://github.com/darmo1986/escuela-granja-rentable/pull/80), [#888](https://github.com/darmo1986/escuela-granja-rentable/pull/888), [#925](https://github.com/darmo1986/escuela-granja-rentable/pull/925), [#948](https://github.com/darmo1986/escuela-granja-rentable/pull/948), [#966](https://github.com/darmo1986/escuela-granja-rentable/pull/966), [#980](https://github.com/darmo1986/escuela-granja-rentable/pull/980), [#1002](https://github.com/darmo1986/escuela-granja-rentable/pull/1002), [#1014](https://github.com/darmo1986/escuela-granja-rentable/pull/1014), [#1026](https://github.com/darmo1986/escuela-granja-rentable/pull/1026), [#1118](https://github.com/darmo1986/escuela-granja-rentable/pull/1118). | **Bloqueada:** tanto la fuente como el destino tienen solapes abiertos; no tocar ninguno. |

## Siguiente bloque propuesto: codornices

Para el siguiente tramo documental/de enlazado, queda identificada esta pareja de rutas existentes en el mismo `main`:

- **Fuente:** [`_articulos/2026-12-21-codornices-10-errores-principiantes-primer-lote.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-21-codornices-10-errores-principiantes-primer-lote.md).
- **Destino:** [`blog/cuidados-codornices.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/cuidados-codornices.html), cuyo título es «Cuidados de codornices | Artículos | Granja Rentable».
- **Contexto y enlace actual:** la introducción de la fuente trata los errores de manejo del primer lote y las primeras semanas. No contiene la ruta `cuidados-codornices.html`. Ambos archivos están presentes en `main` y ninguno aparece en la lista de rutas cambiadas por las PR abiertas del escaneo.
- **Propuesta, no ejecutada:** enlazar la mención existente «codornices japonesas» de la introducción hacia el hub de cuidados. Reconfirmar `main`, el texto y los solapes antes de editar ese futuro tramo.

Esta propuesta no altera la prioridad de las candidatas bloqueadas de ponedoras y engorde en este tramo. No se añadió ningún enlace ni se modificaron artículos, páginas HTML o `sitemap.xml`.
