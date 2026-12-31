# Bloqueos de enlazado tras la PR #1275

**Comprobación:** 31 de diciembre de 2026, 06:37 UTC.
**Resultado:** ninguna de las candidatas de codornices, ponedoras o engorde está libre en ambos extremos. No se editó ninguna página; este tramo entrega solo este informe.

## Main y PR abiertas

`origin/main` sigue en `8e9b27a71834fe1d1d0e6bca893299905bd4e315`, verificado con `git ls-remote`. Hay 369 PR abiertas. Se cotejaron sus rutas cambiadas; las 369 consultas terminaron sin errores. Las PR #1271, #1273 y #1275 siguen abiertas y sin fusionar.

## Tabla de candidatas

| Orden | Fuente → destino, estado en `main` | PR abiertas sobre los extremos | Resultado |
|---|---|---|---|
| 1. Propuesta de codornices de #1275 | [`_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md) → [`blog/criar-codornices-desde-cero.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/criar-codornices-desde-cero.html). Ambas rutas existen. La fuente no enlaza al destino. | Fuente: ninguna. Destino: #66 y #67. | **Bloqueada:** el destino está solapado. |
| 2. Ponedoras, candidata de #1265 | [`_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md) → [`blog/gallinas-ponedoras.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/gallinas-ponedoras.html). La fuente no tiene el enlace y trata de integrar pollitas con gallinas adultas. | Fuente: ninguna. Destino: #24, #28, #30, #66 y #67. | **Bloqueada:** el destino sigue solapado. |
| 3. Engorde, candidata de #1267 | [`_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md) → [`pollos/cobb-500.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/pollos/cobb-500.html). La fuente no contiene el enlace; distingue líneas genéticas de razas y menciona Cobb 500 y Ross 308. | Fuente: #771, #876, #1025 y #1202. Destino: #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. | **Bloqueada:** fuente y destino tienen solapes abiertos. |
| Propuesta anterior de codornices, #1269 | `_articulos/2026-12-21-codornices-10-errores-principiantes-primer-lote.md` → `blog/cuidados-codornices.html`. | Fuente: #1271. Destino: ninguna PR abierta. | **No repetir:** el enlace está incluido en la PR #1271, pendiente de revisión. |

## Siguiente propuesta de codornices, no ejecutada

Reevaluar, cuando se libere el destino, la pareja [`_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md) → [`blog/codornices-ponedoras-cuidados.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/codornices-ponedoras-cuidados.html). La fuente está en `main`, no aparece en las PR abiertas y no contiene la ruta del destino. El destino también existe en `main`, pero está modificado por la PR #870, que sigue abierta. La fuente ya enlaza a la herramienta de registro de puesta `/app-codornices/huevos/`; la propuesta sería un enlace editorial separado a la guía de cuidados y registros, solo si el contexto sigue siendo adecuado al revalidar.

No se generó HTML, no se modificó `sitemap.xml` ni se tocó contenido del sitio.