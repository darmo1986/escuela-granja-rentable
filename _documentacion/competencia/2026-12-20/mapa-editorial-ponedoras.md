# Mapa editorial — gallinas ponedoras

**Fase:** 3 del plan de competencia
**Base auditada:** `origin/main`, commit `56057047e65908ac601b8b3735624fc433b1a77a` (20-12-2026).
**Alcance:** inventario de rutas locales, revisión de relaciones y enlaces internos. No se hizo investigación web ni se atribuyen métricas de Search Console a páginas.

## Pilar y ruta de lectura

**Pilar del cluster:** [`/blog/gallinas-ponedoras.html`](../../../blog/gallinas-ponedoras.html), categoría automática del generador `blog/generar.py`. El hub ya conduce a inicio con diez aves, coste por docena, registros, puesta irregular y agua en verano. La guía por etapas está clasificada en «Alimentación», de modo que no debe suponerse que aparece como tarjeta de la categoría de ponedoras.

| Etapa / necesidad | Lectura o herramienta publicada | Relación editorial |
|---|---|---|
| Inicio y escala pequeña | [`empezar-con-10-gallinas-ponedoras`](../../../blog/empezar-con-10-gallinas-ponedoras.html) | Preparación, elección, espacio, agua, registros y decisión de escala; punto de entrada. |
| Alimentación | [`alimentacion-gallinas-ponedoras`](../../../blog/alimentacion-gallinas-ponedoras.html) → [`alimentacion-gallinas-por-etapas`](../../../blog/alimentacion-gallinas-por-etapas.html) | La primera explica qué comprobar en el alimento; la segunda desarrolla el cambio por etapa. Se añadió un enlace contextual en el primer artículo. |
| Agua | [`agua-gallinas-ponedoras-bebederos`](../../../blog/agua-gallinas-ponedoras-bebederos.html) → [`agua-gallinas-ponedoras`](../../../blog/agua-gallinas-ponedoras.html) y [`agua-verano-gallinas-calidad-cantidad`](../../../blog/agua-verano-gallinas-calidad-cantidad.html) | Separar suministro/equipo, medición del lote y manejo estacional. La guía de bebederos ya menciona la de medición en su fuente editorial; hay un desfase fuente–HTML que queda pendiente de conciliación, no se ha cambiado aquí. |
| Puesta y variaciones | [`por-que-mis-gallinas-no-ponen-huevos`](../../../blog/por-que-mis-gallinas-no-ponen-huevos.html) | Enlace contextual añadido desde la guía de inicio; contenido educativo, no diagnóstico veterinario. |
| Registros | [`registros-granja-avicola`](../../../blog/registros-granja-avicola.html), [`hoja-registro-puesta.html`](../../../hoja-registro-puesta.html), [`hoja-registro-puesta.csv`](../../../descargas/hoja-registro-puesta.csv) | Del dato diario al cálculo del periodo; el enlace a la hoja se añadió en el artículo de inicio. |
| Costes | [`coste-mantener-10-gallinas`](../../../blog/coste-mantener-10-gallinas.html), [`cuanto-cuesta-producir-docena-huevos`](../../../blog/cuanto-cuesta-producir-docena-huevos.html), [`calculadoras.html`](../../../calculadoras.html) | Usar comprobantes y cifras del lector; los ejemplos simulados y valores editables no equivalen a precios ni resultados observados. |

## Enlaces de Fase 3

1. `_articulos/2026-11-09-empezar-con-10-gallinas-ponedoras.md` enlaza la hoja semanal y la guía de puesta irregular junto a las tareas de registro y a la explicación de variabilidad. Destinos comprobados en `main`.
2. `_articulos/2026-10-23-alimentacion-gallinas-ponedoras.md` enlaza la guía por etapas en el punto donde dice que la fórmula cambia con la etapa. Destino comprobado en `main`.

El workflow de Pages ejecuta `blog/generar.py` desde `main` y publica `_site/`; las fuentes Markdown son las que alimentan la salida pública. No se versiona HTML generado en esta PR, porque el render local completo incluye cambios fuera de alcance en navegación/contenido y la planificación total está bloqueada por errores preexistentes en dos noticias.

## Supuestos cuantitativos que requieren cotejo antes de corregirse

- En el HTML de alimentación aparecen `110–125 g/día` y `16–17 %` de proteína. La revisión detectó que la fuente editorial actual no explica esos rangos en el mismo contexto; deben vincularse a una procedencia, línea/etapa y condiciones concretas, o retirarse tras revisión editorial. No se modifican en esta fase.
- La afirmación de que el alimento supone `60–80 %` de los costes requiere aclarar qué costes entran en el denominador y comprobar que la referencia citada respalde ese rango.
- La relación agua/pienso figura como aproximadamente el doble y como unos `2 l/kg`; hay que conservar unidad, variabilidad y carácter orientativo de la fuente. El agua medida desde depósito puede incluir fugas y no equivale necesariamente a agua bebida.
- Hay una discrepancia en postura: la fuente de registros calcula `47/66 = 71,2 %` incluyendo huevos producidos y deja 1 roto fuera de los 46 enteros; el HTML calcula `46/66 ≈ 70 %`. Antes de corregirla hay que fijar qué representa el indicador y qué cuenta la columna «Huevos».
- Mantener separados los rangos de espacio según sistema interior/exterior y las cifras de calculadora por sistema. Las cantidades de los casos económicos y los valores precargados son escenarios; no se deben presentar como datos de granja ni precios locales.

## Vacíos y próximos datos a resolver

- Resolver la paridad entre fuentes Markdown y HTML en la guía de bebederos y armonizar el numerador/definición del indicador de puesta antes de añadir más enlaces a esos contenidos.
- Documentar una metodología replicable para consumo, puesta, huevos descartados y costes por periodo, con unidad, población, fechas y límites; actualmente el inventario confirma ejemplos o herramientas, no una serie de resultados de campo validada.
- Para obligaciones, costes y escalas concretas, completar la lectura con la ficha por país y actividad de la Fase 2 cuando esté revisada/fusionada. No convertir reglas de un país en consejo universal.

## Fuentes internas comprobadas

Fuentes de artículo: `_articulos/2026-11-09-empezar-con-10-gallinas-ponedoras.md`, `_articulos/2026-10-23-alimentacion-gallinas-ponedoras.md`, `_articulos/2026-11-09-alimentacion-gallinas-por-etapas.md`, `_articulos/2026-11-09-agua-gallinas-ponedoras-bebederos.md`, `_articulos/2026-11-13-agua-gallinas-ponedoras.md`, `_articulos/2026-10-29-registros-granja-avicola.md`, `_articulos/2026-11-21-coste-mantener-10-gallinas.md` y `_articulos/2026-11-09-cuanto-cuesta-producir-docena-huevos.md`. Herramientas/documentación: `hoja-registro-puesta.html`, `calculadora.html`, `calculadoras.html`, `js/calculadora.js`, `js/calculadoras.js` y `_fuentes/registros-granja/REVISION.md`.

**Estado:** mapa y enlaces contextuales acotados a recursos ya publicados. No se modificaron cifras, fórmulas, recomendaciones de manejo ni obligaciones legales.
