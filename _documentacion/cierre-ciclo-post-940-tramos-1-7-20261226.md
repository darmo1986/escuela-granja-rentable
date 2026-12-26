# Cierre del ciclo post-#940 · Tramos 1–7

**Fecha de corte:** 26 de diciembre de 2026, 04:39 UTC

**Base revisada:** `origin/main` en `9bfcf68de15c77277424f49117567626b52ef548`

**Resultado del tramo 7:** no se encontró otra corrección clara y aplicable fuera de las nueve prioridades bloqueadas de #1060. Este PR contiene solo el cierre documental; no modifica páginas del sitio.

## Recuento de los siete tramos

El ciclo comprende siete tramos. Los primeros seis tienen PR abiertas y sin fusionar al momento de este corte. El tramo 7 es este documento de cierre.

| Tramo | PR | Entrega | Estado al corte |
|---|---:|---|---|
| 1 | [#1060][1] | Auditoría documental post-#940: inventario, coherencia y prioridades pre-AdSense. | Abierta, mergeable; documento base. |
| 2 | [#1061][3] | Retira la etiqueta «Lectura corta» de la tarjeta de una guía amplia de inicio a la cría de codornices. | Abierta, mergeable. |
| 3 | [#1063][2] | Registra el estado de las nueve prioridades bloqueadas y corrige la comprobación de rutas de dos aplicaciones de codornices. | Abierta, mergeable; documental. |
| 4 | [#1066][4] | Enlaza desde la guía sobre cuántas gallinas por gallo a la explicación de la diferencia entre puesta y fecundación. | Abierta, mergeable. |
| 5 | [#1067][5] | Añade desde la guía de limpieza de cama de codornices un enlace contextual a alojamiento seguro. | Abierta, mergeable. |
| 6 | [#1070][6] | Enlaza desde la guía sobre si hace falta un gallo al hub de gallinas ponedoras. | Abierta, mergeable. |
| 7 | [PR de este documento] | Cierre del ciclo: recuento, orden recomendado de revisión/fusión y estado pre-AdSense. | Rama nueva; sin fusionar. |

Los tramos 2, 4, 5 y 6 contienen correcciones puntuales de navegación o etiquetado. Los tramos 1, 3 y 7 son documentales. Ninguno de esos cambios resuelve por sí solo los bloqueos de las nueve prioridades originales.

## Por qué no se aplicó otro cambio de página

La consulta viva mostró **305 PR abiertas**. El `main` revisado seguía en el mismo commit del informe #1060. Las nueve prioridades siguen sin ofrecer una corrección nueva que pueda aplicarse sin solapar trabajo abierto o sin una decisión del mantenedor.[1][2]

| Prioridad de #1060 | Estado actual relevante | Decisión |
|---|---|---|
| Meta de Newcastle | El HTML de `blog/enfermedad-newcastle-gallinas.html` sigue en las PR abiertas #66 y #67. | No insistir ni editar una copia paralela. |
| Cifras de puesta de razas | `blog/mejores-razas-gallinas-ponedoras.html` aparece en #30, #66 y #67, entre otras PR de la misma línea de trabajo. | Esperar la revisión de esas ramas antes de reconciliar cifras. |
| Meta de `pollos-engorde.html` | El hub está en PR abiertas #80, #805, #888, #925, #968, #973, #980 y #986. | Omitir la meta hasta que se resuelva la cobertura del hub. |
| Enlace desde el pilar de engorde | El pilar `blog/pollos-de-engorde.html` aparece en #24, #28, #30, #66 y #67. El destino `blog/alimentacion-pollos-engorde-fases.html` está en #870, #66 y #67; #1025 y #1027 modifican navegación/generación compartida. | No editar el pilar ni su destino en paralelo. Revalidar después de esas PR. |
| Enlaces desde el pilar de ponedoras | `blog/gallinas-ponedoras.html` aparece en #24, #28, #30, #66 y #67. El destino de picaje está en #985 y la guía de renovación en #67. | Evitar duplicar cambios de esas páginas. |
| Accesos desde `enfermedades.html` | El portal y su JS están en #1026, que figura con conflictos; la metadata de Marek está en #991. | Esperar la resolución de #1026 y comprobar la navegación funcional. |
| Navegación de codornices | `blog/cuidados-codornices.html` está en #1061; `blog/codornices-ponedoras-cuidados.html` en #870 y `blog/codornices-no-ponen-causas.html` en #872. Otras guías y herramientas tienen PR abiertas según el registro de bloqueos. | No repetir enlaces o cambios de etiqueta mientras esas rutas sigan en revisión. |
| Diferencia entre producción y repositorio | Siete rutas públicas no constan en el árbol auditado de `main`. La auditoría dejó la fuente de verdad pendiente de decisión del mantenedor. | No crear ni sustituir contenido publicado sin esa decisión. |
| Canonical de `criaderos.html` | La página está en PR abiertas; #927, que aborda canonical y JSON-LD, figura con conflictos. | No abrir una corrección paralela. Resolver el conflicto y verificar el resultado en `main`. |

También se revisó la guía de integración de pollitas. Su manuscrito ya enlaza, junto al apartado de comida, a la guía sobre alimentación de aves de distintas edades. La página de origen no tiene PR abierta, pero el destino está en #965; no había un enlace contextual ausente que justificara duplicar el cambio. La guía sobre convivencia de dos gallos ya enlaza al proceso de introducción de un gallo nuevo y ofrece artículos relacionados pertinentes. No se añadieron enlaces por cantidad.

## Orden recomendado para revisar y fusionar las PR del ciclo

La fusión corresponde al jefe maestro. El orden propuesto separa el registro de auditoría de las correcciones y deja el cierre para el final.

| Orden | PR | Qué aporta y qué permite revisar después |
|---:|---:|---|
| 1 | #1060 | Incorpora el inventario y el mapa de prioridades que sirven de base al ciclo. Es un documento; no cambia el sitio. |
| 2 | #1063 | Incorpora la comprobación posterior de bloqueos y el estado de las prioridades. Se recomienda después de #1060 porque depende de ese inventario. Tampoco cambia el sitio. |
| 3 | #1061 | Corrige una etiqueta poco fiel en una tarjeta de codornices. Permite revisar esa señal de navegación desde `main`. |
| 4 | #1066 | Añade un enlace entre dos guías sobre gallinas y gallos. Mejora la navegación contextual en ese tema. |
| 5 | #1067 | Añade el acceso de limpieza de cama a alojamiento seguro de codornices. Mejora la continuidad entre esas dos guías. |
| 6 | #1070 | Añade el acceso desde la guía de gallo al hub de ponedoras. Completa una ruta de navegación hacia el contenido de puesta para consumo. |
| 7 | PR de este documento | Registra el resultado final del ciclo y su estado pre-AdSense. Conviene fusionarlo después de las PR anteriores para que el cierre quede al final de la secuencia. |

Las PR #1061, #1066, #1067 y #1070 son independientes entre sí y no destraban las nueve prioridades de #1060. Al corte, las seis PR anteriores de este ciclo estaban abiertas y marcadas como mergeable. No se fusionó ninguna desde esta tarea.

## Bloqueos que deben resolverse para retomar las prioridades

La fusión de las PR del ciclo no basta para hacer elegibles las prioridades originales. Antes del siguiente cambio, conviene reconsultar la lista viva y revisar los diffs de las PR que afectan los mismos archivos.

1. Revisar #1025 y #1027, ambas abiertas y mergeable, por sus cambios de navegación y generación compartida. Después, comprobar el HTML construido desde `main` antes de intervenir en los pilares.
2. Revisar #985 para picaje y #991 para la metadata de Marek. Ambas estaban abiertas y mergeable. Luego volver a evaluar si los pilares necesitan un enlace contextual.
3. Resolver los conflictos de #1026 antes de usar su versión de `enfermedades.html` o las fichas de engorde. Al hacerlo, preservar los cambios de Indian River ya integrados por #1053.
4. Resolver el conflicto de #927 y cotejar canonical y JSON-LD de Criaderos con la navegación de #1027.
5. Revisar #870 y #872 y las demás PR que cubren destinos de codornices. Repetir la auditoría de enlaces solo después de que el contenido y los destinos hayan quedado en `main`.
6. Para las prioridades 1–3, volver a identificar todas las PR activas en los archivos fuente, páginas generadas y hubs afectados. La lista debe refrescarse antes de cada edición; no se recomienda una fusión masiva por el solo hecho de compartir área temática.

Estos pasos son una secuencia de revisión, no una autorización para fusionar. Si una PR cambia de estado o aparece otro conflicto, se debe ajustar el orden desde el chat principal.

## Estado pre-AdSense al 26 de diciembre de 2026

De los 38 lotes de la ejecución de #940, cinco PR figuran fusionadas: #941, #943, #947, #951 y #953. Treinta y tres siguen abiertas para revisión y fusión, desde #948 y #962 hasta #1056. La #964 figura con conflictos; las otras 32 del grupo están marcadas como mergeable al corte. La ficha de Indian River de #1053 ya está integrada y no se cuenta entre las PR pendientes.[1][7][8]

Las seis PR previas del ciclo post-#940 (#1060, #1061, #1063, #1066, #1067 y #1070) siguen abiertas y sin fusionar. La PR de este cierre es una séptima entrega documental. El estado mergeable no equivale a una revisión aprobada ni a contenido integrado.

El sitio **sigue en preparación**. Después de las revisiones y fusiones, falta ejecutar desde `main` la compilación integral, verificar enlaces y metadatos en el resultado generado, probar navegación y controles en dispositivos móviles y resolver la diferencia documentada entre repositorio y contenido público. También queda pendiente la reindexación y la reauditoría final de enero decididas por Juan. No se inició sesión en Google, no se consultó Search Console y no se envió solicitud a AdSense. La guía de Google recomienda contenido original y útil, navegación clara y una experiencia funcional, pero no garantiza la aceptación de una solicitud.[17]

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/pull/1060 "PR #1060 — Auditoría post-#940"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/1063 "PR #1063 — Estado de prioridades bloqueadas"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/1061 "PR #1061 — Etiqueta de guía de codornices"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/1066 "PR #1066 — Enlace de guía de gallinas y gallos"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/1067 "PR #1067 — Enlace sobre alojamiento de codornices"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/1070 "PR #1070 — Enlace al hub de ponedoras"
[7]: https://github.com/darmo1986/escuela-granja-rentable/pull/1056 "PR #1056 — Cierre de los lotes 1–38 de #940"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/1053 "PR #1053 — Ficha de Indian River integrada"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/1025 "PR #1025 — Enlaces contextuales y generación del blog"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/1027 "PR #1027 — Migas y BreadcrumbList"
[11]: https://github.com/darmo1986/escuela-granja-rentable/pull/1026 "PR #1026 — Fichas de engorde y hubs educativos"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/927 "PR #927 — Canonical y JSON-LD de Criaderos"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/985 "PR #985 — Artículo de picaje de ponedoras"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pull/991 "PR #991 — Metadatos del artículo de Marek"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/870 "PR #870 — Enlaces internos de guías principales, lote 1"
[16]: https://github.com/darmo1986/escuela-granja-rentable/pull/872 "PR #872 — Enlaces internos de guías principales, lote 2"
[17]: https://support.google.com/adsense/answer/7299563?hl=es "Google AdSense: Deja tus páginas listas para AdSense"
