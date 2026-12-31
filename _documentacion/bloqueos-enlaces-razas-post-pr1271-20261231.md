# Estado de bloqueos de enlazado tras la PR #1271

**Comprobación:** 31 de diciembre de 2026, 04:36 UTC.
**Dictamen:** ninguna de las dos candidatas pendientes de ponedoras y engorde está libre en ambos extremos. La propuesta anterior de codornices ya está en la PR #1271. Este tramo entrega solo este documento.

## Base y estado de las PR

`origin/main` se comprobó con `git ls-remote` y sigue en `8e9b27a71834fe1d1d0e6bca893299905bd4e315`. Hay 365 PR abiertas. Se revisaron sus listas de archivos: 365 de 365 consultas terminaron sin errores.

Las PR #1262, #1264, #1265, #1267, #1269 y #1271 siguen abiertas y sin fusionar. La PR #1271 añade el enlace desde la guía de errores del primer lote de codornices hacia el hub de cuidados. No se modificó ni se reabrió ninguna PR existente.

## Tabla de candidatas reevaluadas

| Orden | Candidata y comprobación en `main` | Solapes actuales | Estado |
|---|---|---|---|
| Codornices — enlace propuesto en #1269 | `_articulos/2026-12-21-codornices-10-errores-principiantes-primer-lote.md` → `blog/cuidados-codornices.html`. La fuente no tenía ese destino; ambos archivos existen. | Fuente: #1271. Destino: ninguna PR abierta. | **No libre:** la fuente está en la PR #1271; no duplicar ni tocarla. |
| Ponedoras — candidata condicional de #1265 | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html`. La fuente no contiene el enlace y conserva el contexto de integración de pollitas. | Fuente: ninguna. Destino: #24, #28, #30, #66 y #67. | **No libre:** el destino tiene solapes abiertos. |
| Engorde — candidata señalada en #1267 | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html`. El enlace no aparece en la fuente; el inicio distingue líneas genéticas de razas y menciona Cobb 500 y Ross 308. | Fuente: #771, #876, #1025 y #1202. Destino: #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. | **No libre:** ambos extremos tienen solapes abiertos. |

La verificación confirma que las rutas destino y fuente existen en el commit de `main` indicado. No se añadió ningún enlace en este tramo.

## Siguiente propuesta de codornices, no ejecutada

Cuando se revise de nuevo el solape, considerar esta pareja:

- **Fuente:** [`_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md). Está en `main`, no aparece en las PR abiertas y no contiene un enlace al destino propuesto. Su introducción trata del peso de grupos de codornices japonesas de engorde.
- **Destino:** [`blog/criar-codornices-desde-cero.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/8e9b27a71834fe1d1d0e6bca893299905bd4e315/blog/criar-codornices-desde-cero.html), existente en `main`, con el título «Codornices para principiantes: empezar y calcular costes».
- **Solape:** el destino está modificado por las PR #66 y #67. La propuesta queda pendiente hasta que se resuelva ese solape y se vuelva a comprobar el texto.
- **Enlace posible:** usar la mención existente «codornices japonesas de engorde» como ancla, únicamente si al revalidar sigue siendo adecuada. No ejecutar en este tramo.

No se generó HTML, no se editó `sitemap.xml` y no se cambió ninguna página del sitio.
