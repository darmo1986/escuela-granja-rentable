# Auditoría #940 — lote 23: lectura de la etiqueta del pienso para aves

**Fecha:** 23 de diciembre de 2026 · **Rama:** `audit/lote23-leer-etiqueta-pienso-20261223` · **Destino:** `main` · **Estado:** PR nueva, sin fusionar.

## Hallazgo y selección

Se atiende la fila 117 del inventario #940: `blog/leer-etiqueta-pienso-aves.html`, severidad media, acción «mejorar». El inventario señala que el checklist original explicaba poco cómo interpretar campos y unidades y cómo distinguir pienso completo de complementario.

La página no aparece en las PR abiertas cotejadas para los lotes 1–22 (#941, #943, #947, #948, #951, #953, #962, #964, #965, #982, #984, #985, #987, #990, #991, #994, #995, #998, #1000, #1003, #1004 y #1007). Además, se revisaron las rutas de las 100 PR abiertas que devolvió GitHub y no hubo ninguna que incluyera este HTML. La fila se mantiene dentro del alcance de páginas publicadas en `main`; no se modificó ninguna PR abierta.

## Cambios aplicados

Se amplió `_articulos/2026-11-07-leer-etiqueta-pienso-aves.md` y se sincronizó `blog/leer-etiqueta-pienso-aves.html`. La página ahora explica un orden práctico para revisar el saco, la diferencia entre alimento completo y complementario en jurisdicciones concretas, los significados de mínimo y máximo, la conversión de porcentaje a g/kg, la lectura contextual de la lista de ingredientes y los datos de identificación y conservación. Incluye comprobaciones diferenciadas para ponedoras/pollitas y pollos de engorde y remite a guías internas existentes.

Los valores de 15 % de proteína, 5 % de fibra y 3,40–4,00 % de calcio se presentan únicamente como cifras de la etiqueta de ejemplo de Kentucky, no como metas universales. No se añadieron dosis, precios hipotéticos ni recomendaciones clínicas. La operación de coste por kilogramo requiere introducir el precio realmente observado por el lector; el artículo no atribuye precios de mercado.

Se conservó la imagen existente y su crédito CC BY-SA 4.0; no se agregaron imágenes ni cambios de metadatos editoriales salvo `actualizado: 2026-12-23`. El HTML muestra `dateModified: 2026-12-23`. La opción `sin_promociones: true` estaba configurada, pero la salida del generador añadía además un bloque fijo de venta de un PDF de pago para este slug. Para cumplir la regla de no comercial, se excluyó esa entrada de `CIERRES_TEMA` solo en memoria durante la planificación de este HTML. No se modificó `blog/generar.py` ni ningún componente global. Por ello, la exclusión está aplicada a esta salida; la regla fija del generador podría volver a insertarla en una regeneración ordinaria y queda señalada para revisión del responsable del repositorio.

## Fuentes contrastadas y alcance

| Fuente | Uso en el artículo | Límite de aplicación |
|---|---|---|
| [University of Kentucky, *Understanding and Evaluating Poultry Feed Labels*](https://www.rs.uky.edu/regulatory/feed/feed_labels/Brochures/PDFs%2011.2018/Final%20poultry%20feed%20trifold%2011.2018.pdf) | Campos de la etiqueta y cifras del ejemplo para ponedoras: proteína mínima 15 %, fibra máxima 5 % y calcio 3,40–4,00 %. | Ejemplo y guía del contexto estadounidense/Kentucky; no se presenta como estándar mundial. |
| [Reglamento (CE) n.º 767/2009, BOE](https://www.boe.es/buscar/doc.php?id=DOUE-L-2009-81606), arts. 3 y 15–17 | Definiciones de pienso completo/complementario; menciones de etiquetado; orden decreciente por peso de ingredientes en piensos compuestos. | Norma aplicable en la Unión Europea; no se extiende a otros países. |
| [SAG Chile, Reglamento de alimentos para animales, art. 23](https://www.sag.gob.cl/sites/default/files/d_4-2017_regl_alimentos_pdf-difusion_tapa.pdf) | Menciones de rótulo para alimentos completos y suplementos, y advertencia de que un suplemento no es alimento completo. | Referencia regulatoria chilena; no se generaliza fuera de Chile. |
| [Alabama Cooperative Extension, *Feeding the Laying Hen* (2022)](https://www.aces.edu/blog/topics/farming/backyard-small-poultry-flock-management-series-feeding-the-laying-hen/) | Funciones distintas de nutrientes y relevancia de revisar la etiqueta para ponedoras. | Guía educativa para parvadas pequeñas en el contexto de Estados Unidos; no fija una fórmula universal. |

## Render y verificaciones

- `blog.generar.planificar` terminó sin errores y planificó 540 salidas. Se sustituyó `cargar_noticias` por una función vacía únicamente en memoria para aislar la generación; también se omitió en memoria la entrada de cierre comercial específica de este slug. Se escribió exclusivamente `blog/leer-etiqueta-pienso-aves.html`; no se persistieron las otras 539 salidas ni borrados planificados.
- Se comprobaron el bloque visible de fuentes, `dateModified`, la ausencia en el HTML objetivo de la CTA de pago, rutas de ebooks, enlaces patrocinados y menciones de afiliados.
- Los cinco destinos internos añadidos al manuscrito (`alimentacion-gallinas-por-etapas.html`, `conversion-alimenticia-pollos-engorde.html`, `almacenar-pienso-gallinas.html`, `calculadoras.html` y `medir/desperdicio-pienso.html`) existen en el árbol del repositorio.
- Se validó el uso de «pollos de engorde», requerido por el validador editorial. `git diff --check` pasa. El cambio de este lote queda limitado al manuscrito, el HTML objetivo y este informe.
- No se consultó Search Console ni se inició sesión en Google; no se envió solicitud de AdSense. No se tocó la posible fusión editorial de los dos artículos de ácaros.

## Estado de la auditoría

Este lote no agota ni cierra la auditoría #940. Quedan otras filas del inventario por revisar. La fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` continúa diferida y no se ejecutó. La revisión y fusión de esta PR corresponden a jefe maestro.
