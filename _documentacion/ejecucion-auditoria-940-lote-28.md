# Ejecución de la auditoría #940 — lote 28

**Hallazgo seleccionado:** fila 64 del inventario, `blog/coste-mantener-10-gallinas.html` (contenido pobre, severidad media, acción: mejorar). La ficha promete un coste mensual y un ejemplo, pero no cuantifica el ejemplo ni identifica fuentes. No se repite una acción de los lotes 1–27.

## Cambios aplicados

- Se actualizaron el manuscrito `_articulos/2026-11-21-coste-mantener-10-gallinas.md` y su HTML generado. Se añadió una referencia fechada para el pienso de ponedoras en España y un cálculo ilustrativo para diez aves durante 30 días.
- Se reemplazó la cifra genérica de 120 g diarios por el intervalo de consumo medio publicado para Hy-Line Brown, semanas 19–100: 109,1–116,9 g por ave y día. La guía corresponde a esa línea genética, no a todas las ponedoras.
- El MAPA estimó 341,77 €/t para pienso de ponedoras en la semana 48 de 2026. Con ese precio, el consumo estimado del ejemplo es 32,73–35,07 kg y el importe calculado es 11,19–11,99 €. El cálculo usa diez aves, 30 días y el precio MAPA expresado como €/kg.
- El importe cubre únicamente pienso. El MAPA publica una estimación, no una factura ni una cotización minorista. No se asignaron importes a cama, agua, electricidad, reposición, equipo ni otros conceptos; el artículo indica que se calculen con registros y comprobantes propios.
- Se ajustó el ejercicio simulado de inventario a 34 kg usados de dos sacos de 25 kg, con 16 kg restantes, para que la cuenta de existencias no contradiga el nuevo ejemplo de consumo.
- Para respetar la regla de no incluir contenido comercial, se activó `sin_promociones: true` y se retiró del cuerpo del artículo la lista previa de productos y enlaces a tienda. No se modificaron plantillas ni navegación global.

## Fuentes verificables

1. **Ministerio de Agricultura, Pesca y Alimentación de España (MAPA)**, informe de estimación de precios de piensos con datos de noviembre de 2026, semanas 45–48. La tabla 2 consigna 341,77 €/t para «Ponedoras» en la semana 48. El nombre del archivo conserva una referencia antigua a 2025; la portada y las tablas del PDF consultado indican noviembre de 2026. [Informe oficial](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/alimentacion-animal/precios/informe-estimacion-precios-piensos-diciembre-2025.pdf).
2. **MAPA**, página oficial de [precios de piensos y metodología](https://www.mapa.gob.es/es/ganaderia/temas/alimentacion-animal/acceso-publico/precios). Describe las estimaciones y enlaza los informes mensuales.
3. **Hy-Line International**, *Hy-Line Brown Commercial Layers — Performance Standards Guide*, edición de diciembre de 2025. La tabla de estándares internacionales indica 109,1–116,9 g de consumo diario medio por ave entre las semanas 19 y 100. [Guía oficial](https://www.hyline.com/filesimages/Hy-Line-Products/Hy-Line-Product-PDFs/Brown/BRN%20STD%20ENG.pdf).

## Validaciones realizadas

- El planificador del generador se ejecutó en memoria: evaluó 398 salidas, devolvió cero errores y no planificó bajas. Se escribió solo `blog/coste-mantener-10-gallinas.html`; no se ejecutó la compilación integral.
- `git diff --check` pasó sin errores. Los dos bloques JSON-LD del HTML se parsearon; el canonical, el título SEO, la imagen social y la ruta se conservaron, y `dateModified` refleja 2026-12-23. La descripción se sincronizó con el manuscrito.
- Se comprobaron 16 enlaces internos del contenido contra el árbol rastreado de `origin/main`; no quedaron rutas locales sin correspondencia.
- Las fuentes MAPA y Hy-Line y los valores calculados aparecen en el HTML. El antiguo dato de 120 g/día y los bloques promocionales del cuerpo ya no aparecen.
- El cálculo se repitió con aritmética decimal: 32,73 kg × 0,34177 €/kg = 11,1861321 €; 35,07 kg × 0,34177 €/kg = 11,9858739 €. Redondeado a céntimos: 11,19–11,99 €.

## Límites y pendientes

Este ejemplo no representa el coste total de mantener diez gallinas ni un precio de venta al público. Está limitado a una referencia MAPA para España y a la guía de consumo de Hy-Line Brown; el resultado real depende del pienso adquirido y del consumo medido por el lector. No se declara agotada la ejecución de #940, por lo que no se incluye un documento de cierre. La posible fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida y no se ejecuta. No se consultó Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.
