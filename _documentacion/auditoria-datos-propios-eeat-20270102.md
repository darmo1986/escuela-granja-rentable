# Datos propios citables y señales E-E-A-T: auditoría de origin/main

**Corte del repositorio:** 2 de enero de 2027. **Base:** `origin/main` `2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9`. **Alcance:** archivos públicos y utilidades presentes en esta revisión del árbol Git. No se comprobó el despliegue en vivo, Search Console, analítica privada ni los servidores externos de la app o de guardado de cuenta.

## Conclusión

La web ya ofrece trabajo editorial propio, fórmulas, calculadoras, plantillas y ejemplos didácticos. Eso sí es material original atribuible al proyecto. No se encontró en las rutas públicas examinadas un conjunto de mediciones de producción real, una encuesta propia ni una serie observacional con protocolo, periodo y procedencia que permita presentar resultados como experiencia de una granja de Juan. La ficha `/datos-del-lote/` contiene ejemplos explícitamente simulados; no son registros de un lote real.

La línea pública identifica a Juan Pablo González García como creador de contenido educativo y describe una revisión editorial basada en las fuentes de cada artículo. Falta concretar quién revisa cada clase de contenido, con qué competencias y cuándo. No se deben atribuir a Juan experiencia práctica, credenciales veterinarias ni resultados de campo que la web no documenta.

## Evidencia propia que sí se puede citar

| Activo verificable en el árbol | Qué acredita | Qué no acredita |
|---|---|---|
| `datos-del-lote/index.html` y su código | Calculadora educativa con fórmulas, controles para numeradores/denominadores y ejemplos de puesta, alimentación, incubación y observación. La página distingue un ejemplo de auditoría «simulada». | No acredita mediciones de una explotación. Los ejemplos no deben citarse como resultados de campo. |
| `_documentacion/datos-lote-20261216.md` | Metodología interna: define como pedagógicos los ejemplos numéricos y dice expresamente que no proceden de lotes de investigación ni de mediciones de Juan. Documenta fórmulas, supuestos, límites del software y pruebas locales. | Es documentación del repositorio, no un conjunto público de datos productivos ni una revisión profesional independiente. |
| `descargas/hoja-registro-puesta.csv` y `hoja-registro-puesta.html` | Plantilla original para que la persona usuaria registre día, aves vivas, huevos, pienso y observaciones. El CSV revisado está vacío salvo encabezados y días de la semana. | Una plantilla vacía no es una serie de datos observados por el sitio. |
| `calculadora.html`, `calculadoras.html` y scripts de `js/` | Herramientas originales con fórmulas y valores introducidos por el usuario. La calculadora de rentabilidad llama ficticio y orientativo a su ejemplo; el modo de cálculo se queda en el navegador y el código usa `localStorage`. | Las salidas dependen de entradas y supuestos; no son promedios observados ni precios vigentes. La página también ofrece guardado en cuenta: el servicio externo y cualquier agregación no se auditaron aquí. |
| `app.html` | La ficha permite registrar en la app el peso del lote, pienso, agua y bajas. | Que usuarios puedan llevar registros en la app no demuestra que el sitio tenga acceso, permiso para publicar o una base agregada de esos datos. |
| Artículos, guías, curso y recursos audiovisuales | Producción educativa original y una arquitectura de contenidos por temas y especies. | La cantidad de publicaciones o recursos no es, por sí sola, prueba de experiencia productiva o de resultados medidos. |

Las fuentes enlazadas en los artículos permiten citar normas, estudios y datos ajenos con atribución. No convierten esas cifras en datos propios de Granja Rentable.

## Cobertura editorial medible en el repositorio

El barrido de frontmatter encontró 305 archivos Markdown bajo `_articulos/`; 262 tienen `borrador: false`. Entre esos 262, **180 incluyen un campo `fuentes:`**, **153 incluyen `autor:`** y **177 incluyen `imagen_credito:`**. De las 153 autorías explícitas, 121 nombran a Juan Pablo González García y 32 al Equipo editorial de Granja Rentable. Otros 109 artículos publicados carecen del campo `autor:` en el frontmatter.

Estas cifras solo miden presencia de campos en metadatos. No verifican que todas las fuentes respalden cada afirmación, que la atribución de imágenes sea correcta ni que el HTML generado refleje esos campos. Tampoco equivalen a una evaluación de calidad editorial artículo por artículo.

## Señales de identidad, experiencia y confianza

| Señal | Evidencia actual | Pendiente verificable |
|---|---|---|
| Identidad del publicador | `quienes-somos.html` nombra al publicador y el marcado estructurado presenta a Juan como creador de contenido educativo de avicultura. | Mantener ese rol coherente en las biografías de autor y evitar sugerir que ejerce como productor o veterinario. |
| Proceso de revisión | La página dice que el Equipo editorial revisa los artículos con las fuentes citadas y aclara que el contenido no diagnostica ni reemplaza a un veterinario. | Identificar revisores solo cuando existan; publicar criterios, alcance, fecha de revisión y forma de corregir errores. No atribuir revisión profesional si no ocurrió. |
| Fuentes | El campo `fuentes:` aparece en 180 de 262 artículos marcados como publicados. | Revisar las páginas sin ese campo y las afirmaciones relevantes; distinguir fuente primaria, fuente secundaria y cálculo editorial. El conteo no juzga la suficiencia de las referencias. |
| Material original | Calculadoras, fórmulas, plantillas y lecciones propias están en el árbol. | Señalar en cada recurso qué es fórmula, dato externo, supuesto de ejemplo o resultado introducido por el usuario. |
| Consistencia de confianza | La página de quiénes somos identifica al creador, pero en el mismo contenido mantiene promoción de ebooks y enlaces de afiliación/tienda presentes en la navegación. | Es una incoherencia editorial visible respecto a la línea educativa sin comercio; requiere revisión separada. Este informe no edita ni amplía esos elementos. |

## Datos que faltan para publicar conclusiones propias de campo

En las rutas examinadas no hay una serie pública de observaciones de una explotación atribuida a una persona colaboradora, con fichas originales y metodología. Tampoco hay un protocolo público para una encuesta o para agregar registros de usuarios. No se encontró una ficha de recolección que identifique periodo, número de lotes, selección de muestras, instrumentos, unidades, datos faltantes, control de calidad y límites de generalización.

No se revisaron métricas de audiencia ni de búsqueda. No se inició sesión en Search Console o Google Analytics. Por tanto, este corte no afirma cifras de visitas, consultas, retención, conversiones ni uso real de calculadoras.

## Qué habría que medir antes de afirmar que son datos propios

No hace falta crear una granja ni atribuir experiencia que Juan no tiene. Si el proyecto decide publicar observaciones reales, estas deben proceder de un colaborador o productor identificable y autorizado. Antes de recogerlas, conviene definir y conservar:

1. **Procedencia y permiso:** quién aporta los registros, qué autorización de publicación existe y qué datos se han anonimizado.
2. **Pregunta, periodo y unidad:** qué se mide, en qué fechas, en qué especie y lote; unidades y definiciones exactas de cada variable.
3. **Muestra y método:** cuántos lotes, aves o días incluye; cómo se seleccionaron; qué instrumentos o registros se usaron; cómo se trataron bajas, datos faltantes y cambios de grupo.
4. **Cálculo y reproducibilidad:** fórmula, numerador y denominador, transformaciones, hoja de datos depurada y cálculo que genera cada tabla publicada.
5. **Límites y revisión:** condiciones que impiden generalizar el resultado, responsable editorial y, si el tema requiere criterio veterinario, revisión real y atribuida de una persona competente.

Si no se recogen datos de campo, el camino verificable es mantener los ejemplos como simulaciones, publicar sus fórmulas y supuestos y reforzar las citas primarias. Para herramientas digitales, se pueden medir pruebas reproducibles de código y errores detectados; eso demuestra funcionamiento técnico probado, no resultados de producción. Cualquier medición agregada de uso debe tener finalidad, base de tratamiento, privacidad y retención revisadas antes de recogerla.

## Prioridades de trabajo documental

1. Revisar los artículos publicados que no declaran `fuentes:` ni `autor:` en frontmatter; validar el cuerpo antes de concluir que carecen de referencias o firma.
2. Añadir, si el equipo lo aprueba y puede sostenerlo, una ficha editorial pública con responsabilidades, criterios de revisión y correcciones; nombrar personas solo con su consentimiento y datos reales.
3. Mantener separados los ejemplos ficticios, las fórmulas propias, las referencias externas y los datos aportados por usuarios.
4. Resolver en un tramo editorial separado la inconsistencia comercial que aún aparece en la página de identidad; no se cambió contenido en esta auditoría.

**Resultado:** auditoría documental solamente. No se modificó ninguna página, artículo, calculadora, HTML, sitemap ni dato público. No se inventaron mediciones ni credenciales.
