# Cierre del tramo de propuestas P2 de la auditoría #1194

**Corte comprobado:** `origin/main` en `72cd2109bbe12ddae9316f90e196abf3baa0cead`, 29 de diciembre de 2026, 22:49 UTC. **Alcance:** decisión de aplicabilidad de las propuestas de #1194; no se editó ninguna página del sitio.

## Dictamen

No encontré una corrección editorial/mecánica que pueda aplicarse ahora con seguridad y sin solapar PR abiertas o requerir fuentes/decisiones nuevas. Se revisaron las prioridades en orden: las primeras tres dependen de #1011, #67 y #1026, aún abiertas y con archivos afectados; las propuestas siguientes exigen revisar manuscritos/fuentes o modificar el generador que también está sujeto a PR abiertas. Por tanto, este tramo entrega el cierre solicitado en vez de cambios de sitio.

La consulta de GitHub enumeró 347 PR abiertas al corte. Para los archivos de las propuestas se cotejaron las rutas de todas ellas; esto no equivale a revisar el contenido completo de las 347 PR.

## Estado consolidado de #1191 y #1194

| PR | Estado verificado | Alcance que GitHub muestra | Consecuencia |
|---|---|---|---|
| [#1191 — Auditoría P2: metadatos OG y medios sin solape](https://github.com/darmo1986/escuela-granja-rentable/pull/1191) | Abierta, sin fusionar; GitHub la marca `MERGEABLE`. | Un documento y `comparativas/comederos.html`, `comparativas/nidales.html`. No se encontró otra PR abierta que toque exactamente esos dos HTML. | Sus cambios aún no forman parte de `main`; revisar imágenes, créditos y metadatos desplegados después de la eventual fusión. |
| [#1194 — Auditoría P2: calidad editorial y cobertura por especie/país](https://github.com/darmo1986/escuela-granja-rentable/pull/1194) | Abierta, sin fusionar; `MERGEABLE`. | Solo el informe documental. | Sus hallazgos y propuestas aún no están incorporados a `main`. Además, el informe tiene un corte anterior: no sustituye una relectura de las páginas en el SHA actual. |

## Aplicabilidad de las propuestas de #1194

| Orden de #1194 | Comprobación en el main actual | Dictamen y motivo para no editar ahora |
|---|---|---|
| 1. Enlace a la guía económica de huevos; después decidir sitemap/índices | El destino `blog/cuantas-gallinas-necesito-vivir-huevos.html` no aparece enlazado desde `blog/cuantas-gallinas-para-30-huevos.html` en `origin/main`. #1011 sigue abierta y modifica precisamente ese HTML. #67, #66 y #30 también listan ese archivo entre sus cambios. | **Bloqueada por solape.** #1011 está `MERGEABLE`, pero antes de tocar la página hay que resolver el grupo que edita el mismo archivo. No se añadió un enlace ni se modificó sitemap. |
| 2. Revisar el hub de renovación y los hubs de ponedoras/engorde tras #67 | #67 sigue abierta y GitHub la marca `CONFLICTING`; modifica `blog/generar.py`, `blog/gallinas-ponedoras.html`, `blog/pollos-de-engorde.html`, la guía de renovación y tres guías de agua. #66 y #30 se solapan con parte de ese grupo. | **Bloqueada por solape/conflicto.** No se editó una salida generada ni se duplicaron cambios de metadatos o enlazado. Primero hay que decidir cuál versión de fuente/generador se conserva. |
| 3. Revisar fichas de engorde y hubs comparativas/enfermedades tras #1026 | #1026 sigue abierta y `CONFLICTING`; toca las ocho fichas de pollos, `comparativas.html` y `enfermedades.html`. También hay solapes directos de fichas con #1118, #1014, #1002, #980, #966 y otras PR abiertas. | **Bloqueada por solape/conflicto.** No se reescribieron secciones ni enlaces hasta consolidar las versiones de las fichas. |
| 4. Triage de tres manuscritos de codornices y eventual publicación | Los manuscritos requieren cotejar afirmaciones y fuentes, decidir alcance y decidir si se publican. #888 sigue abierta y afecta dos de esos manuscritos; la falta de HTML de igual slug que registró #1194 no demuestra por sí sola un 404 público. | **Diferida por revisión editorial/fuentes.** No se creó una ruta pública ni se incorporaron afirmaciones nuevas. |
| 4 (enlace a utilidades ya publicadas desde el hub de codornices) | En `origin/main`, `blog/cuidados-codornices.html` no contiene enlaces a `app-codornices/huevos/` ni `app-codornices/carne/`; ambos HTML existen en el árbol. El archivo del hub no aparece como ruta directa en las PR abiertas. Sin embargo, `blog/generar.py` incluye ese hub entre sus rutas de trabajo, y esa fuente está muy solapada: #67, #123, #531 y muchas otras PR abiertas la modifican; #531 también toca ambos HTML de las apps. | **Diferida por solape de la fuente generadora.** Aunque el HTML de salida no tiene solape directo, editarlo separado de su fuente puede perder el cambio al regenerar. Añadir los enlaces en el generador después de resolver ese grupo. |
| 5. Diferenciar las tres guías de agua con introducciones/enlaces cruzados | Las tres guías de agua tienen cambios directos en #67/#66/#30; la guía de bebederos también aparece en #1218 y #870. Todas siguen abiertas. | **Bloqueada por solape.** La diferenciación es editorial y debe hacerse después de comparar los cambios pendientes en esas páginas. |
| 6. Completar bloques país/especie | El informe marca vacíos en el hub normativo, pero completar pasos por país requiere verificar fuentes oficiales específicas que no están recogidas en la propuesta como evidencia suficiente para redactar reglas nuevas. | **Diferida por fuentes nuevas.** No se añadieron umbrales, trámites ni afirmaciones regulatorias. |

## Orden recomendado de revisión/fusión

1. **Revisar #1191 y #1194 como registros separados.** No se detectó solape entre sus rutas modificadas. Se puede revisar primero #1191 (cambios concretos de medios en dos páginas) y después #1194 (informe de recomendaciones); la segunda es una fotografía de su corte, no una validación posterior a futuras fusiones.
2. **Resolver en conjunto el grupo de la guía económica y el generador de blog:** #1011 con #67 y las PR que comparten `blog/cuantas-gallinas-para-30-huevos.html` (#66 y #30). #1011 está `MERGEABLE`; #67 está `CONFLICTING`. Recomendación: decidir y revisar primero el cambio pequeño de #1011, conservar el enlace si se aprueba y luego rebasar/comparar la rama final del generador. No fusionar #66/#30 automáticamente: comprobar si aportan cambios distintos o duplicados.
3. **Consolidar las ocho fichas de pollos antes de cualquier retoque adicional.** Comparar #1026 con #1118, #1014, #1002, #980, #966 y las demás PR que modifican las mismas fichas; #1026 y #1118 están `CONFLICTING`. Elegir un resultado final por archivo, luego volver a leer las fichas y hubs ya fusionados.
4. **Resolver la fuente del hub de codornices y las guías de agua** en el grupo de PR que toca `blog/generar.py` y esos HTML, antes de añadir enlaces de las aplicaciones o diferenciar guías. No recomendar una fusión masiva del generador: seleccionar la versión vigente tras comparar rutas y commits.
5. **Mantener separado el frente legal/de confianza.** #1151 es diagnóstico documental; #918 y #1027 siguen abiertas; la decisión de redacción legal/afiliación corresponde a Juan. #1148 está cerrada y no fusionada (`CONFLICTING`), así que no se debe dar por funcional en `main` su reparación de búsqueda/preferencias. #1146, #1153 y #1155 siguen abiertas y son documentos de auditoría/diagnóstico, no evidencia de que sus hallazgos estén corregidos en producción.
6. Tras resolver esas dependencias, repetir una lectura del `main` resultante y aplicar solo las propuestas que aún sigan siendo necesarias. No enviar la solicitud de AdSense desde esta tarea.

Este orden es una guía de revisión, no una orden de fusión automática. GitHub mostró estados `CONFLICTING`/`UNKNOWN` en varias ramas y se requiere comparación humana de los diffs para preservar cambios y evitar sobrescrituras.

## Checklist para la verificación en vivo del 2–4 de enero de 2027

Marcar cada punto **APROBADO**, **SUSPENSO** o **BLOQUEADO** con URL, commit desplegado, dispositivo y evidencia (captura, respuesta o enlace) antes de decidir si la web está lista. Un resultado estático de GitHub no sustituye estas pruebas.

- [ ] **Versión desplegada:** anotar el commit de `main` que sirve producción y confirmar que incluye solo las PR revisadas/fusionadas; si la publicación no corresponde al commit esperado, bloquear el resto de la auditoría.
- [ ] **Búsqueda global:** en escritorio y móvil, buscar «ponedoras», «codornices» y un término sin resultados. Aprobar solo si las dos primeras consultas muestran resultados pertinentes y la tercera un estado claro de cero resultados; comprobar que la consulta no vuelve a mostrar la portada vacía.
- [ ] **Preferencias de cookies:** abrir desde banner y pie; probar aceptar, rechazar, guardar/cambiar, recargar y volver a abrir. Aprobar solo si las opciones son accesibles, la elección persiste y puede cambiarse; comprobar que el aviso y los enlaces legales siguen funcionando. #1148 cerrada/no fusionada no cuenta como arreglo.
- [ ] **Sitemap/robots/canonical:** descargar el sitemap público vigente y cotejar cada URL con HTTP, redirecciones intencionales, robots/noindex y canonical. Aprobar solo si no hay contradicciones ni URL principal ausente; clasificar y resolver cada URL extra documentada en #1155 y comprobar `lastmod` contra la edición verificable. No inferir respuesta HTTP a partir del árbol del repositorio.
- [ ] **Enlaces internos:** recorrer enlaces de guías pilar y fichas de ponedoras, engorde y codornices; comprobar destinos, redirecciones y enlaces circulares. Incluir la guía económica de huevos y las dos aplicaciones de codornices cuando sus dependencias estén fusionadas.
- [ ] **Metadatos:** revisar todas las URL indexables reales, empezando por las seis páginas prioritarias y países del informe; contrastar title, description, canonical, OG/Twitter con el contenido visible y buscar duplicados accidentales. Verificar que las correcciones de #1191 estén efectivamente desplegadas.
- [ ] **Lectura editorial/cobertura:** leer las páginas candidatas de #1194 en el main final, no solo contar palabras. Confirmar que cada ficha tiene alcance propio, fuentes visibles y enlaces funcionales; registrar vacíos por especie/país sin atribuir métricas de Search Console.
- [ ] **Imágenes/licencias:** comprobar archivo existente, aspecto, texto alternativo descriptivo y crédito/licencia de las imágenes del hub de engorde y catálogo de razas; revisar las páginas modificadas por #1191 en producción.
- [ ] **Confianza y legales:** revisar contacto, quiénes somos, privacidad, cookies, términos y afirmaciones sobre afiliación frente a la decisión final de Juan. Si persiste contradicción o falta aprobación legal, dictaminar **BLOQUEADO**, no inventar redacción ni dar por resuelto #1151.
- [ ] **Experiencia de primera visita:** probar navegación, legibilidad, menús, controles y enlaces en escritorio y móvil; comprobar que no hay elementos superpuestos o controles que no responden.

**Decisión de solicitud:** la verificación en vivo solo entrega evidencia para Juan. La decisión de enviar o no una solicitud de AdSense y la aprobación del texto legal final quedan fuera de este encargo. Esta tarea no envió ni enviará la solicitud.

## Validaciones y límites de este tramo

- `origin/main` actualizado a `72cd2109bbe12ddae9316f90e196abf3baa0cead` antes de la inspección.
- Estado de PR comprobado por GitHub; se cotejaron las rutas candidatas contra las 347 PR que estaban abiertas en ese momento.
- No se inspeccionó el sitio mediante navegador ni se hicieron peticiones HTTP; esas pruebas quedan para la ventana del 2–4 de enero.
- No se inició sesión en Google/Search Console, no se añadieron fuentes nuevas, no se modificaron páginas del sitio/sitemap y no se envió AdSense.
