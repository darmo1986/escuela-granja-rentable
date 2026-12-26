# Plan de re-auditoría final pre-AdSense · 5–12 de enero de 2027

**Corte de planificación:** 26 de diciembre de 2026, 22:36 UTC
**Base observada:** `origin/main` en `ee627ce8ec003963bdfaeb16fffbfaf6019edc0c`
**Alcance de esta entrega:** planificación documental. No modifica páginas del sitio, `razas.html` ni `sitemap.xml`; no entra a Search Console ni envía la solicitud de AdSense.

La re-auditoría final debe ejecutarse contra una versión estable de `main`, después de que jefe maestro revise y decida las PR que afectan los archivos incluidos. El resultado será un registro de aprobado, suspenso o bloqueado por dependencia para cada bloque. Una aprobación interna no garantiza la aceptación de Google.[1]

## Preparación antes del 5 de enero

Mientras las PR siguen abiertas, se puede avanzar solo con trabajo de preparación y comprobaciones provisionales de solo lectura:

- Mantener una instantánea de `main`, del sitemap, de las rutas publicadas conocidas y de la lista de PR abiertas. El corte de hoy tiene 289 PR abiertas; `main` está en `ee627ce`.[2][4]
- Convertir el inventario de #1060 y el estado de bloqueos de #1063 en una lista de URLs y criterios de revisión. No declarar resuelta en `main` una mejora que solo está en una rama abierta.[2][3]
- Preparar los listados de páginas indexables por especie y función: ponedoras, engorde, codornices, salud, razas e índices. Separar artículos, hubs, fichas, herramientas, páginas legales, redirecciones y páginas con `noindex` para evitar comparar tipos distintos.
- Preparar una lista de verificaciones de navegación y una matriz de evidencias para imágenes: URL/archivo, tema o línea representada, origen, licencia, atribución y texto alternativo.
- Registrar como provisional cualquier recuento obtenido del `main` actual. No emitir un aprobado final sobre archivos que una PR abierta pueda cambiar.

No requiere esperar a fusiones: ordenar la evidencia ya documentada, preparar la hoja de control y los casos de prueba, e identificar las dependencias por ruta. Sí requiere esperar: el dictamen final de cada página cambiada en PR, la compilación integral final y las comprobaciones del sitio consolidado.

## Dependencias de fusión

### Orden base del ciclo post-#940

El cierre #1071 recomendó revisar primero #1060 y luego #1063. Después propuso #1061, #1066, #1067 y #1070, dejando el cierre #1071 para el final. Al corte actual, #1060, #1061, #1063, #1066, #1067, #1070 y #1071 ya están fusionadas; por tanto, esta dependencia del ciclo post-#940 está satisfecha en `main`. La secuencia se conserva aquí como trazabilidad del orden recomendado, no como una lista de fusiones todavía pendientes.[2][3][4]

De las 38 PR correspondientes a lotes de #940, 11 están fusionadas (#941, #943, #947, #951, #953, #1050, #1051, #1052, #1054, #1055 y #1056) y 27 siguen abiertas. #1056, con el cierre de la ejecución, ya está fusionada; los lotes abiertos permanecen sujetos a revisión/fusión del jefe maestro.[4][5]

### Trabajo de sitio que debe quedar decidido antes del dictamen final

El orden de #1071 aplica al ciclo post-#940, pero no resuelve todos los cambios de la web. Jefe maestro debe decidir las PR siguientes antes de congelar la base de auditoría:

| Dependencia | PR y estado observado | Bloques afectados |
|---|---|---|
| Navegación y generación del blog | #1025 abierta y mergeable; añade accesos contextuales y cambia `blog/generar.py`. #1027 abierta y actualmente conflictiva; modifica migas visibles y datos estructurados en páginas y generación. | Enlaces internos, navegación, fichas, pruebas sobre HTML generado y rutas de primer acceso.[6][7] |
| Contenido/hubs de engorde y enfermedades | #1026 abierta con conflictos; modifica ocho fichas de pollos, `comparativas.html`, `enfermedades.html` y su JS. | Contenido, navegación, experiencia funcional y revalidación de las fichas de engorde. Al resolverla se debe preservar la ficha Indian River ya integrada por #1053.[8][17] |
| Canonical, JSON-LD y páginas de confianza | #927 abierta con conflictos; toca `criaderos.html`, generador de blog, `index.html` y páginas de confianza. | Canonical, datos estructurados, autoría/legal y consistencia del HTML generado.[9] |
| Fechas y rutas de sitemap | #1020 abierta y mergeable; modifica `sitemap.xml` y el generador/fuentes de fichas. | Validación final de correspondencia entre URLs, fechas y páginas; solo después de integrar o cerrar la PR.[10] |
| Legal y autoría educativa | #918 abierta con conflictos; afecta páginas legales, `quienes-somos.html` y `sitemap.xml`. | Revisión de coherencia de autoría y acceso a páginas legales. La aprobación legal final corresponde a Juan.[11] |
| Imágenes de pollos de engorde | #1014 abierta con conflictos; afecta cinco fichas broiler, fuentes y medios. | Verificación final de correspondencia de imágenes, créditos, licencias y HTML de fichas.[12] |
| Fotos e índice de razas | #988 abierta y mergeable; modifica `razas.html` y el constructor de fichas. #1072 ya se fusionó y actualizó el constructor y `razas/huevos-por-color.html`. | Revisar visualmente las fichas e índices tras decidir #988 y validar el resultado integrado de #1072. Esta planificación no modifica `razas.html`.[13][14] |
| Enlaces a ebooks en páginas | #1024 abierta y mergeable; modifica el generador del blog y páginas que reciben acceso a ebooks. | Jefe maestro debe comprobar que el alcance sea compatible con la instrucción de Juan de no añadir contenido comercial, tienda ni afiliados antes de integrarla.[15] |

Antes de la semana de auditoría, el jefe maestro debe fusionar o cerrar cada PR que cambie páginas incluidas en el corte. Si queda una PR relevante abierta el 5 de enero, su bloque se marca **bloqueado**, no aprobado; no se auditan ramas como si fueran contenido de `main`. La fusión o el cierre siguen siendo decisiones del jefe maestro.

## Secuencia de trabajo del 5 al 12 de enero

| Fecha propuesta | Bloque | Verificación | Aprobado | Suspenso o bloqueado |
|---|---|---|---|---|
| **5 ene.** | Congelar base y contenido original/útil | Registrar commit de `main` y PR pendientes. Revisar páginas indexables priorizadas de ponedoras, engorde y codornices; comprobar propósito, información propia, utilidad práctica, fuentes para afirmaciones factuales y enlaces a recursos pertinentes. Revisar páginas ligeras u huérfanas según el inventario #1060, separando hubs, fichas, herramientas y páginas `noindex`. | Cada página editorial cumple una función clara y aporta información propia relevante; no queda una página indexable importante sin acceso interno pertinente o con contenido duplicado sin resolver. La extensión sola no decide el resultado. | **Suspenso:** página indexable sin propósito o valor propio verificable, duplicidad/canibalización sin explicar o huérfana editorial confirmada. **Bloqueado:** texto aún sujeto a una PR abierta. |
| **6 ene.** | Legales y coherencia de autoría | Leer páginas de aviso, privacidad, cookies, condiciones, quiénes somos y contacto junto con las firmas y descargos de una muestra por especie. Comprobar que Juan se presenta como creador de contenido educativo y no como avicultor ni veterinario; buscar afirmaciones de credenciales no demostradas y contradicciones entre páginas. Verificar acceso desde menú/pie. | Los datos y el rol editorial son coherentes entre páginas; no se atribuyen credenciales o experiencia profesional no autorizadas; los enlaces legales llegan a páginas activas. | **Suspenso:** contradicción, autoría/credencial inexacta o enlace legal roto. **Bloqueado:** la redacción legal final no cuenta con revisión de Juan. Esta auditoría no redacta ni aprueba el texto legal definitivo. |
| **7 ene.** | Enlaces internos y fuentes | Recorrer enlaces locales de todas las páginas indexables incluidas: resolver relativos, normalizar directorios/índices y probar anclas. Revisar enlaces entre pilares y artículos de ponedoras, engorde y codornices y enlaces a fuentes citadas. Separar 404, redirecciones intencionales, `noindex`, marcadores de plantilla y enlaces de navegación. | Ningún enlace editorial interno importante termina en 404 ni en destino equivocado; las anclas existen; las rutas de fuentes esenciales son accesibles o se documenta su reemplazo antes de aprobar la página. | **Suspenso:** enlace roto en contenido principal, fuente que ya no respalda la afirmación o ruta que envía a una especie/tema distinto. **Bloqueado:** destino afectado por PR abierta o discrepancia de fuente de verdad sin decisión. |
| **8 ene.** | Sitemap, robots, canonical y metadatos | En modo de solo lectura, cotejar sitemap con URLs servidas, estados HTTP, directivas robots/noindex y canonicals. Comprobar títulos, descripciones y metadatos sociales únicos y fieles al contenido en cada URL indexable. Distinguir alias intencionales de páginas que deberían autorreferenciarse. El archivo `sitemap.xml` no se modifica en esta entrega. | Todas las URLs que se pretenden indexar están representadas de forma coherente; no hay URL esencial bloqueada o marcada `noindex` por accidente; canonical apunta a la URL elegida; título, descripción, OG y Twitter corresponden a la página y no se duplican sin justificación. | **Suspenso:** contradicción entre sitemap, respuesta, robots, canonical o metadatos; duplicado accidental; URL principal ausente. **Bloqueado:** #1020, #927 u otra PR técnica relevante no se ha resuelto. |
| **9 ene.** | Navegación y primera visita | Probar portada, menú, desplegables, búsqueda/filtros, migas, páginas hub, botones, consentimiento y enlaces de contacto en escritorio y móvil. Ejecutar tareas breves: encontrar una guía de inicio, una guía de alimento/manejo por especie, información de enfermedades, quién escribe el contenido y dónde están las páginas legales. Comprobar legibilidad, alineación y funcionamiento del teclado donde corresponda. | Las tareas se completan sin callejones, menús inaccesibles ni controles rotos; el visitante entiende la categoría, la siguiente acción educativa y quién produce el contenido. | **Suspenso:** control clave no funciona, navegación confusa/inaccesible, texto difícil de leer o ruta que exige un paso comercial para llegar a una guía. |
| **10 ene.** | Imágenes reales, pertinencia y licencias | Revisar fichas e índices: identificar que la imagen corresponde al animal/tema anunciado; abrir el archivo final; comprobar licencia compatible con publicación web, fuente y crédito; revisar alt descriptivo, pie y OG. Priorizar las cinco líneas de engorde y las imágenes que abren fichas de razas. | Cada imagen principal tiene archivo válido, tema correctamente representado, evidencia de licencia/permiso y atribución exigida; alt y pie describen lo visible; no hay una imagen genérica presentada como línea concreta. | **Suspenso:** licencia ausente/incompatible, atribución incompleta, archivo roto o imagen que no representa lo anunciado. **Bloqueado:** #1014, #988 u otra PR de imágenes/generación sigue abierta. |
| **11 ene.** | Recompilación y repetición de fallos | Ejecutar la compilación integral desde el `main` congelado; repetir automáticamente rutas, anclas, metadatos, sitemap y pruebas de generación. Revisar manualmente los fallos reportados en los bloques anteriores y el conjunto de URLs que #1060 observó en producción pero no en el árbol del repositorio. | Build completo con código 0; las pruebas automatizadas pasan; no hay fallos manuales críticos abiertos; el despliegue tiene una fuente de verdad documentada. | **Suspenso:** compilación incompleta, regresión o diferencia de contenido que no puede reconstruirse desde la fuente acordada. **Bloqueado:** el jefe maestro aún no decide cómo reconciliar el repositorio y lo publicado. |
| **12 ene.** | Dictamen y lista de pendientes | Consolidar resultados por bloque con URLs, evidencia reproducible, prioridad y responsable. Entregar a Juan un resultado de preparación; no abrir el formulario ni enviar la solicitud. | Todos los bloques aplicables aprobados o las excepciones están explícitamente aceptadas por Juan, sin atribuir garantía de aceptación externa. | **Suspenso:** queda cualquier fallo crítico sin dueño o se presenta como listo un bloque bloqueado. La decisión de enviar y la aprobación legal final son de Juan y quedan fuera del encargo. |

## Lista de verificación previa a cualquier decisión de envío

Marcar cada elemento solo con evidencia comprobable en la base congelada:

- [ ] La compilación integral de `main` termina correctamente y se conserva el commit auditado.
- [ ] Las páginas editoriales importantes tienen propósito propio, información útil y navegación interna pertinente.
- [ ] No quedan páginas editoriales indexables huérfanas confirmadas ni duplicidades sin decisión.
- [ ] Autoría, rol educativo de Juan, descargos y acceso a páginas legales son coherentes. La versión legal final queda pendiente de Juan.
- [ ] Enlaces internos y fuentes esenciales resuelven; los enlaces externos esenciales respaldan el texto.
- [ ] Sitemap, robots, canonicals, títulos, descripciones y OG están alineados en el conjunto final. Este plan no cambia `sitemap.xml`.
- [ ] Menú, navegación móvil, hubs, controles y rutas de primera visita funcionan y son legibles.
- [ ] Imágenes visibles de fichas e índices son pertinentes; se conoce su origen/licencia y se conserva la atribución necesaria.
- [ ] Las páginas editoriales no presentan tienda, afiliación ni llamada comercial incompatible con la instrucción vigente de Juan. Las PR de enlaces a ebooks se revisan antes de aceptarlas.[15]
- [ ] Las siete rutas públicas fuera del árbol local identificadas en #1060 tienen una fuente de verdad y una salida reproducible acordadas.[2]
- [ ] Juan revisa el informe final de auditoría y decide si se cumplen sus criterios internos.
- [ ] **Decisión de Juan:** envío de la solicitud de AdSense. Está fuera de este encargo y no debe iniciarse automáticamente.
- [ ] **Decisión de Juan:** aprobación legal final. Está fuera de este encargo; esta auditoría solo señala coherencia y accesibilidad.

La guía oficial de Google recomienda contenido único, original y relevante, navegación accesible e intuitiva y una experiencia de usuario excelente. También aconseja organizar texto e imágenes para que el visitante encuentre lo que busca. Esos puntos orientan los criterios anteriores, pero Google no garantiza la aprobación por completar una lista.[1]

## Riesgos residuales observables hoy

| Riesgo | Evidencia al corte | Qué lo cerraría |
|---|---|---|
| `main` todavía no representa todos los cambios editoriales pendientes. | 27 de las 38 PR de lotes #940 siguen abiertas; las siete PR del ciclo post-#940 ya se fusionaron. #1026, #927, #1014, #918 y #1027 están abiertas con conflictos.[4][5][8][9][11][12][7] | Jefe maestro decide cada PR; resolver conflictos; congelar un único `main`; repetir pruebas sobre esa base. |
| Diferencia entre contenido público y repositorio. | #1060 documenta siete rutas que respondían públicamente aunque no existían en el árbol inspeccionado, además de una discrepancia entre un manuscrito y su HTML local.[2] | Definir la fuente de verdad y demostrar que una compilación desde ella produce las rutas publicadas sin borrar contenido servido. |
| Canonical y estado de indexación de algunas rutas. | #1060 detectó ausencia de canonical en `criaderos.html` y tres canonicals de calculadoras que apuntan al hub; la intención de estos últimos quedó sin confirmar. #927 está conflictiva.[2][9] | Resolver #927; acordar si las calculadoras son alias o páginas independientes; cotejar todas las URLs indexables contra la regla acordada. |
| Pruebas técnicas de sitemap no se pueden cerrar sobre una base variable. | #1020 cambia fechas de sitemap/generación; #918 y otras PR también incluyen `sitemap.xml`.[10][11] | Integrar o cerrar las PR pertinentes, fijar base y comprobar sitemap, respuesta, robots y canonical de forma conjunta. No usar una simple igualdad de recuentos como único criterio. |
| Imágenes de fichas broiler y razas pendientes de verificación final. | #1014, con conflictos, cambia cinco fichas broiler, fuentes y medios. #988 toca `razas.html` y el constructor de fichas.[12][13] | Resolver esas PR y auditar el archivo que quedó en `main` contra su ficha de origen, licencia y crédito. Esta entrega no modifica las páginas índice. |
| La experiencia editorial puede mezclarse con módulos de venta o afiliación. | #1024 está abierta y propone enlaces a ebooks en el generador del blog. La regla actual de Juan excluye contenido comercial, tienda y afiliados.[15] | Jefe maestro y Juan deciden el alcance permitido; revisar páginas generadas y retirar del plan de aprobación cualquier módulo incompatible antes del corte final. Esto no se presenta como una predicción de rechazo de Google. |
| Legal y autoría esperan decisión de propietario. | #918, que afecta aviso legal, privacidad, condiciones, quiénes somos y sitemap, está conflictiva.[11] | Resolver la PR y obtener revisión final de Juan. Ningún documento de esta tarea sustituye su aprobación legal. |
| Persisten dudas sobre utilidad y estado de páginas que no son artículos. | #1060 no confirmó huérfanas editoriales por conteo bruto; pidió excluir herramientas, plantillas, páginas comerciales, redirects y `noindex`, y revisar la diferencia público/repositorio.[2] | Filtrar por tipo e indexabilidad, evaluar enlaces y propósito en contexto, y no suspender una página solo por su número de palabras. |

## Referencias

[1]: https://support.google.com/adsense/answer/7299563?hl=es "Google AdSense: comprobar si las páginas están preparadas"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/1060 "PR #1060 — auditoría post-#940"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/1063 "PR #1063 — bloqueos de prioridades"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/1071 "PR #1071 — cierre del ciclo post-#940"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/1056 "PR #1056 — cierre de lotes 1–38 de #940"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/1025 "PR #1025 — navegación contextual y generación del blog"
[7]: https://github.com/darmo1986/escuela-granja-rentable/pull/1027 "PR #1027 — migas y BreadcrumbList"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/1026 "PR #1026 — fichas de engorde y hubs educativos"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/927 "PR #927 — canonical y JSON-LD de Criaderos"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/1020 "PR #1020 — fechas del sitemap"
[11]: https://github.com/darmo1986/escuela-granja-rentable/pull/918 "PR #918 — páginas legales y autoría educativa"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/1014 "PR #1014 — imágenes de cinco líneas broiler"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/988 "PR #988 — imágenes de fichas de razas e índices"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pull/1072 "PR #1072 — índice Huevos por color"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/1024 "PR #1024 — accesos a ebooks en artículos"
[16]: https://github.com/darmo1986/escuela-granja-rentable/pull/870 "PR #870 — enlaces internos de guías, lote 1"
[17]: https://github.com/darmo1986/escuela-granja-rentable/pull/1053 "PR #1053 — ficha de Indian River integrada"
