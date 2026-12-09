# Encargo 08 — Auditoría de datos estructurados de Search Console (7-12-2026)

**PR de diagnóstico. No fusionar, publicar ni solicitar validación de corrección sin el OK de Pablo.** No se ha modificado ninguna URL pública ni añadido marcado comercial.

## 1. Informes y alcance bloqueado

Leídos los dos correos de Google Search Console del 7 de diciembre (06:41:45 y 06:41:51):

- Fichas de comerciantes: faltan `hasMerchantReturnPolicy` y `shippingDetails` dentro de `offers`.
- Fragmentos de productos: faltan `aggregateRating` y `review`.

Son recomendaciones no críticas. Los correos no contienen URLs de ejemplo, número de URLs ni datos de los elementos afectados. No se pudo abrir la vista privada autenticada de los informes; tampoco se encontró un informe exportado buscando «Search Console» en Drive. **Listado confirmado por Search Console: no disponible (no equivale a cero URLs afectadas).**

Para terminar: en la propiedad de dominio granjarentable.com, abrir cada uno de los cuatro avisos y exportar su tabla de ejemplos (CSV/Sheets), incluidos URL y último rastreo; si aparecen varios elementos por URL, conservarlos. Registrar fecha, estado del aviso y total que indica Google (las tablas pueden ser muestras). No atribuir avisos a ninguna página hasta disponer de esa evidencia.

## 2. Estado actual, comprobado en GitHub

Base inspeccionada: `d6ed8e8d867fde70bcf3f51b1b164b25f83a7e25`.

| URL inspeccionada (no confirmada como afectada) | JSON-LD |
|---|---|
| https://granjarentable.com/tienda/ | BreadcrumbList + ItemList, sin Product/Offer |
| https://granjarentable.com/tienda/p/bebedero-colgante-farm-tuff-de-5-galones-para-aves/ | BreadcrumbList, sin Product/Offer |
| https://granjarentable.com/ebooks/ | Siete Product con Offer, 3,00 USD, sin los cuatro campos mencionados |
| https://granjarentable.com/curso.html | Course con Offer a 0 USD, no Product |

La búsqueda de código del repositorio por Product/Offer encontró los bloques de ebooks y curso (además de una prueba de código). No es un inventario exhaustivo del DOM renderizado ni del estado rastreado por Google. Los ebooks se venden directamente y constituyen una hipótesis de origen, **no una URL afectada confirmada**. También puede haber datos de rastreos anteriores. No modificar ebooks, curso ni otras páginas fuera del encargo.

En la página pública de tienda se observa el buscador con 267 productos y el aviso de que la compra, precio y envío se consultan en Amazon. La página pública de ebooks presenta siete guías de 3 USD.

## 3. Recuento reconciliado

- Catálogo JSON: 267 entradas, 267 ASIN y 267 slugs distintos.
- ItemList: numberOfItems 267, 267 elementos y 267 URLs distintas.
- Tarjetas buscables: 267.
- Diferencias de URLs catálogo/ItemList en ambos sentidos: 0.
- Fichas index.html ausentes en el árbol Git: 0.

El commit [d9563bd](https://github.com/darmo1986/escuela-granja-rentable/commit/d9563bd3021393a96f5f79f06954c6de12b9d588) del 3 de diciembre retiró las dos referencias Blu-Kote: B078YGGTGJ (aerosol 128 g) y B000HHS6YS (pulverizador 4 oz). Se cotejó el catálogo de su padre (269) con el de ese commit (267): dos retiradas, cero altas. No hay un desfase ni procede restaurarlas.

## 4. Decisión sobre marcado

Google Search Central, [Merchant listings](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing): las páginas que solo enlazan a sitios vendedores no son aptas para fichas de comerciantes. En la tienda afiliada el vendedor externo (Amazon o tercero de su marketplace), sus condiciones y el destino del comprador determinan el envío y devolución. No asignarlos a Granja Rentable ni copiar una política genérica como si fuese específica de cada oferta.

[Product snippets](https://developers.google.com/search/docs/appearance/structured-data/product-snippet): se requiere al menos uno de review, aggregateRating u offers; un Offer necesita un precio real. No publicar Offer sin un precio visible y vigente ni suponer disponibilidad. El directorio no muestra precios de Amazon, y el generador actual prohíbe marcado de ofertas y valoraciones en esas fichas. Mantener el marcado BreadcrumbList/ItemList existente mientras no haya URLs identificadas y datos compatibles.

[Review snippet](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) y [políticas generales](https://developers.google.com/search/docs/appearance/structured-data/sd-policies): las reseñas y puntuaciones deben ser reales y visibles, no agregadas desde otra web. No inventar ni reutilizar estrellas externas; la ausencia de reseñas puede mantener avisos no críticos legítimos.

Si los ejemplos de Search Console corresponden a ebooks, evaluar por separado: productos digitales de venta propia, no envíos de Amazon. No añadir políticas de Amazon a esos productos. Verificar condiciones digitales reales y aplicar solo las propiedades pertinentes, con autorización de alcance.

## 5. Validación

Realizada la conciliación estática anterior sobre la base Git y comparación histórica. Se incorpora una prueba local de solo lectura para volver a auditar inventario y los bloques JSON-LD de las fichas activas. No se ha ejecutado una compilación completa ni se ha podido completar la [prueba de resultados enriquecidos](https://search.google.com/test/rich-results): la interfaz pública es interactiva y no hay acceso para enviar el código y recibir el resultado. No hay captura ni resultado oficial. No declarar que Google validó una corrección.

Tras recibir las URLs exactas, inspeccionar HTML actual y datos rastreados, preparar solo cambios justificados, pegar el HTML candidato en el modo Código de la prueba de resultados enriquecidos y guardar el resultado de cada URL. No ejecutar «Validar corrección» de Search Console hasta que se apruebe y publique la versión correspondiente.

## 6. Entrega

Rama `auditoria-search-console-20261207`, PR borrador de diagnóstico y prueba preventiva. URLs públicas tocadas: ninguna. Campos añadidos: ninguno. Bloqueos: ejemplos auténticos de Search Console y validación interactiva de Google. El encargo de corrección queda abierto.
