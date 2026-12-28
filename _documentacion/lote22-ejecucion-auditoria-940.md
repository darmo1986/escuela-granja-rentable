# Auditoría #940 — lote 22: puesta y adaptación de gallinas criollas

**Fecha:** 23 de diciembre de 2026 · **Rama:** `audit/lote22-gallinas-criollas-20261223` · **PR:** nueva, contra `main`, sin fusionar.

## Hallazgo y selección

Se atiende la fila 87 del inventario #940: `blog/gallinas-criollas.html`, severidad media, acción «mejorar». El hallazgo identifica cifras de puesta y afirmaciones comparativas de rusticidad y longevidad sin citas visibles.

La ruta y su manuscrito no figuran entre los cambios de los lotes 1–21 consultados: PR #941, #943, #947, #948, #951, #953, #962, #964, #965, #982, #984, #985, #987, #990, #991, #994, #995, #998, #1000, #1003 y #1004. No se modifica ninguna de esas ramas o PR.

En el HTML de `main` se encontraron un banner de ebook y un bloque generado con productos y enlaces a tienda que no están en el manuscrito fuente. Para respetar la regla de no añadir ni mantener ese contenido comercial en la página corregida, se usó la opción existente por artículo `sin_promociones: true`; no se editó `blog/generar.py` ni ningún componente global. El render de prueba confirmó que esa página puede publicarse sin banner, tienda, productos, afiliados ni scripts de ofertas.

## Cambios aplicados

Se revisó `_articulos/2026-11-11-gallinas-criollas.md` y se sincronizó únicamente `blog/gallinas-criollas.html`:

- Las cifras de 150–200 huevos/año para criollas y 280–320 para comerciales dejaron de presentarse como rangos orientativos generales. La tabla ahora las identifica expresamente como afirmaciones no respaldadas para uso universal.
- Se incorporó un único dato cuantificado con límites geográficos y metodológicos: **45,8 ± 1,6 huevos por gallina/año** en sistemas familiares estudiados en Campeche. Se indica que corresponde a una encuesta de 260 productores en cuatro ecorregiones, realizada entre junio y diciembre de 2016 y publicada en 2023; no es un promedio general de gallinas criollas.
- Se matizaron las afirmaciones de superioridad universal en rusticidad, calor, pastoreo y longevidad. La FAO respalda una descripción contextual de adaptación de muchas poblaciones locales a condiciones difíciles, pero no que toda gallina local supere a toda línea comercial ni que viva o produzca durante más tiempo.
- Se retiraron como cifras universales el consumo de 115–125 g diarios y la proteína de 16–18 %. Se conservaron, atribuidos a la guía de Oregon State y acotados a ese contexto, aproximadamente 16 % de proteína y 3–4 % de calcio para alimento de ponedoras; no se fija un consumo diario universal.
- Se eliminó la promesa de mejora en un número fijo de generaciones. La selección se describe como una posibilidad condicionada, con variación individual y límites reconocidos por la FAO.
- Se actualizó `actualizado` a `2026-12-23`; el HTML refleja `dateModified` con esa fecha. Se conservó la imagen existente; no se añadieron imágenes.
- El render dejó fuera el banner heredado, el bloque de productos y enlaces de tienda. No se incorporaron enlaces comerciales o de afiliados.

## Fuentes verificadas y alcance

1. [FAO — Small-scale poultry production, sección sobre aves locales y producción familiar](https://www.fao.org/4/y4628e/y4628e03.htm). Describe que la mayoría de las razas o líneas indígenas evolucionaron para sobrevivir en condiciones difíciles, con menor productividad que aves con mayor potencial genético para puesta y conversión; señala variación amplia entre individuos en rasgos productivos, posibilidades y límites de selección, y una relación negativa posible entre cluequez y puesta. No aporta una cifra universal de huevos por gallina criolla ni una comparación universal de longevidad o tolerancia al calor.
2. [Agricultura, Sociedad y Desarrollo (2023), estudio de producción avícola de traspatio en Campeche, DOI 10.22231/asyd.v20i2.893](https://doi.org/10.22231/asyd.v20i2.893). La investigación de campo se realizó de junio a diciembre de 2016 en cuatro ecorregiones y encuestó a 260 productores. Reporta 45,8 ± 1,6 huevos/gallina/año como media general del sistema estudiado. La selección de productores dentro de las comunidades fue no probabilística (bola de nieve), por lo que el resultado se mantiene como caso local y no se extrapola a todas las gallinas criollas.
3. [Oregon State University Extension, PNW 477 — How to feed your laying hens](https://extension.oregonstate.edu/catalog/pub/pnw477). Publicado en 2016 y revisado en 2024. Explica los alimentos completos, que el pastoreo puede complementar pero no reemplazar automáticamente el pienso, y menciona aproximadamente 16 % de proteína y 3–4 % de calcio en alimento de ponedoras. No se usa como fuente para un consumo diario universal de gramos por ave.

No se usaron imágenes del artículo científico ni se trasladaron datos de Campeche a otros países o sistemas. El texto no prescribe tratamientos, dosis ni protocolos clínicos.

## Render y verificaciones

- Se planificaron 540 salidas del generador **en memoria**, con `cargar_noticias` sustituida temporalmente por una función vacía solo durante la planificación para evitar fallos ajenos de noticias. Se escribió exclusivamente `blog/gallinas-criollas.html`; no se aplicaron las salidas restantes ni los borrados planificados.
- El render validó el manuscrito y mantuvo las tarjetas relacionadas previstas. La fecha `dateModified` es `2026-12-23`; el dato contextual, las citas enlazadas y las limitaciones están en el cuerpo.
- Los enlaces internos del HTML, normalizados sin consulta ni fragmento, apuntan a rutas existentes. Se comprobó que no queden enlaces/elementos de tienda, ebooks, Amazon, afiliados, productos ni marcadores de banners comerciales; tampoco se cargan `ofertas.js` ni `registro-banners.js`.
- `git diff --check` pasa. Los cambios finales se limitan al manuscrito, su HTML generado y este informe. No se modifican plantillas, generador global, `sitemap.xml` ni otros artículos.
- No se consultó Search Console, no se inició sesión en Google y no se envió una solicitud de AdSense.

## Pendientes y estado de #940

Este lote **no cierra** la auditoría #940: quedan otros hallazgos del inventario por priorizar y verificar. La posible fusión editorial entre `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida y no se ejecuta aquí. La revisión y fusión de esta PR corresponden a jefe maestro.
