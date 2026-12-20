# Mapa editorial — pollos de engorde

**Fase:** 3 del plan de competencia
**Base auditada:** `origin/main`, commit `56057047e65908ac601b8b3735624fc433b1a77a` (20-12-2026).
**Alcance:** inventario local de páginas y fuentes; no se hizo investigación web ni se atribuyen métricas de Search Console a URLs.

## Pilar y recorrido

**Pilar:** [`/blog/pollos-de-engorde.html`](../../../blog/pollos-de-engorde.html), categoría automática, complementada por la guía de entrada [`/pollos-engorde.html`](../../../pollos-engorde.html). El hub de blog muestra el recorrido de pollitos, agua, peso, densidad, manejo de frío/calor y cierre doméstico, pero la alimentación por fases y la conversión están bajo «Alimentación»; conviene conectarlas explícitamente, no asumir que ya aparecen como tarjetas del pilar.

| Etapa / dato | Recurso publicado en `main` | Función dentro de la ruta |
|---|---|---|
| Recepción y primeros días | [`criar-pollitos-30-dias`](../../../blog/criar-pollitos-30-dias.html), [`errores-pollitos-al-nacer`](../../../blog/errores-pollitos-al-nacer.html), [`pienso-iniciador-pollitos`](../../../blog/pienso-iniciador-pollitos.html) | Preparar equipo, distinguir el destino productivo y elegir el iniciador según lote/etiqueta. |
| Programa de alimentación | [`alimentacion-pollos-engorde-fases`](../../../blog/alimentacion-pollos-engorde-fases.html) | Secuencia y coherencia con instrucciones del fabricante; se añadieron enlaces al iniciador, agua y pesaje. |
| Consumo, peso y conversión | [`agua-pollos-engorde-bebederos-manejo`](../../../blog/agua-pollos-engorde-bebederos-manejo.html), [`peso-pollos-engorde-seguimiento`](../../../blog/peso-pollos-engorde-seguimiento.html), [`conversion-alimenticia-pollos-engorde`](../../../blog/conversion-alimenticia-pollos-engorde.html) | Registrar recursos y peso con periodo/unidad definidos; conversión relaciona alimento usado con ganancia y exige declarar método, bajas y pérdidas. |
| Instalación y ambiente | [`densidad-pollos-engorde-metro`](../../../blog/densidad-pollos-engorde-metro.html), [`frio-pollos-engorde-calor-manejo`](../../../blog/frio-pollos-engorde-calor-manejo.html) | Interpretar densidad junto con peso final, ventilación, cama y ambiente; no trasladar una cifra aislada entre sistemas. |
| Salida y revisión del lote | [`renovar-lotes-ponedoras-pollos-engorde`](../../../blog/renovar-lotes-ponedoras-pollos-engorde.html), [`cuanto-cuesta-criar-100-pollos-engorde`](../../../blog/cuanto-cuesta-criar-100-pollos-engorde.html) | La guía mixta incluye ejemplo simulado de cierre; la página de costes pide cotizaciones y registros propios. No hay una guía pública dedicada a salidas parciales/cierre completo. |
| Registro | [`/app.html#registro-pollos`](../../../app.html#registro-pollos), [`engorde-semanal.pdf`](../../../descargas/engorde-semanal.pdf) | Herramientas para ordenar mediciones; son formatos de registro, no resultados de una prueba de granja. |

## Enlaces de Fase 3

En `_articulos/2026-11-07-alimentacion-pollos-engorde-fases.md` se añadieron enlaces contextuales a:

1. [`pienso-iniciador-pollitos`](../../../blog/pienso-iniciador-pollitos.html), en el paso sobre el programa de inicio.
2. [`agua-pollos-engorde-bebederos-manejo`](../../../blog/agua-pollos-engorde-bebederos-manejo.html), al revisar el acceso del lote al alimento y al agua.
3. [`peso-pollos-engorde-seguimiento`](../../../blog/peso-pollos-engorde-seguimiento.html), al explicar el pesaje a intervalos consistentes.

Los tres destinos están publicados en `main`. Las fuentes se compilan con `blog/generar.py` al desplegar Pages; no se cambió HTML generado ni se tocó la navegación común.

## Supuestos y límites cuantitativos

- El índice de descargas presenta umbrales orientativos de conversión «cerca de 2» y «por encima de 2,5»; antes de mantenerlos como referencias generales deben vincularse a estirpe, edad, sistema, fórmula de cálculo, tratamiento de bajas y fuente/edición. No se cambia ese contenido aquí.
- El ejemplo numérico de conversión de la guía es hipotético, explícitamente no es objetivo productivo ni medición de Granja Rentable. Los ejemplos de cierre, agua y energía de manuscritos también deben conservar su condición pedagógica/simulada, nunca ser descritos como observaciones reales.
- Los objetivos de catálogo/tablas de línea deben citar estirpe, edición y contexto de manejo. No son promedios garantizados ni evidencia local.
- El agua del contador o la salida de inventario no equivale necesariamente a consumo bebido: pérdidas, purgas y sobrantes tienen que separarse y quedar documentados.

## Vacíos por resolver antes de publicar material nuevo

- `_articulos/2026-12-16-cierre-lote-pollos-salidas-parciales.md` (`borrador: true`, `noindex: true`) no tiene HTML público; tampoco lo tienen `_articulos/2026-12-16-consumo-agua-pollos-contador-fugas.md` ni `_articulos/2026-12-16-energia-metabolizable-piensos-pollos-engorde.md`, ambos en borrador/noindex. No se enlazan como recursos públicos ni se publican en esta fase.
- La herramienta de datos de lote en `/datos-del-lote/` permanece pendiente de aprobación/publicación editorial según `_documentacion/datos-lote-20261216.md`; no debe anunciarse como recurso aprobado. Sus ejemplos deben mantenerse separados de datos de investigación.
- Falta un caso de resultados reales de lote con fechas, estirpe, escala, población, método de pesaje/alimento, bajas, pérdidas y limitaciones. Hasta contar con método/datos verificables, describir páginas y apps como guías de registro, no como evidencia de rendimiento.
- No abrir recomendaciones de densidad, agua o conversión por país sin revisar las normas/fuentes técnicas aplicables y el sistema concreto.

## Fuentes internas comprobadas

`_articulos/2026-10-22-criar-pollitos-30-dias.md`, `_articulos/2026-11-07-pienso-iniciador-pollitos.md`, `_articulos/2026-11-07-alimentacion-pollos-engorde-fases.md`, `_articulos/2026-11-07-conversion-alimenticia-pollos-engorde.md`, `_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md`, `_articulos/2026-11-27-peso-pollos-engorde-seguimiento.md`, `_articulos/2026-11-24-densidad-pollos-engorde-metro.md`, `_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md`, `_articulos/2026-10-29-renovar-lotes-ponedoras-pollos-engorde.md`, `_articulos/2026-12-16-cierre-lote-pollos-salidas-parciales.md`, `_articulos/2026-12-16-consumo-agua-pollos-contador-fugas.md`, `_articulos/2026-12-16-energia-metabolizable-piensos-pollos-engorde.md` y `_documentacion/datos-lote-20261216.md`.

**Estado:** mapa y tres enlaces a páginas ya publicadas. No se tocaron cifras, umbrales, programas de alimentación, recomendaciones clínicas ni herramientas pendientes.
