# Auditoría P2 de calidad editorial y cobertura

**Corte:** `origin/main` en `27469731bddbda0c5c07c431d8e536819eb478ee`, 28 de diciembre de 2026. El informe no declara resultados de tráfico, Search Console ni estados HTTP. Describe el árbol y el sitemap versionados en ese commit.

## Dictamen

El contenido de ponedoras, engorde y codornices tiene hubs y páginas temáticas con intenciones distintas; no hay base para concluir que una página sea de poco valor por su longitud. La revisión sí detecta dos solapes editoriales que conviene resolver sin fusionar todavía, un artículo sin enlace entrante en el HTML de `main` y diferencias concretas de cobertura regulatoria entre países.

En las 305 URL del sitemap, cada ruta pudo asociarse a un HTML local con título, descripción y canonical. El escaneo no encontró títulos, descripciones ni canonicals exactamente duplicados ni una meta `noindex` dentro de esas entradas. Esto describe el markup de `main`, no la respuesta del sitio desplegado.[1] [23]

No se aplicó una corrección de páginas. La discrepancia de la guía de renovación está en una PR abierta; el enlace entrante que falta en el HTML de una guía de ponedoras está en otra PR abierta; y las fichas de engorde están cubiertas por la PR #1026. Las propuestas que quedan requieren decisión editorial, publicación de fuentes manuscritas o revisión de la fuente que genera los hubs. El único archivo nuevo de esta entrega es este informe.

## Método y alcance

Se leyó el HTML real de las páginas candidatas y se cotejaron los destinos locales, las entradas del sitemap y los archivos fuente relevantes en el SHA indicado. La búsqueda de duplicados exactos se hizo sobre las 305 entradas de `sitemap.xml`. La revisión semántica se limitó a candidatas de ponedoras, engorde, codornices, hubs y normativa de los seis países solicitados.

No se hizo una petición HTTP al sitio, no se comprobó la renderización del JavaScript y no se abrió Search Console ni Google. Cuando falta un HTML en el árbol, el informe dice eso; no lo convierte en un 404 público. Las observaciones sobre normativa describen lo que el hub ofrece y sus límites declarados. No son una auditoría jurídica de vigencia.

## Inventario cualitativo por tipo de página

### Guías y hubs

| Página | Lectura actual | Dictamen y acción propuesta |
|---|---|---|
| `blog/gallinas-ponedoras.html` | Índice de 30 artículos con navegación por temas. Da acceso a piezas de agua, puesta, alimentación y manejo. | Funciona como hub. No consolidar con artículos individuales. Esperar la revisión de la PR #67, que toca este HTML y `blog/generar.py`, antes de proponer otra edición sobre su salida.[2] [21] |
| `blog/pollos-de-engorde.html` | Hub por artículos y pasos prácticos. Enlaza, entre otros, a agua para engorde y alimentación por fases. | Mantener separado de `pollos-engorde.html`: uno ordena artículos; el otro ordena las fichas genéticas. La PR #67 toca el hub y el generador; reevaluar los enlaces tras resolverla.[3] [21] |
| `pollos-engorde.html` | Hub de ocho fichas: Ross 708, Cobb 500, Arbor Acres Plus, Indian River, Hubbard Efficiency Plus, Hubbard Redbro/JA57, Sasso y Kuroiler. | Estructura y alcance claros. No consolidar con `/pollos/`: `pollos/index.html` tiene `noindex`, canonical al hub y redirección HTML a `pollos-engorde.html`, por lo que es un alias intencional, no una segunda ficha indexable.[4] |
| `blog/cuidados-codornices.html` | Hub de 16 artículos, con rutas de alimento, agua, alojamiento, higiene, puesta, crianza y bioseguridad. El HTML no enlaza directamente a las dos aplicaciones de registro que sí existen en el árbol y el sitemap. | No es un hub vacío. Propuesta: añadir enlaces contextuales a los registros de puesta y engorde, sin duplicar su funcionalidad, al revisar el generador que produce el hub.[5] [26] |
| `normativa-avicola/index.html` | Hub por países con fuentes enlazadas y notas de alcance. Incluye España, Colombia, Perú, Argentina, México y Estados Unidos, además de otros países.[6] | Es el punto de entrada existente para trámites. La cobertura por especie y escala es desigual; ver el mapa territorial. No añadir otra ficha general que repita sus advertencias. |
| `comparativas.html` | Hub con apartados para razas y equipamiento, preguntas frecuentes y enlaces a comparativas específicas. | Conservarlo como índice; no repetir dentro de él el contenido de las fichas. La PR #1026 incluye este archivo y debe revisarse antes de abrir otro cambio.[7] |
| `enfermedades.html` | Hub orientativo con entradas por síntoma, registro de observaciones, categorías y preguntas frecuentes. | Su función de orientación está clara y no debe sustituir las fichas de cada enfermedad. La PR #1026 también cambia este archivo; esperar su revisión antes de juzgar la cobertura restante.[8] |

### Fichas de pollos de engorde

Las ocho fichas describen líneas o tipos de pollo distintos y no deben fundirse en una sola página. La PR #1026 modifica las ocho fichas; los ajustes siguientes quedan diferidos hasta que se revise su versión y su solape con la base.[9]

| Ficha | Lectura página a página | Dictamen y mejora concreta |
|---|---|---|
| Arbor Acres Plus | Presenta características, alimentación, ventajas y límites, encaje, cuidados, preguntas y fuentes. | Estructura suficiente y diferenciada. Mantener; comprobar fuentes y consistencia después de #1026.[27] |
| Cobb 500 | Incluye manejo, producción, alimentación, comparación, cuidados y fuentes; aparecen dos encabezados de preguntas frecuentes. | Limpiar la repetición de FAQ y verificar si las listas de manejo reiteran el mismo punto. No borrar contenido útil hasta cotejar la ficha fuente y la PR #1026.[10] |
| Hubbard Efficiency Plus | Los encabezados `Producción orientativa del lote`, `Ventajas` y `Desventajas` aparecen más de una vez. | Consolidar cada sección repetida y mantener una sola explicación por tema, tras revisar #1026.[11] |
| Hubbard Redbro y JA57 | Una ficha conjunta declara ambas líneas. La estructura dedica apartados de ventajas y manejo principalmente a Redbro y advierte límites de evidencia. | No separar ni completar por inferencia. Aclarar qué dato corresponde a cada línea y dejar explícito dónde la fuente disponible no permite una comparación.[28] |
| Indian River | Incluye características, datos, alimentación/manejo, FAQ, aspecto, sensibilidad, encaje y fuentes. | No se detectó una repetición estructural semejante a Cobb/Hubbard. Mantener y revalidar referencias en la revisión de #1026.[29] |
| Kuroiler | Distingue propósito doble y trata producción de carne y de huevos, límites de evidencia y fuentes. | Mantener separado de los broilers blancos; su doble propósito cambia la intención de la ficha. Revisar referencias, no añadir cifras no citadas.[30] |
| Ross 708 | Incluye datos, cuidados, producción, manejo, errores, FAQ, fuentes y límites. | No se detectó duplicación de secciones equivalente a Cobb/Hubbard. Mantener y revalidar la correspondencia de cada cifra con su fuente.[31] |
| Sasso | Se presenta como línea de color/crecimiento lento y separa manejo, ventajas, límites y fuentes. | Mantener diferenciada de los broilers blancos. No hay motivo para consolidarla con Kuroiler o Redbro.[32] |

### Artículos y páginas con intención próxima

| Página | Lectura y relación | Dictamen y acción propuesta |
|---|---|---|
| `blog/agua-gallinas-ponedoras.html` | Trata consumo, elección y ubicación del bebedero, rutina diaria y señales de falta de agua. | Enfoque amplio de manejo diario. Mantenerlo como guía de rutina y enlazar con la guía más técnica de bebederos.[24] |
| `blog/agua-gallinas-ponedoras-bebederos.html` | Profundiza en tipos de bebedero, instalación, limpieza, calidad, pérdidas y registro. | Comparte temas de consumo/limpieza con la anterior, pero desarrolla selección y mantenimiento de equipo. Diferenciar introducción y alcance; no fusionar sin decidir qué contenido único conserva cada una.[12] |
| `blog/agua-verano-gallinas-calidad-cantidad.html` | Centra el contenido en medir el agua durante el calor y revisar ubicación, calidad y cantidad. | Intención estacional más acotada. Mantener como complemento, no como tercer duplicado; añadir enlaces cruzados con anclas que indiquen rutina de verano.[25] |
| `blog/cuantas-gallinas-para-30-huevos.html` | Resuelve una meta diaria de producción de huevos. El manuscrito enlaza a la guía de objetivo económico, pero el HTML de `main` todavía no contiene ese enlace. | Intención distinta. La PR #1011 abierta añade el enlace contextual desde esta página; no duplicarlo ni considerar el cambio incorporado hasta que llegue a `main`.[13] |
| `blog/cuantas-gallinas-necesito-vivir-huevos.html` | Calcula un objetivo económico con supuestos, costes y casos. Tiene título, descripción y canonical propios, pero no aparece en sitemap y la búsqueda estática del HTML de `main` no encontró enlace editorial entrante. | Mantener separada de la guía de 30 huevos: la pregunta y el método son diferentes. Tras #1011, decidir si debe incorporarse al sitemap y al índice temático. No hay conclusión de 404 ni de respuesta HTTP.[14] |
| `blog/renovar-lotes-ponedoras-pollos-engorde.html` | El título y la descripción se centran en ponedoras. El H1 y el texto incluyen también pollos de engorde. | Alinear título y descripción con el alcance real o acotar el cuerpo, con una decisión editorial. La PR #67 modifica exactamente este HTML; no tocarla en paralelo.[15] |

### Codornices: fuentes sin artefacto HTML de igual slug

En `origin/main` no hay HTML con estos slugs correspondientes a las fuentes Markdown. Se registra como ausencia de artefacto HTML en el árbol, no como un error HTTP ni como prueba de que no exista una ruta alternativa publicada.

| Fuente Markdown | Trabajo que falta antes de decidir publicación |
|---|---|
| `_articulos/2026-12-21-codornices-engorde-carne-ciclo-6-semanas-sacrificio.md` | Revisar fuentes, alcance educativo y pasos de engorde/sacrificio; decidir si se genera una página pública con slug propio. |
| `_articulos/2026-12-21-codornices-costes-reales-margen-huevos-estuche.md` | Revisar supuestos y fuentes de costes/margen. Si no hay referencias verificables para una cifra, dejarla fuera. |
| `_articulos/2026-12-21-codornices-requisitos-legales-venta-huevos-envasado.md` | Revisar cada jurisdicción y enlace oficial antes de convertirlo en guía pública; no trasladar requisitos de otro país. |

La página de cuidados de codornices enlaza a 16 artículos, pero no a `app-codornices/huevos/` ni a `app-codornices/carne/`. Ambas rutas tienen HTML, canonical autorreferenciado y entrada en el sitemap. Son utilidades existentes; el hub solo necesita explicar a qué registro lleva cada enlace, sin copiar sus funciones.[5] [16] [17]

## Cobertura por especie y país

La tabla resume lo que el hub de normativa desarrolla hoy. «Parcial» indica que el propio contenido deja una parte importante sin resolver o remite a consulta adicional. No certifica que la norma enlazada siga vigente ni sustituye la consulta a la autoridad competente.[6]

| Especie / actividad | España | México | Perú | EE. UU. | Argentina | Colombia |
|---|---|---|---|---|---|---|
| Ponedoras | **Avanzado, con límites locales.** Explica REGA, comunicación/autorización y capacidad por actividad/UGM; remite suelo y ambiente a autoridades locales. | **General.** Resume la NOM de huevo, pero no presenta un recorrido de registro de granja por escala o especie. | **Parcial.** Expone el procedimiento sanitario descrito por SENASA y deja abiertos vigencia aplicable, umbrales y condiciones de venta. | **Parcial.** Desarrolla la regla federal para huevos con cáscara bajo su ámbito; remite a reglas estatales/locales. | **Parcial.** Trata habilitación comercial, excepción de traspatio para autoconsumo y el cambio normativo de 2026; faltan pasos prácticos por escala y tipo de producción. | **Parcial.** Explica postura/levante y el alcance de la granja biosegura; mantiene una diferencia entre capacidad instalada e inventario que la propia página manda confirmar con ICA. |
| Pollos de engorde | **Base común cubierta.** La guía incluye engorde y capacidad/actividad; faltan pasos locales de suelo, actividad y ambiente. | **Hueco específico.** El hub no arma una ruta de registro y venta de pollo de engorde por escala. | **Hueco específico.** La página deja umbrales y venta pendientes y no desarrolla una ruta propia para engorde. | **Hueco específico en el hub.** No hay un recorrido estatal/local de permisos de producción de carne de pollo. | **Parcial.** Existe una ruta general de habilitación comercial avícola, sin desglose operativo por escala y engorde. | **Parcial.** Se cita por separado la norma de engorde, pero no se desarrolla un recorrido paso a paso para esa actividad. |
| Codornices | **Base explícita.** El texto incluye codornices de carne y huevos en las actividades y remite a la tabla de capacidad por especie. | **Hueco práctico.** La referencia a aves domésticas para consumo no se convierte en una ruta de crianza/venta de codorniz por escala. | **Hueco práctico.** El tratamiento es genérico y el propio hub deja umbrales y condiciones de venta pendientes. | **Hueco.** La sección trata huevos con cáscara y no ofrece una ruta de producción/venta para carne de codorniz. | **Hueco específico.** La habilitación avícola se presenta de forma general; el hub no separa requisitos de codorniz por carne o huevos. | **Hueco específico.** El hub desarrolla postura/levante y remite a engorde, pero no construye una ruta práctica para codornices. |

### Lectura transversal de cobertura

Ponedoras es el tema con mayor red de guías: hay hubs, artículos de rutina, agua, alimentación, reposición y cálculos con objetivos diferentes. Las prioridades son la coherencia de metadatos de renovación y el enlace/discoverabilidad de la guía de objetivo económico, no fusionar artículos solo por compartir gallinas o huevos.[2] [13] [14] [15]

Engorde tiene ocho fichas y un hub propio. Su principal trabajo editorial verificable es eliminar repeticiones dentro de Cobb 500 y Hubbard Efficiency Plus, revisar la separación de Redbro/JA57 y reforzar las rutas país/especie donde el hub normativo no ofrece instrucciones prácticas.[9] [10] [11]

Codornices cuenta con un hub de 16 artículos y dos registros publicados para puesta y engorde. Los vacíos más claros son las tres fuentes sin HTML equivalente y la falta de enlaces del hub a las dos aplicaciones. No se debe presentar la falta de archivo como fallo del servidor.[5] [16] [17] [18] [19] [20]

## Cambios aplicados, solapes y propuestas priorizadas

### Cambios aplicados

Solo se añadió este informe. No se modificó ninguna página, ficha, artículo, aplicación ni sitemap. No se cambió contenido comercial, no se escribió contenido nuevo de normativa y no se hizo una consolidación editorial.

### Por qué no se parcheó una página

- La guía de renovación y los hubs de ponedoras/engorde aparecen en la PR abierta #67. Esa PR también modifica `blog/generar.py`, por lo que editar su salida ahora puede crear divergencia con la fuente que la compone.[15] [21]
- La PR #1011 modifica `blog/cuantas-gallinas-para-30-huevos.html` y añade el enlace entrante a la guía de objetivo económico. Esperar su revisión evita duplicar o contradecir ese cambio.[13]
- La PR #1026 modifica las ocho fichas de engorde y los hubs `comparativas.html` y `enfermedades.html`. Reescribir secciones o navegación antes de revisar su resultado causaría solape.[9]
- La ausencia de HTML para los manuscritos de codorniz exige una decisión de publicación y revisión de fuentes; no es una reparación mecánica.
- Los artículos de agua tienen áreas compartidas, pero definir su diferenciación requiere una decisión editorial. No se fusionaron.
- El path destino de este informe se comprobó frente a la lista paginada de PR abiertas y no aparece en sus archivos modificados. La PR #1191 y las PR previas quedan intactas.[22]

### Orden recomendado para los siguientes tramos

| Orden | Trabajo | Condición de entrada |
|---|---|---|
| 1 | Revisar #1011. Después, comprobar en `main` que el enlace a la guía económica aparece una sola vez y decidir su inclusión en sitemap e índices editoriales. | No repetir su enlace mientras siga abierta; el sitemap no se edita en este informe. |
| 2 | Revisar #67 y volver a leer la salida de hubs y la guía de renovación sobre el commit resultante. | Comparar el HTML generado con la fuente antes de tocar categorías o metadatos. |
| 3 | Revisar #1026 y cotejar, ficha por ficha, Cobb 500, Hubbard Efficiency Plus y Redbro/JA57; revisar también los cambios de `comparativas.html` y `enfermedades.html`. | No ejecutar cambios paralelos en esos archivos. |
| 4 | Triage de las tres fuentes Markdown de codornices. Publicar solo artículos con fuentes citadas y alcance comprobable; después enlazarlos desde el hub si procede. | No prometer rutas ni afirmar 404 antes de comprobar el despliegue. |
| 5 | Diferenciar la guía diaria de agua, la guía de equipos y la guía de verano con introducciones y enlaces cruzados concretos. | Mantener páginas separadas salvo que una comparación de secciones demuestre que una queda sin contenido propio. |
| 6 | Preparar bloques país/especie para México, Perú, Estados Unidos, Argentina y Colombia, y completar en España solo lo que pueda apoyarse en fuentes oficiales locales. | Verificar las fuentes oficiales por jurisdicción en el tramo correspondiente; no inventar umbrales ni trasladar reglas. |

La fusión editorial de los artículos de ácaros permanece diferida y no se vuelve a proponer aquí. No se envió la solicitud de AdSense. Este informe tampoco da un dictamen de aceptación o rechazo.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/sitemap.xml "Sitemap en el corte auditado"
[2]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/gallinas-ponedoras.html "Hub de artículos de gallinas ponedoras"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/pollos-de-engorde.html "Hub de artículos de pollos de engorde"
[4]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/index.html "Alias de la ruta pollos"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/cuidados-codornices.html "Hub de cuidados de codornices"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/normativa-avicola/index.html "Hub de normativa por país"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/comparativas.html "Hub de comparativas"
[8]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/enfermedades.html "Hub de enfermedades"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/1026 "PR abierta que modifica las fichas de pollos y hubs educativos"
[10]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/cobb-500.html "Ficha Cobb 500 en el corte auditado"
[11]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/hubbard-efficiency-plus.html "Ficha Hubbard Efficiency Plus en el corte auditado"
[12]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/agua-gallinas-ponedoras-bebederos.html "Guía de bebederos y limpieza para ponedoras"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/1011 "PR abierta que enlaza la guía de objetivo económico"
[14]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/cuantas-gallinas-necesito-vivir-huevos.html "Guía de gallinas para un objetivo económico"
[15]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/renovar-lotes-ponedoras-pollos-engorde.html "Guía de renovación de lotes"
[16]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/app-codornices/huevos/index.html "Registro de puesta de codornices"
[17]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/app-codornices/carne/index.html "Registro de engorde de codornices"
[18]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/_articulos/2026-12-21-codornices-engorde-carne-ciclo-6-semanas-sacrificio.md "Fuente de codornices para engorde y carne"
[19]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/_articulos/2026-12-21-codornices-costes-reales-margen-huevos-estuche.md "Fuente de costes de huevos de codorniz"
[20]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/_articulos/2026-12-21-codornices-requisitos-legales-venta-huevos-envasado.md "Fuente de requisitos de venta de huevos de codorniz"
[21]: https://github.com/darmo1986/escuela-granja-rentable/pull/67 "PR abierta de SEO, hubs internos y títulos"
[22]: https://github.com/darmo1986/escuela-granja-rentable/pull/1191 "PR abierta de auditoría OG y medios"
[23]: https://github.com/darmo1986/escuela-granja-rentable/commit/27469731bddbda0c5c07c431d8e536819eb478ee "Commit base de la auditoría"
[24]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/agua-gallinas-ponedoras.html "Guía general de agua para gallinas"
[25]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/agua-verano-gallinas-calidad-cantidad.html "Guía de agua para gallinas en verano"
[26]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/blog/generar.py "Generador de páginas del blog"
[27]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/arbor-acres-plus.html "Ficha Arbor Acres Plus"
[28]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/hubbard-redbro-ja57.html "Ficha Hubbard Redbro y JA57"
[29]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/indian-river.html "Ficha Indian River"
[30]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/kuroiler.html "Ficha Kuroiler"
[31]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/ross-708.html "Ficha Ross 708"
[32]: https://github.com/darmo1986/escuela-granja-rentable/blob/27469731bddbda0c5c07c431d8e536819eb478ee/pollos/sasso.html "Ficha Sasso"
