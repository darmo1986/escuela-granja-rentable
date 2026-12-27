# Ejecución de la auditoría #940 — lote 27

**Hallazgo seleccionado:** fila 69 del inventario, `blog/cuanto-cuesta-criar-100-pollos-engorde.html` (severidad media; mejorar). Es la siguiente tarea prioritaria de pollos de engorde que sigue pendiente: los lotes 2 y 3 la dejaron expresamente diferida por falta de precios/datos de coste fechados. No se duplica ninguna acción de los lotes 1–26.

## Cambios incluidos

- Se actualiza el manuscrito `_articulos/2026-10-29-cuanto-cuesta-criar-100-pollos-engorde.md` para ofrecer un ejemplo comprobable de coste de pienso en España, advertir que no equivale al coste total ni se traslada a otros países, y dar un procedimiento para completar un presupuesto con facturas/cotizaciones propias.
- Se sustituye el objetivo de consumo no rastreable de la página anterior por la tabla de objetivos oficiales de Aviagen para Ross 308 AP (2022): 3,268 kg por ave viva al día 35 y 4,674 kg al día 42.
- Se usa como referencia fechada el precio estimado MAPA de pienso para pollos de engorde de la semana 48 de 2026: 415,49 €/t. El cálculo para 100 aves vivas es 326,8 kg × 0,41549 €/kg = 135,78 € al día 35, y 467,4 kg × 0,41549 €/kg = 194,20 € al día 42. No se presenta como precio de venta al público ni factura real.
- Se explicita la diferencia entre 100 pollitos alojados y 100 aves que llegan vivas al periodo calculado; no se inventa porcentaje de mortalidad. Se identifican los costes restantes como partidas a documentar por el productor, sin atribuirles importes.
- Se elimina de esta página el contenido de tienda/afiliación y las promociones mediante `sin_promociones: true`; no se cambian componentes globales ni otras rutas.
- Se mantiene enlace contextual a las guías internas de alimentación por fases, conversión y desperdicio.

## Fuentes técnicas y económicas verificadas

1. **Aviagen**, *Ross 308 AP Broiler Performance Objectives* (2022), tabla de lote mixto “as-hatched”, consumo acumulado por ave viva: [PDF oficial](https://aviagen.com/assets/Tech_Center/Ross_Broiler/RossxRoss308AP-BroilerPerformanceObjectives2022-EN.pdf). Las cifras de 3,268 kg (día 35) y 4,674 kg (día 42) se citan como objetivos de referencia, no promesas.
2. **Ministerio de Agricultura, Pesca y Alimentación de España (MAPA)**, informe de estimación de precios de piensos, semana 48 de 2026: [informe oficial](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/alimentacion-animal/precios/informe-estimacion-precios-piensos-diciembre-2025.pdf). La tabla consigna 415,49 €/t para pienso de pollos de engorde. Se identifica el dato por la semana de referencia del informe, no por el nombre de archivo.
3. El MAPA describe su método y enlaza informes mensuales en la [página oficial de precios de piensos](https://www.mapa.gob.es/es/ganaderia/temas/alimentacion-animal/acceso-publico/precios): estimaciones basadas en materias primas, zonas productoras y ponderación; no son cotizaciones individuales.
4. [Serie histórica oficial del MAPA, actualizada a noviembre de 2026](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/alimentacion-animal/precios/historico-precios.pdf), para ubicar temporalmente la cifra y consultar actualizaciones.

## Validaciones realizadas

- El planificador se ejecutó en memoria: evaluó 398 rutas, devolvió 0 errores y se escribió solo el HTML del artículo objetivo; no se ejecutó una compilación integral.
- `git diff --check` pasó sin errores.
- Los dos bloques JSON-LD del HTML se parsearon correctamente. Se verificaron los enlaces y recursos locales del cuerpo del artículo: 10 referencias y ninguna inexistente.
- Los cálculos se repitieron con aritmética decimal: 326,8 kg × 0,41549 €/kg = 135,78 €; 467,4 kg × 0,41549 €/kg = 194,20 €.
- Se comprobó que el cuerpo no contiene bloques promocionales, enlaces de afiliación ni llamadas de compra.

## Límites y pendientes

El ejemplo es específico de España y usa objetivos de Ross 308 AP; no debe copiarse como precio ni resultado esperado en Latinoamérica, otra línea genética o un sistema distinto. El importe calculado cubre únicamente el valor estimado del pienso según las referencias citadas. Pollitos, cama, energía, agua, bioseguridad, atención sanitaria, trabajo, equipo, sacrificio, empaque, transporte y otras partidas dependen de comprobantes locales y quedan fuera del importe de ejemplo. Para cerrar el coste total de un lote real se necesitan esos datos.

No se declara agotada la ejecución de #940: quedan otros hallazgos aplicables. La posible fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida y no se ejecuta. No se consultó Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.
