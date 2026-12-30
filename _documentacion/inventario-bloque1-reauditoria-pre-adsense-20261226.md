# Inventario y coherencia — reauditoría pre-AdSense, Bloque 1

**Corte:** 26 de diciembre de 2026, 23:42 UTC. **Base local revisada:** `origin/main` en `ee627ce8ec003963bdfaeb16fffbfaf6019edc0c`, el mismo commit registrado en el plan #1109 a las 22:36 UTC [1][2]. Este es un informe provisional de solo lectura; no certifica aceptación de AdSense ni sustituye los bloques de enero.

## Cambios respecto a #1109

| Punto | Estado al corte | Cambio o consecuencia para el plan |
|---|---|---|
| Base de `main` | Sin cambio: sigue en `ee627ce8`. | Los hallazgos de árbol del plan pueden compararse en el mismo commit. GitHub muestra 290 PR abiertas, incluida #1109; el plan registró 289. Es un cambio neto de una en el conteo, sin atribuirlo a una PR concreta. [1][2][6] |
| Ciclo post-#940 | Todas las PR #1060–#1072 constan fusionadas; también #1053. | El orden recomendado en #1071 ya se completó: #1060 → #1063 → #1061 → #1066 → #1067 → #1070 → #1071. No queda una dependencia de fusión de ese ciclo; #1072 añade al `main` la actualización del constructor y del índice de huevos por color. [3][4][19] |
| Ejecución de #940 | 11 fusionadas: #941, #943, #947, #951, #953, #1050, #1051, #1052, #1054, #1055, #1056. Siguen abiertas 27: #948, #962, #964, #965, #982, #984, #985, #987, #990, #991, #994, #995, #998, #1000, #1003, #1004, #1007, #1008, #1011, #1012, #1017, #1018, #1021, #1023, #1029, #1031 y #1033; ninguna consta cerrada sin fusionar. | El cierre documental #1056 ya está integrado, pero sus cambios aún no están todos en `main`. Las 27 PR requieren decisión de jefe maestro; no se cuentan como correcciones implementadas. [5][6] |
| Dependencias técnicas/editoriales relevantes | Abiertas: #918 (conflictiva, legales/autoría), #927 (conflictiva, canonical/JSON-LD), #1014 (conflictiva, imágenes broiler), #1026 (conflictiva, fichas/hubs), #1027 (conflictiva, migas/datos estructurados); #1020, #1024, #1025, #988, #1041, #870, #872, #985 y #991 constan mergeable. | La recomendación de #1071 no resuelve estas PR. Deben revisarse por alcance antes de congelar el `main` de enero; #1026 debe preservar la ficha Indian River ya integrada por #1053. #1024 necesita una decisión de compatibilidad con la regla de Juan contra módulos comerciales/tienda/afiliados. #918 requiere revisión legal final de Juan. No se solicita ni ejecuta ninguna fusión aquí. [7]–[16][20]–[23] |

## Checklist del Bloque 1

| Punto | Dictamen | Evidencia y límite de lo comprobado |
|---|---|---|
| Corte e inventario de PR | **APROBADO** | `origin/main` conserva el hash de #1109. La lista de lotes #940 y el estado de las dependencias se refrescaron contra GitHub; hay 290 PR abiertas contando #1109. Este dictamen aprueba el inventario, no las PR pendientes. [1]–[7] |
| Rutas públicas ausentes del árbol | **SUSPENSO / requiere decisión** | Siete URLs que #1060 registró como ausentes del árbol de `main` respondieron HTTP 200 al repetir GET a las 23:40 UTC: [comparativa patos/gallinas](https://granjarentable.com/blog/patos-vs-gallinas-ponedoras-comparativa-real.html), [errores de patos](https://granjarentable.com/blog/patos-errores-comunes-agua-pienso-cama.html), [costes de huevos de pato](https://granjarentable.com/blog/patos-costes-margen-venta-huevos-pato.html), [gallina clueca](https://granjarentable.com/blog/gallina-clueca-quitar-cluequez.html), [ventilación y amoníaco](https://granjarentable.com/blog/ventilacion-amoniaco-gallinero.html), [costes de engorde de patos](https://granjarentable.com/blog/patos-costes-margen-engorde-carne-desplumado.html) y [ayudas de salmonela](https://granjarentable.com/noticias/ayudas-salmonela-andalucia.html). No se conoce con esta comprobación qué fuente genera o mantiene las páginas públicas. No crear sustitutos ni redirecciones sin decidir fuente de verdad. [17] |
| Sitemap, títulos, descripciones y canonical | **APROBADO parcial / SUSPENSO en canonical** | En `ee627ce`: 303 `<loc>` y 303 valores únicos; 776 archivos HTML; todas las URLs del sitemap tienen HTML local; cero título o descripción ausente, cero grupos de duplicados exactos normalizados y cero `noindex` dentro del sitemap. `criaderos.html` es la única URL del sitemap sin canonical. El conteo no prueba que metadatos similares sean editorialmente distintos ni reemplaza la revisión de intención de canonical. #927 sigue conflictiva. [1][8] |
| Huérfanas y navegación por enlaces estáticos | **BLOQUEADO para confirmación editorial** | `/ayudas/` es el único destino del sitemap sin enlace interno entrante detectado al recorrer anchors estáticos de 776 HTML. Es candidato a prueba manual, no una huérfana editorial confirmada: este pase no ejecutó navegación dinámica/móvil. `contacto.html` no está en sitemap, pero el scanner detectó 1.959 referencias internas; no se clasifica como huérfana. [1][17] |
| Páginas prioritarias de ponedoras, engorde y codornices | **APROBADO parcial / quedan cotejos** | Los recuentos extraídos de `<main>` son: `pollos-engorde.html` 1.159 palabras; `comparativas.html` 1.191; `enfermedades.html` 979; `pollos/indian-river.html` 1.049; `blog/gallinas-ponedoras.html` 1.150; `blog/cuidados-codornices.html` 654. Por tanto, los antiguos valores de 57/245 y “ficha ligera” de #1060 ya no describen esta base. `pollos-engorde.html` enlaza ocho fichas, mientras la meta enumera siete etiquetas y usa “Hubbard” genérico: discrepancia descriptiva que requiere confirmar la correspondencia editorial; #1026 sigue abierta/conflictiva. [1][9][17] |
| Candidatas de contenido corto | **BLOQUEADO para dictamen de calidad** | El listado de menor extensión incluye `blog/piojos-acaro-rojo-tabla.html` (438 palabras), `blog/yema-naranja-que-darles.html` (460) y `blog/coste-mantener-10-gallinas.html` (482). Son candidatas a lectura cualitativa, no “contenido pobre” por sí solas. La posible fusión editorial de los dos artículos de ácaros sigue diferida; no se ejecuta. #1060 también dejó para cotejo la meta sobre declaración obligatoria de Newcastle y la coherencia de cifras entre razas y fichas. [3][17] |
| Legales, contacto y autoría | **BLOQUEADO para aprobación final** | Aviso legal, privacidad, cookies, condiciones de venta, contacto y quiénes somos existen en `main`; las primeras cinco salvo contacto, y quiénes somos, aparecen en sitemap. `contacto.html` recibe enlaces estáticos. Quiénes somos identifica a Juan Pablo González García como publicador, los artículos al Equipo Editorial y el carácter educativo/no diagnóstico veterinario. La página de condiciones describe compras de ebooks. Privacidad menciona el identificador de publicidad de la app Registro de pollos; cookies aclara que la web ya no carga la red anterior y que la app tiene su propia política. El alcance está explicado en los cuerpos, aunque las descripciones sociales pueden prestarse a lectura ambigua; revisar contexto sin afirmar contradicción. #918 sigue conflictiva y la revisión legal final es de Juan. [1][7] |
| Licencias de imágenes y experiencia dinámica | **BLOQUEADO para enero** | #1014 (cinco fichas broiler) está conflictiva; #988 (índice/constructor de razas) sigue abierta y mergeable. Este inventario no reabrió cada licencia, no hizo una inspección visual exhaustiva y no probó menús, móvil, teclado ni formularios dinámicos. [10][11] |

**Alcance geográfico:** España, México, Perú, EE. UU., Argentina y Colombia se mantienen como prioridad de revisión, conforme al plan. En este tramo no se consultó Search Console ni se infieren métricas actuales por país.

## Qué queda exactamente para enero

Se conserva la secuencia y los criterios del plan #1109; los resultados de este Bloque 1 son provisionales hasta la base congelada [2]:

1. **5 de enero — base, contenido original y utilidad.** Registrar commit y PR abiertas; revisar páginas indexables de ponedoras, engorde y codornices, propósito, valor propio, fuentes y enlaces; separar hubs, fichas, herramientas, `noindex` y redirecciones. Suspenso solo por falta comprobable de propósito/valor, duplicidad no resuelta o huérfana editorial confirmada; bloqueado si la página cambia en una PR pendiente.
2. **6 de enero — legales y autoría.** Revisar aviso, privacidad, cookies, condiciones, contacto, quiénes somos, firmas y descargos; confirmar rol educativo de Juan, accesos desde menú/pie y coherencia entre textos. La aprobación legal final queda fuera del encargo y corresponde a Juan.
3. **7 de enero — enlaces internos y fuentes.** Probar enlaces locales/anclas, destinos, redirecciones y fuentes; comprobar rutas desde pilares de ponedoras, engorde y codornices. Separar 404 reales de plantillas, navegación, `noindex` y alias.
4. **8 de enero — sitemap, robots, canonical y metadatos.** Cotejar URLs servidas, sitemap, directivas de indexación, canonical y títulos/descripciones/OG/Twitter en la base final. Resolver la ausencia en `criaderos.html` y confirmar si los canonicals de calculadoras son alias intencionales; no modificar sitemap en este tramo.
5. **9 de enero — navegación y primera visita.** Probar portada, menú, hubs, migas, controles y contacto en escritorio/móvil, legibilidad y teclado; completar tareas de entrada educativa sin callejones ni controles rotos.
6. **10 de enero — imágenes.** Verificar pertinencia real, archivo, origen/licencia/atribución, alt, pie y OG en fichas e índices; priorizar cinco líneas broiler y fotos de fichas de razas tras decisiones sobre #1014/#988.
7. **11 de enero — compilación y repetición.** Compilar el `main` congelado y repetir pruebas de rutas, enlaces, metadatos, sitemap y generación; reconciliar las siete rutas públicas con una fuente de verdad y salida reproducible. Si esa decisión no existe, marcar bloqueado.
8. **12 de enero — dictamen.** Consolidar evidencia reproducible, fallos y pendientes por bloque. La decisión de enviar AdSense y la aprobación legal final pertenecen a Juan; no se abre ni envía solicitud.

### Decisiones de dependencia

- La secuencia post-#940 de #1071 ya está satisfecha y no debe repetirse como trabajo pendiente. Las 27 PR abiertas de lotes #940 siguen requiriendo revisión individual; no es necesario fusionarlas todas para auditar, pero una que toque el archivo evaluado bloquea el dictamen de esa página.
- Antes de congelar la base, jefe maestro debe decidir las PR relevantes identificadas por #1109: #918 (legal/autoría), #927 (canonical/JSON-LD), #1025/#1027 (enlaces, generación y migas), #1026 (hubs/fichas), #1020 (sitemap), #1014/#988 (imágenes e índices). Si siguen abiertas el día de su bloque, registrar **bloqueado**, no auditar su rama como si fuera `main`. #1024 requiere además decisión de Juan/jefe maestro sobre compatibilidad con “sin comercial”. [7]–[16]
- Se puede adelantar sin fusiones: preparar matrices URL/criterio y licencia, ordenar evidencias ya registradas y repetir comprobaciones de solo lectura sobre `ee627ce`. No se puede aprobar la versión final de páginas con PR pendientes ni emitir dictamen final de build/despliegue.

## Riesgos residuales que siguen abiertos

1. **Repositorio y publicación no coinciden:** siete rutas públicas responden 200 sin archivo correspondiente en el árbol revisado. Cierra al documentar fuente de verdad y reproducirlas desde una compilación acordada.
2. **Canonical de criaderos:** `criaderos.html` carece de canonical en el snapshot; #927 sigue conflictiva. Cierra al integrar o cerrar la decisión y revalidar el HTML servido.
3. **Descubrimiento de `/ayudas/`:** cero enlaces entrantes estáticos. Cierra solo con inspección de navegación/menú y propósito editorial; no etiquetarla como huérfana sin esa comprobación.
4. **Descripción del hub de engorde:** ocho fichas frente a siete nombres agrupados en la meta; confirmar si “Hubbard” representa una o más fichas y ajustar solo después de resolver #1026.
5. **Coherencia legal y de autoría:** #918 conflictiva; comprobar que las descripciones sociales distingan con claridad la web de la app (cuyo SDK publicitario describe privacidad), y obtener revisión final de Juan. El texto actual no prueba por sí solo una contradicción entre ambos ámbitos.
6. **Imágenes:** verificar resultados de #1014/#988 después de resolverlas; este corte no certifica licencias ni correspondencia visual de cada archivo.
7. **Dudas editoriales heredadas:** validar el alcance geográfico de la afirmación de Newcastle y cifras de razas contra fuentes antes de cualquier ajuste; la fusión de artículos de ácaros continúa diferida.

**Estado pre-AdSense al corte:** el inventario técnico de títulos/descripciones exactos no detecta duplicados; eso no basta para considerar el sitio listo. Permanecen bloqueos de canonical, fuente de verdad de siete URLs, revisión cualitativa, navegación/experiencia, imágenes y aprobación legal. No se envía la solicitud; la decide Juan después de la reauditoría final y la reindexación.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/commit/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c "Snapshot de origin/main"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/1109 "PR #1109 — plan de reauditoría enero 2027"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/1071 "PR #1071 — cierre del ciclo post-#940"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/1072 "PR #1072 — constructor e índice de huevos por color"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/1056 "PR #1056 — cierre de lotes 1–38 de #940"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pulls?q=is%3Apr+is%3Aopen "Pull requests abiertas en GitHub"
[7]: https://github.com/darmo1986/escuela-granja-rentable/pull/918 "PR #918 — páginas legales y autoría"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/927 "PR #927 — canonical y JSON-LD"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/1026 "PR #1026 — hubs y fichas de engorde"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/1027 "PR #1027 — migas y BreadcrumbList"
[11]: https://github.com/darmo1986/escuela-granja-rentable/pull/1014 "PR #1014 — imágenes de fichas broiler"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/1020 "PR #1020 — sitemap y generación de fichas"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/1025 "PR #1025 — enlaces contextuales y generador"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pull/1024 "PR #1024 — enlaces a ebooks; requiere decisión sobre alcance comercial"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/988 "PR #988 — imágenes e índice de razas"
[16]: https://github.com/darmo1986/escuela-granja-rentable/pull/1041 "PR #1041 — navegación/paginación"
[17]: https://github.com/darmo1986/escuela-granja-rentable/pull/1060 "PR #1060 — auditoría de coherencia global"
[18]: https://support.google.com/adsense/answer/7299563?hl=es "Guía oficial de Google AdSense"
[19]: https://github.com/darmo1986/escuela-granja-rentable/pull/1053 "PR #1053 — ficha Indian River integrada"
[20]: https://github.com/darmo1986/escuela-granja-rentable/pull/870 "PR #870 — enlaces de guías"
[21]: https://github.com/darmo1986/escuela-granja-rentable/pull/872 "PR #872 — enlaces de guías"
[22]: https://github.com/darmo1986/escuela-granja-rentable/pull/985 "PR #985 — estado abierto y mergeable"
[23]: https://github.com/darmo1986/escuela-granja-rentable/pull/991 "PR #991 — estado abierto y mergeable"
