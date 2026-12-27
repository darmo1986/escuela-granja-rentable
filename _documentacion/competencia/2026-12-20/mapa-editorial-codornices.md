# Mapa editorial — codornices

**Fase:** 3 del plan de competencia
**Base auditada:** `origin/main`, commit `888ff60f4ae99195e53965825ea0fd5763aa5535` (20-12-2026).
**Alcance:** inventario de rutas y fuentes locales; sin atribución de métricas de Search Console a URLs ni publicación de manuscritos.

## Pilar y recorrido

**Pilar de la serie:** [`/blog/cuidados-codornices.html`](../../../blog/cuidados-codornices.html).
**Entrada general:** [`/blog/criar-codornices-desde-cero.html`](../../../blog/criar-codornices-desde-cero.html), que ya conduce a la serie de cuidados y enlaza la app de registro de huevos.

| Etapa / necesidad | Guías publicadas en `main` | Recorrido editorial |
|---|---|---|
| Inicio y primera semana | [`criar-codornices-desde-cero`](../../../blog/criar-codornices-desde-cero.html), [`codornices-primeros-siete-dias`](../../../blog/codornices-primeros-siete-dias.html) | Identificar especie/objetivo, probar criadora, observar acceso a agua y alimento y organizar un registro inicial. |
| Agua y ambiente | [`codornices-agua-bebederos`](../../../blog/codornices-agua-bebederos.html), [`codornices-calor-frio-ventilacion`](../../../blog/codornices-calor-frio-ventilacion.html) | Revisar punto de bebida, fugas, sombra, lectura térmica, ventilación y respuesta observada; el agua desaparecida del depósito no equivale necesariamente a bebida. |
| Alimentación y alojamiento | [`codornices-alimentacion-por-etapas`](../../../blog/codornices-alimentacion-por-etapas.html), [`codornices-alojamiento-seguro`](../../../blog/codornices-alojamiento-seguro.html), [`codornices-limpieza-cama`](../../../blog/codornices-limpieza-cama.html) | Elegir por especie, etapa y destino; diseñar cierres, suelo, refugio, limpieza y acceso. No importar automáticamente fórmulas, densidades o equipos de gallinas/pollos. |
| Lote adulto y puesta | [`codornices-ponedoras-cuidados`](../../../blog/codornices-ponedoras-cuidados.html), [`codornices-no-ponen-causas`](../../../blog/codornices-no-ponen-causas.html), [`huevos-codorniz-recoger-limpiar-conservar`](../../../blog/huevos-codorniz-recoger-limpiar-conservar.html) | Contextualizar el recuento por número/edad de hembras, cambios de manejo y recogida; mantener separados los criterios de higiene y las reglas que aplican a otras especies. |
| Convivencia y salud | [`codornices-grupos-picaje`](../../../blog/codornices-grupos-picaje.html), [`codornices-cuarentena-bioseguridad`](../../../blog/codornices-cuarentena-bioseguridad.html), [`codornices-senales-enfermedad`](../../../blog/codornices-senales-enfermedad.html) | Observar grupo e incidencias y buscar asistencia veterinaria ante signos preocupantes; el material no sustituye diagnóstico ni protocolo clínico. |

## Enlaces de Fase 3

Se añadieron dos enlaces desde pasajes de manejo ya existentes hacia la guía pública [`codornices-agua-bebederos`](../../../blog/codornices-agua-bebederos.html):

1. En `_articulos/2026-11-13-codornices-primeros-siete-dias.md`, después de las comprobaciones de acceso al bebedero de polluelos.
2. En `_articulos/2026-11-13-codornices-calor-frio-ventilacion.md`, en la revisión de los puntos de bebida durante tiempo cálido.

Los destinos están publicados en `main`. No se trasladaron recomendaciones de pollos ni de gallinas, y no se modificó el hub HTML generado.

## Aplicaciones y cautela editorial

Existen las aplicaciones locales de registro [`app-codornices/huevos/`](../../../app-codornices/huevos/) y [`app-codornices/carne/`](../../../app-codornices/carne/). La guía general ya enlaza la de huevos. **No se añadió ningún enlace desde artículos públicos hacia las apps en esta rama:** ambas pantallas contienen actualmente un banner de ebook, y se respeta la instrucción de no introducir promoción comercial ni de ebooks. La app debe presentarse, cuando corresponda, como registro local, no como estudio ni resultado de explotación.

## Vacíos documentados

- Tres manuscritos de codorniz japonesa carecen de HTML público y están marcados `borrador: true`, `noindex: true`: `_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md`, `_articulos/2026-12-16-codorniz-japonesa-comparar-tandas-incubacion.md` y `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md`. No se enlazan ni se presentan como publicados.
- Falta una guía pública dedicada a peso/engorde, comparación de tandas/incubación y porcentaje de puesta por hembra-día. Las aplicaciones solo almacenan datos aportados por la persona usuaria; no son evidencia de rendimiento.
- No se localizó en este alcance un conjunto de datos propios validado con fechas, población, linaje, método, pérdidas y limitaciones. Los ejemplos de registro siguen siendo herramientas o ejemplos, no observaciones de Granja Rentable.
- Antes de recomendar densidad, dieta, calendario de incubación o desempeño, hace falta cotejar la especie/variedad, etapa, sistema y la fuente técnica correspondiente. Una recomendación para gallinas no debe tratarse como recomendación para codornices.
- En páginas y apps ya publicadas persisten elementos de ebooks/productos. No se agregaron ni alteraron aquí; cualquier enlace público nuevo hacia esas pantallas queda pendiente de una revisión que respete la prohibición de promoción.

## Fuentes internas comprobadas

`_articulos/2026-11-09-criar-codornices-desde-cero.md`, `_articulos/2026-11-13-codornices-primeros-siete-dias.md`, `_articulos/2026-11-13-codornices-agua-bebederos.md`, `_articulos/2026-11-13-codornices-calor-frio-ventilacion.md`, `_articulos/2026-11-13-codornices-alimentacion-por-etapas.md`, `_articulos/2026-11-13-codornices-alojamiento-seguro.md`, `_articulos/2026-11-13-codornices-ponedoras-cuidados.md`, `_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md`, `_articulos/2026-12-16-codorniz-japonesa-comparar-tandas-incubacion.md`, `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md`, `app-codornices/huevos/index.html` y `app-codornices/carne/index.html`.

**Estado:** mapa y dos enlaces entre guías públicas. No se modificaron cifras, protocolos clínicos, aplicaciones, borradores ni textos comerciales existentes.
