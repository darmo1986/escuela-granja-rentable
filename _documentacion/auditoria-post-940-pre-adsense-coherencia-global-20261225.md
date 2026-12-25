# Auditoría post-#940: inventario y coherencia global pre-AdSense

**Tramo 1 · Documento de revisión**
**Fecha:** 25 de diciembre de 2026
**Base de código:** `origin/main` en `9bfcf68de15c77277424f49117567626b52ef548`
**Alcance:** revisión documental únicamente. No se modifican páginas del sitio ni PRs anteriores; no se envía una solicitud de AdSense.

## Resumen ejecutivo

La auditoría distingue entre el contenido ya integrado en `main`, los cambios que siguen en PR abiertas y el sitio público observado el 25 de diciembre. Es importante no mezclar esos tres estados: las PR abiertas no se cuentan como arreglos aplicados a `main`, y siete rutas que el cotejo local consideró ausentes sí respondieron al abrirlas en `granjarentable.com`. Por tanto, no las presento como 404 públicos: el hallazgo es una discrepancia entre el árbol local de `main` y lo servido en producción que conviene reconciliar.

En la instantánea de `main` hay **775 archivos HTML** y **302 URLs en el sitemap**. Las 302 rutas se corresponden con archivos locales; una comprobación inicial de la portada la marcó por una normalización de `/` a `/index.html`, pero `index.html` sí existe. No se confirmó un conjunto de páginas editoriales huérfanas por el solo hecho de tener pocos enlaces entrantes. El recuento bruto incluye plantillas, herramientas, rutas archivadas y páginas de otra naturaleza, y no es una lista de páginas editoriales que deban enlazarse.

En las URLs del sitemap no se detectaron títulos duplicados ni descripciones duplicadas. Sí se observan dos asuntos canónicos: `criaderos.html` no tiene canonical en la base revisada —ya cubierto por la PR abierta #927, que está en conflicto— y tres páginas de calculadoras comparten canonical hacia `calculadoras.html`, caso que parece una familia de alias pero requiere confirmar la intención antes de cambiarlo. La descripción duplicada que aparece en el análisis afecta dos páginas de catálogo comercial, fuera del trabajo editorial de este informe; no se propone acción sobre ellas.

Las mejoras de contenido y navegación con evidencia más clara son: precisar el alcance geográfico de una meta descripción sobre Newcastle; alinear cifras de puesta de razas entre una comparativa y sus propias fichas; corregir una meta descripción del pilar de engorde que enumera siete elementos cuando el hub presenta ocho fichas; y añadir enlaces contextuales concretos desde los pilares de engorde, ponedoras y codornices. La intervención en `enfermedades.html` queda expresamente supeditada a revisar la PR #1026, que ya modifica ese portal.

La guía de Google aconseja contenido original y útil, navegación fácil de usar y una experiencia clara y funcional; no establece un umbral universal de palabras ni garantiza la aprobación de una solicitud.[1] La longitud que aparece en este documento es una señal de revisión contextual, no un criterio automático para declarar una página de poco valor.

## 1. Método, límites y lectura correcta del inventario

La revisión parte del árbol local de `main` y del sitemap en la referencia indicada arriba, comprueba títulos, descripciones, canonical, enlaces internos y contenido visible capturado estáticamente, y coteja con páginas públicas cuando era necesario resolver un falso positivo. También se revisaron PR abiertas para separar cobertura declarada de cambios ya integrados. No se accedió a Search Console ni se inició sesión en Google.

El texto visible capturado estáticamente puede no representar lo que añade JavaScript al cargar una página. Por esa razón, una etiqueta, resultado de búsqueda, tarjeta o herramienta dinámica no se declara ausente sin verificar su funcionamiento. Los conteos de palabras son orientativos y no prueban por sí solos que una página sea pobre; esto es especialmente importante en hubs, fichas generadas y herramientas.

Las prioridades geográficas de esta propuesta aplican a la audiencia indicada por el proyecto —España, México, Perú, Estados Unidos, Argentina y Colombia— como alcance editorial de español neutral. No se dispone en este análisis de métricas actuales por país que permitan afirmar diferencias de tráfico o demanda. Cualquier requisito legal, sanitario o productivo local que se añadiera más adelante necesitaría una fuente oficial específica del país; no se extrapolan normas ni cifras entre jurisdicciones.

## 2. Inventario de huérfanas, páginas ligeras y metadatos

### 2.1 Páginas huérfanas o con pocos enlaces

**No se confirma aquí una página editorial huérfana que deba recibir un enlace a ciegas.** El listado bruto de 135 rutas con cero enlaces entrantes contiene 404, archivos de catálogo, plantillas, utilidades y otras rutas que no son páginas editoriales indexables de la misma clase. Un número bajo de enlaces tampoco basta para declarar una página huérfana.

Hay, sin embargo, una discrepancia concreta que requiere revisar sincronización de la fuente y del HTML: el manuscrito `_articulos/2026-11-03-cuantas-gallinas-para-30-huevos.md` incluye un enlace a `blog/cuantas-gallinas-necesito-vivir-huevos.html`, pero el archivo local `blog/cuantas-gallinas-para-30-huevos.html` de `main` no refleja ese enlace en la búsqueda estática. La página pública de referencia sí lo muestra y el destino carga. Por ello, no se clasifica el destino como huérfano público; la acción futura es verificar que el proceso reproducible de generación conserve el enlace en `main` después de una compilación completa.

### 2.2 Páginas cortas que merecen revisión contextual

| Página | Observación en la instantánea revisada | Interpretación y acción propuesta |
|---|---|---|
| `pollos-engorde.html` | Unas 398 palabras estáticas; funciona como hub con ocho fichas y numerosos accesos entrantes. | No llamarla “pobre” por extensión. Sí hay un defecto puntual en su meta descripción: anuncia ocho fichas, pero enumera siete y omite Hubbard Redbro y JA57. Corregir solo la descripción, manteniendo el hub como puerta de navegación. |
| `comparativas.html` | Unas 57 palabras en la instantánea previa a la PR #1026. | Página hub ya en intervención mediante #1026. No duplicar ni evaluar el resultado antes de que se revise el conflicto y se integre. Después comprobar que ordene y enlace recursos propios sin copiar el contenido de cada destino. |
| `enfermedades.html` | Unas 245 palabras en la instantánea previa a la PR #1026; los accesos visibles observados apuntaban a tres fichas internas. | #1026 modifica `enfermedades.html` y `js/enfermedades.js`. Esperar esa revisión; luego comprobar navegación visible y funcional, y solo si persiste el hueco valorar enlaces contextuales a guías especializadas. No suponer que los resultados dinámicos faltan. |
| `pollos/indian-river.html` | Era ligera en el snapshot anterior. | La PR #1053 ya se fusionó y amplió esta ficha. No queda como pendiente de contenido ligero en la base actual. La PR #1026 también la incluye y está conflictiva: su resultado debe revisarse contra el contenido ya integrado para evitar revertirlo o duplicarlo. |
| `blog/cuidados-codornices.html` | El texto de la tarjeta usa la etiqueta «Lectura corta», aunque el destino se presenta como guía amplia de inicio, alojamiento, alimentación, incubación y costes. | Ajuste semántico de la etiqueta (por ejemplo, «Guía paso a paso») o retirarla si no existe un criterio de duración coherente. No hay PR identificada que cubra específicamente esta etiqueta. |

No se seleccionan otras páginas como “contenido pobre” solo por estar por debajo de un número de palabras. Por ejemplo, `pollos/indian-river.html` ya cambió en `main`, y los accesos de herramientas, páginas legales o catálogos no deben confundirse con artículos editoriales.

### 2.3 Títulos, metadescripciones y canonical

- **Títulos:** no se detectaron títulos duplicados entre las 302 URLs del sitemap de la instantánea.
- **Metadescripciones:** no se detectaron duplicados dentro de esas URLs. La única descripción repetida del análisis está en dos páginas de catálogo comercial; se deja fuera del alcance de cambios de este informe.
- **Canonical de Criaderos:** `criaderos.html` carece de canonical en la instantánea auditada. La PR #927 ya declara corregirlo y alinear el JSON-LD, pero está abierta y con conflictos. No duplicar; después de su integración, verificar en `main` que la URL sea absoluta y coherente con la versión que se desea indexar.
- **Canonical de calculadoras:** `calculadora-espacio.html`, `calculadora-pienso.html` y `calculadoras.html` apuntan a `https://granjarentable.com/calculadoras.html`. Es compatible con alias o páginas que consolidan señales en el hub, pero no se ha demostrado que sea accidental. Revisar la intención de producto y el comportamiento de esas rutas antes de proponer autorreferencia, redirección o cambio de canonical.

## 3. Enlaces internos rotos, circulares y accesos desde pilares

### 3.1 Rutas que faltan en el árbol local pero cargan en producción

El cotejo local señaló siete destinos HTML sin archivo correspondiente en el snapshot de `main`. La verificación pública del 25-12-2026 devolvió contenido en las siete rutas:

| Ruta enlazada | Resultado público observado |
|---|---|
| `blog/patos-vs-gallinas-ponedoras-comparativa-real.html` | Responde; comparativa de patos ponedores y gallinas ponedoras. |
| `blog/patos-errores-comunes-agua-pienso-cama.html` | Responde; guía de errores de manejo de patos. |
| `blog/patos-costes-margen-venta-huevos-pato.html` | Responde; guía de costes y margen de huevos de pato. |
| `blog/gallina-clueca-quitar-cluequez.html` | Responde; guía de cluequez. |
| `blog/ventilacion-amoniaco-gallinero.html` | Responde; guía de ventilación y amoniaco. |
| `blog/patos-costes-margen-engorde-carne-desplumado.html` | Responde; guía de costes de engorde de patos. |
| `noticias/ayudas-salmonela-andalucia.html` | Responde; noticia de ayudas en Andalucía. |

**Conclusión:** no hay evidencia para llamarlos enlaces 404 en producción. Sí queda una diferencia importante entre el código visible en `main` y el contenido publicado. Antes de corregir enlaces o crear sustitutos, jefe maestro debería decidir cuál es la fuente de verdad y asegurar que el despliegue se pueda reconstruir desde el repositorio. Los destinos ya existentes públicamente no deben reescribirse ni redirigirse por este hallazgo.

El chequeo inicial también detectó enlaces de plantillas con marcadores `@@RAIZ@@` y la portada como `/`; son casos de plantilla o normalización, no destinos editoriales rotos cuando se resuelven correctamente. Las rutas de imágenes, descargas y otros recursos no HTML se excluyeron del conteo de destinos de artículos.

### 3.2 Enlaces “circulares” y reciprocidad

El análisis de código registra autorreferencias y muchos pares de enlaces en ambas direcciones. En una web con migas, navegación, tarjetas de “sigue leyendo” y enlaces de retorno, una relación recíproca no es un bucle de navegación defectuoso. No se confirmó una cadena de redirecciones circular ni un circuito que impida al usuario salir de una página. La PR #1027, aún abierta, trata las migas y `BreadcrumbList`; su integración debe revisarse, pero ese trabajo no sustituye los enlaces contextuales descritos abajo.

### 3.3 Páginas importantes sin un acceso contextual desde su guía pilar

Estas son brechas específicas observadas en los enlaces estáticos capturados. Son sugerencias condicionadas a revisar el contenido final de las PR que afectan páginas o generadores compartidos; no se deben aplicar mediante enlaces genéricos repetidos.

| Pilar / página de entrada | Destino que merece acceso | Acción futura concreta | Cobertura abierta y precaución |
|---|---|---|---|
| `blog/pollos-de-engorde.html` | `blog/alimentacion-pollos-engorde-fases.html` | Añadir un enlace contextual junto a manejo/alimentación del lote. La guía destino existe y tiene enlaces entrantes; el hallazgo es falta de acceso directo desde el pilar, no orfandad. | Verificar los cambios generales a `blog/generar.py` de #1025 y #1027 antes de editar. Ninguna PR revisada acredita este enlace del pilar. |
| `blog/gallinas-ponedoras.html` | `blog/picaje-ponedoras.html` | Enlazar desde el bloque de manejo o bienestar de ponedoras. | #985 modifica el destino, pero el mapa de rutas no confirma un enlace desde el pilar; coordinar tras integrar #985 y revisar generadores compartidos. |
| `blog/gallinas-ponedoras.html` | `blog/renovar-lotes-ponedoras-pollos-engorde.html` | Añadir un acceso al tratar planificación o continuidad del lote. | No se identifica PR específica para este acceso; comprobar cambios de navegación de #1025/#1027 antes de tocar el pilar. |
| `blog/codornices-ponedoras-cuidados.html` | `blog/huevos-codorniz-recoger-limpiar-conservar.html` y `blog/codornices-no-ponen-causas.html` | Enlazar en las secciones de recogida/conservación de huevos y revisión de una caída de puesta. | No se identifican PR que cubran esos enlaces contextuales. Verificar primero la navegación actualmente servida. |
| `blog/cuidados-codornices.html` | `app-codornices/huevos/index.html` y `app-codornices/carne/index.html` | Añadir accesos diferenciados a los registros de puesta/huevos y de lotes de carne, sin mezclar sus usos. | #1027 incluye ambas rutas para migas y datos estructurados, no para enlaces desde este hub. No duplicar el alcance de breadcrumbs. |
| `enfermedades.html` | Guías de Newcastle y Marek | Solo si tras #1026 el portal no ofrece ya una ruta visible equivalente, valorar un bloque compacto de guías relacionadas. | #1026 cambia el portal y `js/enfermedades.js`; esperar su revisión y comprobar carga en runtime. #991 cubre metadatos de Marek, no el enlace desde el portal. |

## 4. Lista priorizada de correcciones futuras

El orden es cualitativo, por relevancia editorial para las áreas prioritarias y por claridad del defecto. No representa tráfico, impresiones ni una diferencia demostrada entre países.

| Prioridad | Página(s) | Cambio exacto para un tramo posterior | Criterio de Google al que responde | Países / área | Estado de cobertura |
|---|---|---|---|---|---|
| **1 · Alta** | `blog/enfermedad-newcastle-gallinas.html` | Precisar en la metadescripción que la obligación de notificación descrita corresponde a España; para otros países, invitar a consultar la autoridad veterinaria local sin atribuirle una norma no verificada. | Relevancia y claridad del contenido para la jurisdicción del lector. | España, México, Perú, EE. UU., Argentina y Colombia; ponedoras, engorde y codornices. | No aparece PR abierta que cubra esta ruta/afirmación. #1025 trata gripe aviar, no Newcastle. |
| **2 · Alta** | `blog/mejores-razas-gallinas-ponedoras.html` y fichas enlazadas | Alinear los rangos de puesta de Leghorn, Rhode Island Red y Sussex con sus propias fichas, preservar condiciones de estirpe/manejo y distinguir razas puras de líneas híbridas cuando corresponda. No presentar un rango como garantía. | Contenido original, consistente y fiable. | Ponedoras; español neutral para los seis países, sin prometer rendimiento local. | No se identifica PR abierta para esta discrepancia. |
| **3 · Alta** | `pollos-engorde.html` | Ajustar la metadescripción: enumera siete variedades aunque la página ofrece ocho fichas; incluir Hubbard Redbro y JA57 o describir el conjunto sin enumeración incompleta. | Contenido útil y coherencia de metadatos con la página real. | Engorde; los seis países objetivo. | #1026 cubre las ocho fichas y hubs `comparativas.html`/`enfermedades.html`, pero no `pollos-engorde.html`. #1014 cubre imágenes de cinco fichas, no la meta de este hub. |
| **4 · Alta** | `blog/pollos-de-engorde.html` → `blog/alimentacion-pollos-engorde-fases.html` | Añadir un enlace editorial en el contexto de alimentación y manejo del lote. | Navegación clara a la información relacionada. | Pollos de engorde; los seis países objetivo. | Revisar #1025/#1027 por cambios compartidos en generación antes de implementar. |
| **5 · Media-alta** | `blog/gallinas-ponedoras.html` → picaje y renovación de lotes | Crear accesos desde secciones apropiadas del pilar, sin duplicar el artículo ni poner enlaces en bloque al final. | Navegación y descubrimiento de contenido útil. | Ponedoras; los seis países objetivo. | #985 actualiza `blog/picaje-ponedoras.html`, no consta que cubra el enlace entrante. |
| **6 · Media-alta, condicionada** | `enfermedades.html` → Newcastle/Marek | Revisar primero el resultado de #1026; si el buscador o navegación visible no ofrece esos accesos, añadir enlaces contextuales manteniendo claro que el portal no diagnostica. | Navegación y experiencia funcional. | Salud de ponedoras, engorde y codornices; los seis países. | #1026 está abierta con conflictos y cambia portal/JS; #991 cubre metadatos de Marek, no este enlace. |
| **7 · Media** | `blog/codornices-ponedoras-cuidados.html`, `blog/cuidados-codornices.html` | Añadir accesos contextuales a recogida y conservación de huevos, caída de puesta y registros diferenciados de huevos/carne; cambiar «Lectura corta» si el rótulo no describe la guía extensa. | Navegación intuitiva y etiquetas honestas. | Codornices y ponedoras; los seis países. | #1027 cubre migas de las aplicaciones, no los accesos contextuales desde el hub. No se identifica PR para la etiqueta o enlaces propuestos. |
| **8 · Media, técnica** | Fuente de artículos y HTML publicado | Reconciliar el contenido desplegado con el repositorio: conservar en la salida reproducible los siete destinos públicos enumerados y los enlaces que hoy existen públicamente; no borrar ni sustituir contenido servido. | Experiencia funcional y consistencia de la web. | Global. | No es un arreglo cubierto por #1050–#1056; requiere diagnóstico de flujo de publicación por jefe maestro. |
| **9 · Seguimiento, no cambio inmediato** | `criaderos.html` | Tras #927, comprobar canonical absoluta y JSON-LD alineado con contenido. | Coherencia técnica y correcta identificación de la página. | Directorio transversal. | Cubierto por #927, abierta y con conflictos; #1027 toca migas en esa ruta, alcance distinto. |

## 5. Mapa de cobertura de PRs: no duplicar trabajo

### 5.1 Lotes de la ejecución #940

La ejecución de lotes 1–38 está documentada en la PR #1056, que sigue abierta y no se considera integrada. Al cotejar el estado actual de GitHub:

- **Fusionadas:** lotes 1, 2, 3, 5 y 6: #941, #943, #947, #951 y #953.
- **Abiertas, pendientes de revisión/fusión:** lote 4 #948; lotes 7–23 #962, #964, #965, #982, #984, #985, #987, #990, #991, #994, #995, #998, #1000, #1003, #1004, #1007 y #1008; lotes 24–32 #1011, #1012, #1017, #1018, #1021, #1023, #1029, #1031 y #1033; lotes 33–38 #1050, #1051, #1052, #1054, #1055 y #1056.
- La PR #1053, que amplió la ficha de Indian River, **ya se fusionó** y forma parte de la base actual. No es una PR abierta que deba evitarse como tal; sí debe preservarse su contenido al revisar #1026.

No se ha fusionado ninguna de las PR que siguen abiertas. Los hallazgos del lote 1 al 38 se consideran acciones previas pendientes de revisión, no evidencia de que cada arreglo ya esté en producción.

### 5.2 Otras PR abiertas que solapan prioridades de coherencia

| PR | Estado observado | Cobertura relevante | Regla para no duplicar |
|---|---|---|---|
| #927 | Abierta, con conflictos | `criaderos.html`: canonical y JSON-LD. | Esperar resultado; verificar después, no abrir una corrección paralela ahora. |
| #1020 | Abierta, mergeable | Fechas de sitemap de seis fichas y portada. | No confundir fechas del sitemap con duplicidades de título/meta/canonical. |
| #1024 | Abierta, mergeable | Accesos a ebooks en páginas concretas. | No proponer esos mismos enlaces de ebook como nueva tarea. |
| #1025 | Abierta, mergeable | Accesos internos seleccionados y `blog/generar.py`. | Revisar el resultado antes de cambiar plantillas o enlaces de navegación compartidos. |
| #1026 | Abierta, con conflictos | Ocho fichas de engorde, `comparativas.html`, `enfermedades.html` y `js/enfermedades.js`. | No duplicar mejoras de esas páginas; resolver primero solapamiento con el Indian River ya fusionado en #1053. No cubre la meta de `pollos-engorde.html`. |
| #1027 | Abierta, mergeable | Migas visibles y `BreadcrumbList` en páginas interiores, incluyendo aplicaciones, generador y `criaderos.html`. | No etiquetar migas como los enlaces contextuales pendientes desde los hubs; son alcances distintos. |
| #1041 | Abierta, mergeable | Etiquetas de paginación del blog. | No duplicar esa intervención como corrección de navegación. |
| #1014 | Abierta, con conflictos | Imágenes y créditos de cinco fichas broiler. | Mantener ese trabajo separado de metadescripciones y enlaces de los hubs. |

También hay PR abiertas concretas que tocan destinos citados en la priorización: #985 actualiza el artículo de picaje, #991 metadatos de Marek y #1056 contiene el cierre de la auditoría #940. Antes de cualquier lote posterior, volver a comprobar la situación de esas PR y limitar el cambio al hueco que realmente no cubran.

## 6. Estado pre-AdSense y próximos controles

### Pendiente solo de revisión/fusión

1. Revisión de jefe maestro y eventual integración de las PR abiertas de los lotes #940; no se considera terminado un cambio por estar en una rama mergeable.
2. Revisión de #927 (canonical/JSON-LD de Criaderos), #1025/#1027/#1041 (navegación), #1026 (fichas y hubs), #1014 (fotos broiler) y las PR señaladas arriba, respetando sus conflictos y la prioridad de jefe maestro.
3. Verificación posterior en `main` de la compilación integral, las rutas de sitemap, las canonicals y el HTML realmente producido; no tomar las previsualizaciones o la versión pública como sustituto de un build reproducible desde la rama fuente.

### Qué faltaría después de resolver las PR

- Ejecutar una auditoría final posterior a la integración: navegación manual y enlaces internos, metadatos por URL indexable, presentación móvil, legibilidad y controles que funcionen. Google recomienda comprobar especialmente la facilidad de uso y la navegación.[1]
- Implementar por tramos las prioridades nuevas de este informe, verificando las rutas y la cobertura en GitHub justo antes de cada cambio para evitar solapamientos.
- Reconciliar el conjunto desplegado con `main`, dado que se observaron páginas públicas que no están en el árbol local de la referencia.
- Esperar la reindexación y hacer la reauditoría final de enero que decidió Juan. Si se aportan métricas agregadas, se pueden considerar sin iniciar sesión en Google ni bloquear el trabajo por Search Console.
- Revisar que cada página aporte información original y pertinente, que la navegación sea clara y que disposición, legibilidad y controles funcionen. No usar el conteo de palabras como sustituto de esa evaluación.[1]

**Estado actual:** la preparación sigue en curso. Este informe no declara que el sitio ya esté aprobado o garantizado para AdSense, no envía la solicitud y no sustituye la reindexación ni la reauditoría final de Juan.

## Fuentes y referencias de estado

[1] Google AdSense, [Deja tus páginas listas para AdSense](https://support.google.com/adsense/answer/7299563?hl=es). Consulta de criterios de contenido, navegación y experiencia de usuario. La guía no garantiza aceptación.

[2] Repositorio `darmo1986/escuela-granja-rentable`, `main` en `9bfcf68de15c77277424f49117567626b52ef548`, revisado el 25-12-2026. Los hallazgos de código reflejan esta instantánea, no las PR aún abiertas.

[3] [PR #1056 — Auditoría #940 lote 38: enlace a Salud y cierre final](https://github.com/darmo1986/escuela-granja-rentable/pull/1056), abierta al momento de esta revisión; se usa como referencia del cierre y alcance de los lotes 1–38, no como cambio ya integrado.
