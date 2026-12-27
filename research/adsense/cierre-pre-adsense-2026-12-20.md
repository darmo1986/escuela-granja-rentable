# Cierre del plan de competencia y estado pre-AdSense

**Corte de PRs:** 20 de diciembre de 2026, 13:38 UTC.
**Conclusión:** el plan de competencia termina en la Fase 8; no contiene una Fase 9. Aún no recomendaría solicitar AdSense. Hay **42 PRs abiertos** de este pipeline que esperan revisión, y después de revisarlos todavía quedan verificaciones de producción, decisiones editoriales y pendientes de contenido y privacidad. No se envió ninguna solicitud.

El recuento refleja los PR abiertos comprobados antes de crear este informe. El informe se entrega en su propia rama y PR documental, también sin fusionar.

## PRs abiertos del pipeline

Cada enlace lleva al PR en GitHub. Todos constaban como `OPEN` en el corte indicado; el detalle a continuación resume el alcance publicado en sus descripciones.

### Trámites, sanidad, equipamiento y escala

| PR | Aporte declarado |
|---|---|
| [#794][1] | Amplía México con trámites pecuarios y avícolas, registro SENASICA aplicable y diferencias entre traspatio, pequeña producción y actividad comercial, con límites por estado y municipio. |
| [#795][2] | Actualiza Perú: registro según criterios del Anexo 11, empadronamiento de traspatio en zonas definidas, ASAF y competencia municipal. |
| [#796][3] | Distingue en Estados Unidos NPIP, movimientos interestatales, reglas FDA para huevos y supuestos AFO/CAFO de EPA, sin tratar los niveles como categorías federales universales. |
| [#797][4] | Precisa Argentina para autoconsumo y actividad comercial, incluyendo RENSPA y los límites de la exención descrita en la ficha. |
| [#799][5] | Amplía Colombia con RSPP, trámites por actividad, bioseguridad y dependencias territoriales/ambientales; documenta diferencias entre fuentes del ICA. |
| [#800][6] | Amplía Chile con FIE/RUP, DEA, alcance de manuales SAG y dependencias de SEREMI o municipio. |
| [#801][7] | Añade Bolivia con RUNSA, categorías, traspatio y codornices; marca ambigüedades de clasificación que requieren consulta a SENASAG. |
| [#802][8] | Añade guía educativa de signos generales y notificación en 15 países, con derivación veterinaria y sin dosis ni protocolos clínicos. |
| [#803][9] | Añade guía comparativa de equipo para pollos de engorde, ponedoras y codorniz por sistema y escala, además de cambios de manejo al escalar. |
| [#804][10] | Añade guía de saltos de escala para engorde, ponedoras y codornices: trámites, bioseguridad, equipo, mano de obra, registros y densidades con alcance técnico. |
| [#836][37] | Añade guía documentada sobre bebederos, componentes, comparación por escala, diagrama, fuentes y entrada en Guías/sitemap. |

### Enlazado, autoría, componentes y SEO técnico

| PR | Aporte declarado |
|---|---|
| [#805][11] | Mejora enlaces entre fichas, guías, artículos, salud y trámites; actualiza títulos y descripciones de categorías y artículos prioritarios sin atribuir Search Console por URL. |
| [#806][12] | Aclara autoría y procedencia de datos, distingue estudios, simulaciones y plantillas, y retira promoción de la página «Quiénes somos» según el alcance del PR. |
| [#807][13] | Retira ebooks, tienda, comparativas y afiliación de navegación y pies comunes; incluye verificaciones, pero no modifica las páginas de venta. |
| [#809][14] | Corrige dos enlaces de fragmento hacia el encabezado vigente de la guía de nidales. |
| [#810][15] | Añade canonical a `criaderos.html`, coincidente con la URL del sitemap. |
| [#811][16] | Completa metadatos Open Graph de la app de gallinas con valores de página y URL canónica existentes. |
| [#812][17] | Completa Open Graph de la app de codornices para carne. |
| [#813][18] | Completa Open Graph de la app de codornices para huevos. |
| [#814][19] | Completa Open Graph de la página de datos del lote. |
| [#815][20] | Completa Open Graph de la zona académica avícola. |
| [#816][21] | Completa Open Graph de criaderos; el canonical correspondiente queda en el PR #810. |
| [#817][22] | Alinea títulos, descripciones sociales y `og:url` de comparativas con la página. |
| [#818][23] | Alinea metadatos sociales del test de razas con su contenido y canonical. |
| [#819][24] | Añade `og:url` a `videos.html`, coincidente con canonical y sitemap. |
| [#820][25] | Añade `og:url` a la página de descargas, coincidente con canonical y sitemap. |
| [#821][26] | Añade al sitemap una página de la sección TSR. Su fusión debe esperar la decisión editorial pendiente sobre las páginas TSR. |

### Fases del plan de competencia

| PR | Aporte declarado |
|---|---|
| [#822][27] | Documenta la línea base del proyecto y separa `main`, producción y cambios que solo están en PR. |
| [#823][28] | Mapea rutas de lectura por etapa y escala para ponedoras, engorde y codornices. |
| [#824][29] | Reúne 30 referencias oficiales y una matriz de cobertura para España, México, Perú, Estados Unidos, Argentina y Colombia. |
| [#827][30] | Refuerza el cluster de ponedoras con mapa editorial y enlaces contextuales a registros y guías. |
| [#829][31] | Refuerza el cluster de pollos de engorde con mapa y enlaces a alimentación, agua y seguimiento. |
| [#830][32] | Refuerza el cluster de codornices con rutas por etapa y enlaces a la guía de agua. |
| [#831][33] | Audita material de datos y añade un método para distinguir estudios, cálculos y simulaciones; no publica observaciones no verificadas. |
| [#832][34] | Añade un checklist editorial y una pauta interna de revisión periódica; deja pendientes identificados. |
| [#837][38] | Documenta un corte público de redes y propone un piloto educativo; no publica, no modifica perfiles y no atribuye preguntas de lectores sin evidencia. |
| [#838][39] | Documenta un rastreo público de 306 URLs del sitemap con CSV y script reproducible; compara producción con `origin/main` y lista hallazgos SEO. |
| [#840][41] | Documenta la búsqueda limitada de menciones externas y un método de registro; no afirma backlinks o avales no comprobados. |

### Marca, ayudas y enlaces internos puntuales

| PR | Aporte declarado |
|---|---|
| [#833][35] | Sustituye activos de marca antiguos y endurece controles de hash durante publicación. La verificación de los bytes servidos en producción queda expresamente para después de la fusión. |
| [#834][36] | Propone mapa de ayudas con 37 registros y 75 referencias oficiales, fecha y estado; declara cobertura parcial. También incorpora generación/verificación automática de sitemap en el flujo de publicación. |
| [#839][40] | Añade desde la hoja de puesta un enlace contextual a la categoría de alimentación. |
| [#841][42] | Añade desde bioseguridad un enlace contextual a la categoría de salud. |

**Otros PRs abiertos que no se cuentan como parte de este pipeline:** el #826 corresponde a otro encargo y modifica una ficha de raza relacionada con la tarea independiente de 52 fichas; queda fuera de este informe y no se tocó. El #835 corresponde a una revisión del curso y tampoco forma parte de este cierre.[49] [50]

## Qué queda pendiente de revisión y fusión

Los 42 PR de las tablas estaban abiertos. Su revisión y fusión corresponden a jefe maestro. Ninguno se fusionó desde este trabajo.

Antes de integrar, conviene revisar los cambios que comparten archivos o funciones. Los PR #794–#797 y #799–#801 editan distintas fichas del mismo índice de normativa.[1] [2] [3] [4] [5] [6] [7] Los PR #803 y #804 cubren equipamiento y saltos de escala.[9] [10] Los PR #810 y #816 afectan a `criaderos.html`.[15] [21] Los PR #821, #834 y #836 requieren coordinar cambios relacionados con sitemap.[26] [36] [37] La revisión puede decidir el orden de integración y resolver conflictos; no se presupone compatibilidad automática entre ramas creadas desde `main`.

El PR #821 incluye una URL TSR y no debe fusionarse hasta resolver la decisión editorial ya aparcada. El PR #833 requiere comprobar en vivo los activos tras publicar la corrección; no se comprobó el logo servido antes de la fusión.

## Qué falta después de revisar los PRs

1. **Integrar y validar una versión conjunta.** Tras las fusiones que apruebe jefe maestro, ejecutar el build real de Jekyll y las pruebas sobre la combinación final. En este entorno no están instalados Ruby ni Bundler, así que no se pudo ejecutar ese build. El registro previo de #834 también señaló una prueba fallida (`test_premium_real_conserva_whatsapp`) que debe repetirse y resolverse antes de considerar validado el flujo.[36] En la comprobación actual, GitHub no reportó checks para los PR #833, #834, #836 y #838.
2. **Comprobar lo que quedó publicado.** Repetir una auditoría de sitemap y enlaces tras el despliegue, verificar que las páginas nuevas entren automáticamente al sitemap y revisar canonicals, metadatos y estado HTTP. El rastreo documentado en #838 observó 306 URLs públicas frente a 302 en `origin/main`; la cifra debe actualizarse después de integrar y publicar.[39] Verificar los bytes de favicon e iconos del PR #833 solo después de su fusión.[35]
3. **Cerrar la limpieza comercial realmente publicada.** El PR #807 limpia navegación y pies comunes, pero su propio alcance deja las páginas de venta sin cambios.[13] La auditoría #838 también registró lenguaje de oferta en la portada y en `/ebooks/`.[39] Antes de describir el sitio como no comercial, revisar el conjunto publicado y retirar o resolver los restos que Juan decida eliminar mediante PRs propios. La fusión de #807, por sí sola, no demuestra que todo el sitio esté libre de esos elementos.
4. **Resolver las decisiones aparcadas.** La coherencia legal sigue pendiente de hechos y de la decisión final de Juan. Las páginas TSR siguen siendo una decisión editorial pendiente. Este informe no modifica ninguna de las dos áreas.
5. **Revisar privacidad y consentimiento en el contexto real de publicación de anuncios.** Google exige que la política de privacidad informe sobre cookies publicitarias de terceros y las opciones descritas por Google. Para anuncios personalizados dirigidos a usuarios del EEE, Reino Unido o Suiza, Google establece el uso de una CMP certificada integrada con TCF. El alcance concreto debe revisarse antes de servir anuncios y sin sustituir la decisión legal pendiente.[43] [46] [47]
6. **Dejar a Juan la decisión final tras la reindexación.** El encargo fijó esperar entre dos y cuatro semanas desde el 19 de diciembre de 2026 para la reindexación. Esa ventana no sustituye la comprobación de publicación ni garantiza aceptación. Las métricas de Search Console disponibles siguen siendo agregadas; no se inició sesión ni se atribuyeron impresiones a páginas concretas.
7. **Confirmar los requisitos de la cuenta cuando Juan decida.** Google indica que hace falta contenido propio que cumpla las políticas, tener 18 años o más y poder acceder al HTML del sitio para verificarlo y colocar el código. Este trabajo no comprobó la edad ni la titularidad de la futura cuenta. Google recomienda contenido original y relevante y navegación sencilla, y se reserva la revisión del sitio según sus políticas. Cumplir estos puntos no garantiza aprobación.[43] [44] [45] [48]

## Veredicto de este corte

**Hoy no recomendaría enviar la solicitud.** Primero deben terminar la revisión de PRs, comprobarse el build y la versión desplegada, verificarse que no quedan ofertas comerciales incompatibles con la decisión de Juan y cerrarse las decisiones de legal/TSR que correspondan. Después, Juan podrá reevaluar el sitio tras la reindexación. La decisión de solicitar pertenece a Juan; este informe no envía ni prepara una solicitud en su nombre.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/pull/794 "PR #794: México trámites avícolas"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/795 "PR #795: Perú trámites y registros"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/796 "PR #796: Estados Unidos trámites por escala"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/797 "PR #797: Argentina trámites avícolas"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/799 "PR #799: Colombia trámites y bioseguridad"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/800 "PR #800: Chile trámites y bioseguridad"
[7]: https://github.com/darmo1986/escuela-granja-rentable/pull/801 "PR #801: Bolivia trámites avícolas"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/802 "PR #802: enfermedad aviar y notificación"
[9]: https://github.com/darmo1986/escuela-granja-rentable/pull/803 "PR #803: equipamiento avícola"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/804 "PR #804: saltos de escala"
[11]: https://github.com/darmo1986/escuela-granja-rentable/pull/805 "PR #805: enlazado interno y metadatos"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/806 "PR #806: autoría y procedencia de datos"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/807 "PR #807: navegación y pie comunes"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pull/809 "PR #809: anclas de la guía de nidales"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/810 "PR #810: canonical de criaderos"
[16]: https://github.com/darmo1986/escuela-granja-rentable/pull/811 "PR #811: metadatos sociales de app gallinas"
[17]: https://github.com/darmo1986/escuela-granja-rentable/pull/812 "PR #812: metadatos sociales de codornices carne"
[18]: https://github.com/darmo1986/escuela-granja-rentable/pull/813 "PR #813: metadatos sociales de codornices huevos"
[19]: https://github.com/darmo1986/escuela-granja-rentable/pull/814 "PR #814: metadatos sociales datos del lote"
[20]: https://github.com/darmo1986/escuela-granja-rentable/pull/815 "PR #815: metadatos sociales zona académica"
[21]: https://github.com/darmo1986/escuela-granja-rentable/pull/816 "PR #816: metadatos sociales criaderos"
[22]: https://github.com/darmo1986/escuela-granja-rentable/pull/817 "PR #817: metadatos sociales comparativas"
[23]: https://github.com/darmo1986/escuela-granja-rentable/pull/818 "PR #818: metadatos sociales test de razas"
[24]: https://github.com/darmo1986/escuela-granja-rentable/pull/819 "PR #819: og:url de videos"
[25]: https://github.com/darmo1986/escuela-granja-rentable/pull/820 "PR #820: og:url de descargas"
[26]: https://github.com/darmo1986/escuela-granja-rentable/pull/821 "PR #821: URL TSR en sitemap"
[27]: https://github.com/darmo1986/escuela-granja-rentable/pull/822 "PR #822: línea base del plan"
[28]: https://github.com/darmo1986/escuela-granja-rentable/pull/823 "PR #823: rutas por especie y escala"
[29]: https://github.com/darmo1986/escuela-granja-rentable/pull/824 "PR #824: fuentes oficiales por país"
[30]: https://github.com/darmo1986/escuela-granja-rentable/pull/827 "PR #827: cluster de ponedoras"
[31]: https://github.com/darmo1986/escuela-granja-rentable/pull/829 "PR #829: cluster de engorde"
[32]: https://github.com/darmo1986/escuela-granja-rentable/pull/830 "PR #830: cluster de codornices"
[33]: https://github.com/darmo1986/escuela-granja-rentable/pull/831 "PR #831: auditoría de datos citables"
[34]: https://github.com/darmo1986/escuela-granja-rentable/pull/832 "PR #832: estándar editorial"
[35]: https://github.com/darmo1986/escuela-granja-rentable/pull/833 "PR #833: activos de marca"
[36]: https://github.com/darmo1986/escuela-granja-rentable/pull/834 "PR #834: mapa de ayudas"
[37]: https://github.com/darmo1986/escuela-granja-rentable/pull/836 "PR #836: guía de bebederos"
[38]: https://github.com/darmo1986/escuela-granja-rentable/pull/837 "PR #837: comunidad y redes"
[39]: https://github.com/darmo1986/escuela-granja-rentable/pull/838 "PR #838: auditoría SEO técnica"
[40]: https://github.com/darmo1986/escuela-granja-rentable/pull/839 "PR #839: enlace a alimentación"
[41]: https://github.com/darmo1986/escuela-granja-rentable/pull/840 "PR #840: menciones externas"
[42]: https://github.com/darmo1986/escuela-granja-rentable/pull/841 "PR #841: enlace a salud"
[43]: https://support.google.com/adsense/answer/9724?hl=es "Google AdSense: requisitos para participar"
[44]: https://support.google.com/adsense/answer/7299563?hl=es "Google AdSense: comprobar si las páginas están preparadas"
[45]: https://support.google.com/adsense/answer/48182?hl=es "Google AdSense: políticas del programa"
[46]: https://support.google.com/adsense/answer/1348695?hl=es "Google AdSense: contenido requerido de privacidad"
[47]: https://support.google.com/adsense/answer/13554116?hl=es "Google AdSense: requisitos de consentimiento del EEE, Reino Unido y Suiza"
[48]: https://support.google.com/adsense/answer/91205?hl=es "Google AdSense: propiedad y acceso al sitio"
[49]: https://github.com/darmo1986/escuela-granja-rentable/pull/826 "PR #826: encargo independiente de fichas y enlaces"
[50]: https://github.com/darmo1986/escuela-granja-rentable/pull/835 "PR #835: revisión independiente del curso"
