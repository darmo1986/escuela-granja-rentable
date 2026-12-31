# Bloque 5 — Navegación y primera visita

El Bloque 5 queda **SUSPENDIDO provisionalmente**: las rutas de aprendizaje y los menús principales funcionaron en las pruebas realizadas, pero la búsqueda global no mostró resultados ni respuesta de búsqueda y «Configurar cookies» no abrió una interfaz de preferencias. El criterio del plan requiere completar las tareas sin callejones ni controles rotos; estos dos fallos observados impiden aprobar el bloque.[1]

**Corte:** sitio público consultado el 27 de diciembre de 2026, aproximadamente 22:37–22:41 UTC. La inspección de código y el estado de GitHub son solo contexto; la calificación describe la experiencia pública, no cambios aún pendientes de fusión.

## Checklist del Bloque 5

| Punto | Estado | Evidencia y alcance |
|---|---|---|
| Portada, categoría y siguiente paso educativo | **Aprobado** | La portada carga y presenta una propuesta de aprendizaje sobre crianza de gallinas y otras aves, un curso gratuito de cinco lecciones y hojas de trabajo. El acceso a guías probadas no exigió registro, pago ni paso comercial. La pantalla móvil inicial muestra el curso y sus acciones educativas en el primer recorrido.[2][3] |
| Menú principal y desplegable en escritorio | **Aprobado** | A 1280×1100, «Aprender» abrió el menú con Razas, Guías prácticas, Enfermedades, Curso gratis y Artículos. En teclado, Tab enfocó «Saltar al contenido»; Enter llevó a `/#contenido`. Escape cerró el desplegable y Enter lo volvió a abrir; se observó foco visible y el cambio de `aria-expanded`.[2] |
| Navegación móvil | **Aprobado en viewport** | Con Chromium a 390×844, el botón «Menú» pasó de `aria-expanded=false` a `true`; «Aprender» se pudo abrir y expuso sus cinco enlaces. `scrollWidth` y `clientWidth` fueron ambos 390 px, sin desbordamiento horizontal. Las cajas medidas de los controles superiores quedaron dentro del viewport. Esto no sustituye una prueba en dispositivo físico ni con lector de pantalla.[2] |
| Guías por especie, hubs y migas | **Aprobado en tareas probadas** | Desde «Aprender», «Guías prácticas» abrió `/guias.html`, con la miga «Inicio › Guías». El filtro mostró cinco recursos para ponedoras, tres para engorde y tres para codornices. Los resultados incluyeron recursos de alimento/manejo y registros; no se auditó exhaustivamente cada tarjeta ni todas las anclas del sitio.[3] |
| Enfermedades y orientación de primera visita | **Aprobado en tarea probada** | `/enfermedades.html` mostró el aviso de que el contenido no reemplaza diagnóstico o tratamiento veterinario. El filtro de estornudos/secreción mostró «Coriza infecciosa». Esta prueba no valida clínicamente el contenido ni sustituye el Bloque 2 de legales/autoría.[4] |
| Búsqueda global | **Suspendido** | Al enviar «ponedoras» desde el campo principal, la URL pasó a `/?q=ponedoras`, pero el título siguió siendo el de la portada, el campo quedó vacío y el encabezado y contenido principal continuaron mostrando la portada, sin lista ni estado de resultados para la consulta. La búsqueda no completó la tarea observada.[2] |
| Configuración de cookies/consentimiento | **Suspendido** | En el pie, «Configurar cookies» es un enlace `href="#"` con atributo `data-cookie-config`. Al activarlo, la URL no mostró navegación a una pantalla de preferencias y no apareció ningún panel visible de cookies; el nodo de diálogo presente en el DOM estaba oculto y correspondía al inicio de sesión, no a preferencias. No se guardó ni cambió ninguna opción.[2][17] |
| Quién publica y cómo contactar | **Aprobado para acceso** | `/quienes-somos.html` identifica a Juan y al Equipo editorial, y aclara que no se trata de una acreditación veterinaria. `/contacto.html` carga y explica que el formulario abrirá la aplicación de correo. No se rellenó ni envió el formulario.[5][6] |
| Aviso legal, privacidad, cookies y condiciones: disponibilidad | **Aprobado solo para carga** | Las cuatro páginas, además de Quiénes somos y Contacto, respondieron HTTP 200 y mostraron su encabezado. No se emite dictamen sobre suficiencia o corrección legal: esa revisión corresponde al Bloque 2 y la aprobación legal final es de Juan.[5][6][7][16][17][18] |
| Lectura móvil y controles restantes | **Bloqueado parcialmente** | La captura de 390×844 permitió leer el titular y las acciones principales, sin recorte horizontal observado; no se midieron contraste, ampliación de texto, lector de pantalla, hardware real ni todos los controles y estados de los carruseles. No se convierte esa falta de cobertura en un suspenso funcional adicional.[2] |

## Dictamen y dependencias

El dictamen agregado sigue **SUSPENDIDO**, no aprobado: el menú, los filtros por especie y las rutas educativas probadas funcionan, y el visitante puede encontrar el curso y la autoría; en cambio, fallan dos controles relevantes de primera visita: búsqueda global y configuración de cookies. Las guías probadas abrieron sin compra o registro. No se siguieron módulos de pago, no se inició sesión, no se enviaron formularios y no se cambió ninguna preferencia.

Al corte de GitHub de las 22:37 UTC, las PR documentales de los Bloques 1–4 —#1110, #1117, #1119 y #1121— y el plan #1109 seguían abiertas. Entre cambios de sitio pertinentes, #1028 (cookies) estaba abierta y CLEAN; #1027 (migas) abierta y DIRTY; #1123 (jerarquía de migas) y #1037 (carrusel) abiertas y CLEAN. No se presupone que ninguna esté desplegada ni que su contenido ya corrija lo observado.[8][9][10][11][12][13][14][15]

La repetición final de navegación debe hacerse sobre un `main` congelado después de que jefe maestro decida las PR que afectan estos controles: volver a probar cookies tras #1028; migas y rutas interiores tras #1027 y #1123; y carrusel tras #1037. #1117 es la referencia documental abierta para legales/autoría; el acceso comprobado aquí no reemplaza esa revisión ni la decisión legal de Juan. Este informe nuevo solo añade `_documentacion/bloque5-navegacion-primera-visita-20261227.md`; no modifica páginas del sitio, `razas.html` ni `sitemap.xml`, y no comparte archivo con las PR abiertas consultadas.

## Qué queda en la secuencia de enero

Según el plan #1109, después de navegación/primera visita corresponden: **Bloque 6 (10 de enero):** imágenes de fichas e índices, pertinencia, licencias, créditos, alt y OG; **Bloque 7 (11 de enero):** recompilación desde `main` congelado y repetición de fallos, rutas, anclas, metadatos y pruebas; **Bloque 8 (12 de enero):** consolidar el dictamen y sus pendientes para Juan.[1] El envío de AdSense y la aprobación legal final quedan expresamente fuera de esta tarea y bajo decisión de Juan. No se inició ninguna solicitud.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/pull/1109 "Plan de re-auditoría final pre-AdSense · enero 2027"
[2]: https://granjarentable.com/ "Portada pública de Granja Rentable"
[3]: https://granjarentable.com/guias.html "Guías prácticas"
[4]: https://granjarentable.com/enfermedades.html "Enfermedades"
[5]: https://granjarentable.com/quienes-somos.html "Quiénes somos"
[6]: https://granjarentable.com/contacto.html "Contacto"
[7]: https://granjarentable.com/aviso-legal.html "Aviso legal"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/1110 "PR #1110 — Bloque 1: inventario"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/1117 "PR #1117 — Bloque 2: legales y autoría"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/1119 "PR #1119 — Bloque 3: enlaces internos y fuentes"
[11]: https://github.com/darmo1986/escuela-granja-rentable/pull/1121 "PR #1121 — Bloque 4: sitemap, robots, canonical y metadatos"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/1028 "PR #1028 — enlaces y controles de cookies"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/1027 "PR #1027 — migas y datos estructurados"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pull/1123 "PR #1123 — jerarquía de migas"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/1037 "PR #1037 — carrusel y diapositivas"
[16]: https://granjarentable.com/privacidad.html "Política de privacidad"
[17]: https://granjarentable.com/cookies.html "Política de cookies"
[18]: https://granjarentable.com/condiciones-venta.html "Condiciones de venta"
