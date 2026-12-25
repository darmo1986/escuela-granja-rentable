# Fase 1 del plan de competencia: mapa de rutas de lectura

**Fecha de corte:** 20-12-2026 · **Estado:** mapa editorial para revisión; no cambia las páginas públicas.
**Base revisada:** `origin/main`, commit `e60713e97b224dbdac561260bcdff9efb0e225ce`.

## Alcance y criterios

Este mapa organiza páginas HTML y herramientas que existen en el commit de `main` citado. No confirma que ese commit coincida con producción, que cada URL esté indexada ni que las cifras agregadas de Search Console correspondan a una especie o página. Los artículos en `_articulos/` sin página HTML equivalente y los cambios en PRs abiertos se marcan aparte; no se tratan como parte de la ruta publicada.

Las palabras **autoconsumo/familiar**, **lote pequeño** y **comercial / gran escala** son etiquetas de orientación editorial, no categorías legales ni umbrales productivos. Solo se asignan cuando el recurso las declara de forma explícita. No se deducen capacidades, densidades, requisitos regulatorios, rendimientos ni recomendaciones veterinarias. La ruta de codornices permanece específica de esa especie; no traslada automáticamente indicaciones de gallinas o pollos.

No se crean páginas de especie nuevas ni se enlaza a tienda, afiliación, ebooks o contenido de venta. Las rutas sugeridas son secuencias de lectura, no una afirmación de que los recursos ya formen un itinerario enlazado completo.

## Resultado ejecutivo

| Especie | Entrada de lectura en `main` | Herramienta/registro existente | Cobertura de escala explícita | Vacío principal |
|---|---|---|---|---|
| Ponedoras | [Artículos de gallinas ponedoras](../blog/gallinas-ponedoras.html) | [Hoja semanal de puesta](../hoja-registro-puesta.html), [app de gallinas](../app-gallinas/) y [datos del lote](../datos-del-lote/) | La categoría se orienta a granjas pequeñas; una guía de inicio usa diez gallinas y contempla el uso familiar. No define un umbral de autoconsumo o pequeño lote. | No hay un recorrido integral etiquetado para ampliar a escala comercial ni límites de tamaño verificados. |
| Pollos de engorde | [Artículos de pollos de engorde](../blog/pollos-de-engorde.html) | [Registro de pollos para Android](../app.html#registro-pollos), [descargas y hojas de registro](../descargas/) y [datos del lote](../datos-del-lote/) | La categoría se describe para granjas pequeñas. Los recursos de registro no fijan una escala normativa. | Falta una guía HTML de cierre de lote y un recorrido de escala mayor publicado en `main`. |
| Codornices | [Cuidados de codornices](../blog/cuidados-codornices.html) | [Registro para huevos](../app-codornices/huevos/) y [registro para carne](../app-codornices/carne/) | El contenido de inicio menciona autoconsumo y pequeños lotes, sin definir un número que marque cada escala. | La ruta de carne cuenta con registro, pero no con una guía HTML de manejo de engorde; no hay un itinerario comercial definido. |

## 1. Ponedoras

**Punto de entrada:** el hub [Gallinas ponedoras](../blog/gallinas-ponedoras.html) ya agrupa los artículos de la especie y se describe como material para granjas pequeñas. Para una primera lectura, conviene empezar por [Cómo empezar con 10 gallinas ponedoras](../blog/empezar-con-10-gallinas-ponedoras.html). La referencia a diez aves es el alcance de ese artículo, no una definición legal ni un límite universal de autoconsumo.

| Etapa de lectura | Secuencia sugerida con páginas de `main` | Escala y límite de lo que puede afirmarse |
|---|---|---|
| Inicio y preparación | [Empezar con 10 gallinas](../blog/empezar-con-10-gallinas-ponedoras.html) → [criar pollitos durante los primeros 30 días](../blog/criar-pollitos-30-dias.html) → [levante de pollitas](../blog/levante-pollitas-0-18-semanas.html). | El primer artículo incluye contexto familiar; el hub habla de granjas pequeñas. No hay una página separada que establezca umbrales de autoconsumo o pequeño lote. |
| Transición a la puesta | [Alimentación por etapas](../blog/alimentacion-gallinas-por-etapas.html) → [primer huevo de las pollitas](../blog/primer-huevo-pollitas-que-esperar.html) → [fotoperiodo de ponedoras](../blog/fotoperiodo-gallinas-ponedoras.html). | Orden temático de lectura; no fija una edad, ración ni resultado esperado en este mapa. |
| Rutina de manejo | [Alimentación de ponedoras](../blog/alimentacion-gallinas-ponedoras.html), [agua y bebederos](../blog/agua-gallinas-ponedoras-bebederos.html), [nidos](../blog/nidos-gallinas-ponedoras.html) y [por qué puede bajar la puesta](../blog/por-que-mis-gallinas-no-ponen-huevos.html). | Recursos sobre aspectos concretos; no sustituyen una evaluación veterinaria ni conforman por sí solos una pauta profesional integral. |
| Registro y revisión | [Qué anotar en la granja](../blog/registros-granja-avicola.html) → [hoja semanal de puesta](../hoja-registro-puesta.html) o [app de gallinas](../app-gallinas/). La herramienta [datos del lote](../datos-del-lote/) sirve como apoyo adicional para cálculos/fichas, no como historial automático. | La hoja y la app permiten organizar datos; sus funciones no definen capacidad productiva ni escala comercial. |
| Ampliación de escala | Usar los recursos de registro anteriores como base documental antes de plantear una ruta de ampliación. | En `main` no se encontró una secuencia completa, específica de ponedoras y clasificada como pequeña → comercial. No inferir un punto de corte. |

**Conexiones observadas:** el hub enlaza a artículos de inicio, recría, primer huevo, registros, alimentación y renovación de lotes. La hoja semanal enlaza a registros y a artículos de puesta/alimentación; la app sirve para registros individuales y de grupo. No se comprobó un itinerario visible y ordenado que conecte todas estas etapas desde un único punto de entrada.

## 2. Pollos de engorde

**Punto de entrada para manejo:** [Artículos de pollos de engorde](../blog/pollos-de-engorde.html). Debe distinguirse de [Pollos de engorde: fichas de líneas genéticas](../pollos-engorde.html), que funciona como catálogo de genética y no como guía general de manejo. El menú enlaza al catálogo, lo que puede confundir la entrada de alguien que busca primero cómo organizar la crianza.

| Etapa de lectura | Secuencia sugerida con páginas de `main` | Escala y límite de lo que puede afirmarse |
|---|---|---|
| Inicio y pollito | [Artículos de engorde](../blog/pollos-de-engorde.html) → [criar pollitos durante los primeros 30 días](../blog/criar-pollitos-30-dias.html) → [pienso iniciador para pollitos](../blog/pienso-iniciador-pollitos.html). | El artículo inicial de pollitos no es exclusivo de pollos de engorde; el mapa lo enlaza por etapa, no como recomendación específica de genética. |
| Alimentación, agua y ambiente | [Alimentación de pollos por fases](../blog/alimentacion-pollos-engorde-fases.html) → [agua y bebederos](../blog/agua-pollos-engorde-bebederos-manejo.html) → [frío y manejo](../blog/frio-pollos-engorde-calor-manejo.html). | Los artículos tratan aspectos concretos; el mapa no reproduce cifras ni protocolos. |
| Seguimiento del lote | [Peso y seguimiento](../blog/peso-pollos-engorde-seguimiento.html) → [conversión alimenticia](../blog/conversion-alimenticia-pollos-engorde.html) → [densidad](../blog/densidad-pollos-engorde-metro.html), revisando el contexto y las fuentes de cada artículo. | La categoría describe orientación a granjas pequeñas. El título de un artículo no constituye un umbral normativo ni una recomendación aplicable a cualquier instalación. |
| Registro y cierre | [Datos del lote](../datos-del-lote/) → [registro de pollos para Android](../app.html#registro-pollos) o [hojas de descarga](../descargas/). | Las herramientas ayudan a registrar y calcular; no reemplazan requisitos locales ni definen un tamaño de lote. No se localizó una guía HTML específica de cierre de lote en `main`. |
| Ampliación de escala | Mantener la secuencia de registros y comprobar fuentes locales en un tramo posterior antes de desarrollar una ruta de escala mayor. | No se halló una ruta publicada que identifique una escala comercial o una transición universal de pequeño a comercial. |

**Conexiones observadas:** la categoría contiene enlaces a agua, frío, peso, densidad y otros artículos de engorde. `app.html#registro-pollos` describe una aplicación Android; la descarga asociada está en el repositorio. `datos-del-lote/` incorpora cálculos y una ficha imprimible. La página [Pollos de engorde](../pollos-engorde.html) debe mantenerse identificada como catálogo de líneas, no confundirse con el hub de manejo.

**Material no incluido como página de lectura:** `_articulos/2026-12-16-cierre-lote-pollos-salidas-parciales.md`, `_articulos/2026-12-16-consumo-agua-pollos-contador-fugas.md` y `_articulos/2026-12-16-energia-metabolizable-piensos-pollos-engorde.md` están presentes como fuentes Markdown pero no tienen página HTML correspondiente en el `main` revisado. En particular, la fuente de cierre de lote está marcada como borrador/noindex; no se enlaza como contenido publicado.

## 3. Codornices

**Punto de entrada:** [Cuidados de codornices](../blog/cuidados-codornices.html) es el hub temático. Para una introducción seguida, puede abrirse [Criar codornices desde cero](../blog/criar-codornices-desde-cero.html), que enlaza con temas de la especie. La navegación separa claramente dos objetivos de registro —huevos y carne—; eso no equivale a dos escalas de explotación.

| Etapa de lectura | Secuencia sugerida con páginas de `main` | Escala y límite de lo que puede afirmarse |
|---|---|---|
| Inicio y primera semana | [Criar codornices desde cero](../blog/criar-codornices-desde-cero.html) → [primeros siete días](../blog/codornices-primeros-siete-dias.html). | La guía de inicio menciona autoconsumo/lotes pequeños, pero no establece umbrales de aves. |
| Alojamiento y rutina | [Alojamiento seguro](../blog/codornices-alojamiento-seguro.html) → [calor, frío y ventilación](../blog/codornices-calor-frio-ventilacion.html) → [alimentación por etapas](../blog/codornices-alimentacion-por-etapas.html) → [agua y bebederos](../blog/codornices-agua-bebederos.html) → [limpieza de cama](../blog/codornices-limpieza-cama.html). | La secuencia mantiene el foco en codornices; no toma recomendaciones de pollos o gallinas como sustituto. |
| Bioseguridad y convivencia | [Cuarentena y bioseguridad](../blog/codornices-cuarentena-bioseguridad.html) → [grupos, picaje y refugios](../blog/codornices-grupos-picaje.html). | Lecturas por tema, sin añadir normas, tratamientos ni densidades. |
| Puesta y recogida de huevos | [Codornices ponedoras](../blog/codornices-ponedoras-cuidados.html) → [recoger y conservar huevos](../blog/huevos-codorniz-recoger-limpiar-conservar.html) → [codornices que no ponen](../blog/codornices-no-ponen-causas.html) → [registro para huevos](../app-codornices/huevos/). | Es la ruta de producto con artículos y una herramienta de registro enlazados. La app no fija una escala ni sustituye la revisión técnica del contenido. |
| Carne y seguimiento | [Registro para carne](../app-codornices/carne/). | El registro permite documentar el lote; no se encontró una guía HTML dedicada de manejo de codorniz de engorde en el `main` revisado. No completar ese vacío con pautas de otras especies. |
| Ampliación de escala | Mantener explícito el propósito (huevos o carne) y registrar el lote; marcar los pasos de ampliación como pendientes de contenido y verificación. | No hay una ruta HTML comercial ni un umbral de escala publicado que pueda afirmarse con esta línea base. |

**Conexiones observadas:** el hub enlaza a las guías de primera semana, alojamiento, ambiente, alimentación, agua, higiene, bioseguridad, puesta y observación. [La app para huevos](../app-codornices/huevos/) y [la app para carne](../app-codornices/carne/) guardan registros de forma local y tienen alcance distinto; no forman un sistema sincronizado único.

**Material no incluido como página de lectura:** existen fuentes Markdown para `_articulos/2026-12-16-codorniz-japonesa-comparar-tandas-incubacion.md`, `_articulos/2026-12-16-codorniz-japonesa-peso-engorde.md` y `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md`, pero no páginas HTML equivalentes en el `main` revisado. Por tanto, se dejan fuera de las rutas propuestas hasta que exista y se verifique su publicación.

## Cruces internos y mejoras de navegación que muestra el mapa

`guias.html` ya reúne enlaces sueltos a herramientas, artículos de engorde y cuidados/registro de codornices. Los tres hubs del blog agrupan artículos por tema y enlazan entre páginas, pero la secuencia por etapas y la escala no aparecen como una única ruta evidente. La hoja de puesta y las apps ofrecen registros, aunque no todos los recursos enlazan de regreso a un hub de especie o al artículo de contexto correspondiente.

La relación de enlaces a considerar en una implementación posterior es:

| Entrada | Debería llevar a | Retorno que debería poder seguirse |
|---|---|---|
| Hub de ponedoras | Inicio/recría → transición → manejo → registro de puesta/app. | Artículos clave y hoja/app hacia el hub de ponedoras. |
| Hub de manejo de engorde | Arranque → agua/alimentación/ambiente → seguimiento → ficha/registro del lote. Mantener el catálogo genético como ruta distinta. | Artículos de peso/conversión y herramientas de registro hacia el hub de manejo. |
| Hub de codornices | Inicio/primera semana → alojamiento/rutina → ruta de huevos o ruta de carne. | Artículos y ambas apps hacia el hub, identificando claramente el objetivo de cada app. |
| `guias.html` | Tres entradas visibles a las rutas temáticas y a sus herramientas principales, sin crear páginas duplicadas. | Cada hub debería permitir volver al índice general de guías. |

Estas son relaciones para una revisión editorial posterior; no se afirma que todas estén implementadas hoy. La fase actual documenta el mapa, no cambia la navegación ni los artículos.

### Enlaces preexistentes que no se usan como destinos de la ruta

La revisión de `guias.html` detectó dos enlaces a páginas HTML que no existen en el `main` examinado: `blog/gallina-clueca-quitar-cluequez.html` y `blog/ventilacion-amoniaco-gallinero.html`. Hay fuentes Markdown bajo `_articulos/`, pero no HTML equivalente en esta base; por eso no se enlazan en las rutas recomendadas. También se encontró en `app.html` el enlace `app-gallinas/#guia`, cuyo destino no contiene el ancla `guia`. Se deja constancia para una corrección separada; estos defectos no se modificaron en la Fase 1.

## Recursos relacionados que siguen solo en PR

Al 20-12-2026, los PR [#803](https://github.com/darmo1986/escuela-granja-rentable/pull/803) (equipamiento), [#804](https://github.com/darmo1986/escuela-granja-rentable/pull/804) (saltos de escala) y [#805](https://github.com/darmo1986/escuela-granja-rentable/pull/805) (enlazado interno/SEO) estaban abiertos contra `main`. Se registran como cambios pendientes de revisión; no forman parte de las rutas confirmadas en este documento. No se modificaron ni fusionaron.

También permanecen intactos el PR [#822](https://github.com/darmo1986/escuela-granja-rentable/pull/822) de Fase 0 y los demás PRs abiertos. El sitemap o la presencia de un archivo en el repositorio no demuestran por sí solos publicación, despliegue o indexación.

## Comprobaciones y límites

- Se verificó la existencia en `main` de las páginas de entrada, artículos y herramientas enlazadas en las tres rutas.
- Se validaron los 64 destinos Markdown de este mapa: no se encontraron rutas o fragmentos rotos. Los enlaces preexistentes señalados arriba no forman parte del mapa.
- Se identificaron y excluyeron los recursos Markdown sin HTML equivalente, sin presentarlos como artículos publicados.
- La clasificación de escala no asigna umbrales numéricos ni obligaciones legales.
- No se añadieron normas, precios, densidades, dosis clínicas, afirmaciones de resultados ni consejos veterinarios.
- No se usaron métricas de Search Console por URL; las cifras disponibles siguen siendo agregadas y no se atribuyen a estas especies.
- No se modificó código ni contenido educativo del sitio, ni PRs anteriores; no se fusionó nada ni se envió solicitud de AdSense.

**Siguiente paso del plan:** con este mapa revisado, la fase posterior puede auditar enlaces de entrada/salida por ruta y proponer cambios pequeños y verificables, manteniendo fuera los activos que sigan solo en PR.
