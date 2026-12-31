# Reevaluación de enlazado tras la PR #1273

**Comprobación:** 31 de diciembre de 2026, 05:38 UTC.
**Resultado:** no hay una candidata ejecutable en este tramo. La propuesta de codornices de la #1273 sigue bloqueada; las candidatas de ponedoras y engorde también tienen solapes. Se entrega solo este documento.

## Base y alcance

`origin/main` se verificó con `git ls-remote` y sigue en `8e9b27a71834fe1d1d0e6bca893299905bd4e315`. La lista vigente contiene 367 PR abiertas. Se cotejaron las rutas cambiadas por todas ellas: 367 consultas, sin errores.

Las PR #1265, #1267, #1271 y #1273 siguen abiertas y sin fusionar. La #1271 ya contiene la propuesta anterior de codornices, por lo que no se repite ni se modifica.

## Candidatas reevaluadas

| Orden | Fuente → destino y estado del enlace en `main` | PR abiertas que tocan los extremos | Dictamen |
|---|---|---|---|
| 1. Propuesta de codornices de #1273 | [`_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md) → [`blog/criar-codornices-desde-cero.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/criar-codornices-desde-cero.html). Ambas rutas existen. La fuente no tiene el enlace y trata del peso de codornices japonesas de engorde. | Fuente: ninguna. Destino: #66 y #67. | **Bloqueada:** el destino sigue solapado. |
| 2. Candidata de ponedoras de #1265 | [`_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md) → [`blog/gallinas-ponedoras.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/gallinas-ponedoras.html). La fuente no tiene el enlace y mantiene el contexto de integración de pollitas. | Fuente: ninguna. Destino: #24, #28, #30, #66 y #67. | **Bloqueada:** el destino sigue solapado. |
| 3. Candidata de engorde de #1267 | [`_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md) → [`pollos/cobb-500.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/pollos/cobb-500.html). La fuente no tiene el enlace; distingue líneas genéticas de razas y menciona Cobb 500 y Ross 308. | Fuente: #771, #876, #1025 y #1202. Destino: #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. | **Bloqueada:** ambos extremos siguen solapados. |
| Propuesta anterior de codornices de #1269 | `_articulos/2026-12-21-codornices-10-errores-principiantes-primer-lote.md` → `blog/cuidados-codornices.html`. La fuente ya tiene la propuesta de enlace en la PR #1271. | Fuente: #1271. Destino: ninguna PR abierta. | **No repetir:** ya está en una PR abierta, pendiente de revisión. |

## Siguiente propuesta de codornices, no ejecutada

Cuando se resuelva el solape correspondiente, reevaluar el enlace desde [`_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md) hacia [`blog/codornices-ponedoras-cuidados.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/codornices-ponedoras-cuidados.html). La fuente existe en `main`, no aparece en PR abiertas y no contiene la ruta de destino. El destino existe, pero está modificado por la PR #870, que sigue abierta. La fuente ya enlaza al registro web de puesta `/app-codornices/huevos/`; la propuesta sería un enlace editorial distinto a la guía de rutinas y registros, solo si al liberar #870 el contexto sigue siendo adecuado.

No se editó ninguna página del sitio. No se generó HTML ni se modificó `sitemap.xml`.
