# Re-auditoría pre-AdSense · Bloque 3: enlaces internos y fuentes

**Corte:** 27 de diciembre de 2026, 01:42 UTC

**Base revisada:** `origin/main` en `ee627ce8ec003963bdfaeb16fffbfaf6019edc0c` [1] [2]
**Autor:** Manus AI

El Bloque 3 queda **suspenso en enlaces internos** y **bloqueado para dictamen final**. En `main` hay rutas de navegación y tienda/afiliados que hoy responden 404. También hay páginas publicadas que no están en el árbol del repositorio. Las seis páginas prioritarias de ponedoras, engorde y codornices cargan, pero sus enlaces no se pueden aprobar como conjunto hasta decidir las PR abiertas y fijar la fuente de verdad.

## Checklist del Bloque 3

| Verificación | Dictamen | Evidencia y criterio |
|---|---|---|
| Cobertura del sitemap en el árbol de `main` | **APROBADO parcial** | Las 303 URLs del `sitemap.xml` del corte se mapearon a 303 archivos rastreados. Esto prueba la correspondencia de esas rutas con archivos del árbol; no demuestra que el sitemap incluya todas las páginas indexables ni valida respuesta HTTP, canonicals o robots, que corresponden al Bloque 4.[2] [3] |
| Enlaces internos importantes | **SUSPENSO** | El recorrido estático de las 303 páginas encontró 10 referencias locales que no se resuelven a un archivo del árbol. Entre ellas, el enlace de navegación `/zona-academica/`, presente en `index.html`, `razas/leghorn.html`, `pollos/sasso.html` y `lecciones/l01.html`, devuelve HTTP 404.[4] [29] [44]–[46] Varias otras rutas sin archivo local sí devolvieron 200 al probarlas en el sitio público, así que no se clasifican como enlaces rotos del visitante; su procedencia queda pendiente. |
| Rutas comerciales heredadas | **SUSPENSO** | Los seis HTML prioritarios inspeccionados contienen enlaces a rutas de afiliados o tienda. En dos artículos se encontraron además tres enlaces de Amazon con el parámetro de afiliación `tag=granjarentabl-20`. Las rutas públicas `/afiliados.html`, `/afiliados-condiciones.html`, `/tienda/` y `/tienda/merchandising/` devolvieron 404; también dio 404 una ficha de producto usada como ejemplo. Esto es a la vez una ruptura de navegación y un incumplimiento de la instrucción vigente de no incluir afiliados ni tienda.[5] [6] [7] [8] [9] [10] [11] [12] [13] [41] [42] |
| Acceso a las páginas prioritarias | **APROBADO parcial** | Respondieron HTTP 200 las páginas públicas de [guía de ponedoras](https://granjarentable.com/blog/gallinas-ponedoras.html), [alimentación de ponedoras](https://granjarentable.com/blog/alimentacion-gallinas-ponedoras.html), [hub de engorde](https://granjarentable.com/pollos-engorde.html), [alimentación de pollos de engorde](https://granjarentable.com/blog/alimentacion-pollos-engorde-fases.html), [cuidados de codornices](https://granjarentable.com/blog/codornices-ponedoras-cuidados.html) y [recogida y conservación de huevos de codorniz](https://granjarentable.com/blog/huevos-codorniz-recoger-limpiar-conservar.html). El estado HTTP no demuestra que cada enlace contextual lleve al destino previsto ni que la navegación móvil sea clara.[30]–[35] |
| Accesibilidad de fuentes técnicas en la muestra | **APROBADO parcial** | Los enlaces citados a EFSA sobre bienestar de codornices, Mississippi State University sobre alimentación de codornices y Colorado State University sobre alimentación avícola respondieron HTTP 200. Solo se verificó acceso a las URLs; no se cotejó cada afirmación del texto con el contenido de la fuente.[26]–[28] |
| Anclas internas de la muestra | **BLOQUEADO por diferencia entre repositorio y publicación** | Tres enlaces de dos artículos apuntan a anclas de la página de ebooks que no aparecen en el HTML `ebooks.html` de `main`. Las mismas anclas sí aparecen en el HTML servido en `/ebooks/`. La discrepancia impide dar por reproducible esa navegación desde el árbol actual. No se propone conservar esos enlaces: su alcance también debe ajustarse a la regla de Juan contra contenido comercial.[6] [7] [15] [40] |
| Enlaces entre países prioritarios | **BLOQUEADO para clasificación por país** | El rastreo prueba destinos y fuentes, pero no etiqueta cada página por país. No se declara aprobado el enlazado específico de España, México, Perú, EE. UU., Argentina o Colombia. Esa matriz queda para el corte congelado, después de clasificar las URLs por tema y jurisdicción.[1] |
| Dictamen final del bloque | **BLOQUEADO por dependencias** | Las PR que cambian generadores, navegación, fichas y sitemap siguen abiertas. El dictamen final debe repetirse sobre un único `main` después de que jefe maestro resuelva las PR relevantes; no se auditó ninguna rama como si ya estuviera integrada.[16]–[24] |

### Qué se verificó en los enlaces que no están en el árbol

En las 303 páginas del sitemap aparecieron diez referencias a destinos que el analizador no pudo asociar con un archivo rastreado. Cuatro destinos probados en el sitio público —la guía de gallina clueca, ventilación y amoníaco, una noticia de ayudas y un artículo de costes de engorde de patos— respondieron 200. No son 404 para el visitante en este corte, pero tampoco tienen una salida reproducible demostrada desde el `main` auditado. El Bloque 1 ya registró la diferencia entre contenido público y árbol local; sigue pendiente acordar la fuente de verdad antes de aprobar la compilación final.[25] [36]–[39]

## Dependencias que afectan la repetición final

| PR observada | Estado al corte | Relación con este bloque |
|---|---|---|
| [#1025](https://github.com/darmo1986/escuela-granja-rentable/pull/1025) | Abierta, mergeable | Cambia `blog/generar.py` y fuentes de artículos. Revisar los enlaces de las páginas generadas después de que jefe maestro decida su integración. |
| [#1027](https://github.com/darmo1986/escuela-granja-rentable/pull/1027) | Abierta, conflictiva | Cambia el generador, navegación y páginas. Los resultados del menú y de contenido generado no son finales. |
| [#1026](https://github.com/darmo1986/escuela-granja-rentable/pull/1026) | Abierta, conflictiva | Toca ocho fichas de pollos, comparativas y enfermedades. Cualquier evaluación de esas rutas de engorde debe repetirse tras la decisión. |
| [#927](https://github.com/darmo1986/escuela-granja-rentable/pull/927) | Abierta, conflictiva | Cambia `index.html`, el generador y páginas de confianza; debe resolverse antes de cerrar enlaces de navegación y generación. |
| [#1020](https://github.com/darmo1986/escuela-granja-rentable/pull/1020) | Abierta, mergeable | Cambia sitemap y generación; se debe congelar su resultado antes de cerrar el conjunto de URLs a recorrer. |
| [#1024](https://github.com/darmo1986/escuela-granja-rentable/pull/1024) | Abierta, mergeable | Cambia el generador y enlaces a ebooks. Su alcance debe cotejarse con la instrucción vigente de no añadir tienda, afiliación ni módulos comerciales. |
| [#1014](https://github.com/darmo1986/escuela-granja-rentable/pull/1014) | Abierta, conflictiva | Cambia cinco fichas de pollos de engorde; sus páginas no se aprueban sobre el corte actual. |
| [#918](https://github.com/darmo1986/escuela-granja-rentable/pull/918) y [#988](https://github.com/darmo1986/escuela-granja-rentable/pull/988) | Abiertas; #918 conflictiva y #988 mergeable | Afectan sitemap/legal y el índice/constructor de razas, respectivamente. La comprobación final debe incluir sus cambios si jefe maestro decide integrarlas. |
| [#1109](https://github.com/darmo1986/escuela-granja-rentable/pull/1109), [#1110](https://github.com/darmo1986/escuela-granja-rentable/pull/1110) y [#1117](https://github.com/darmo1986/escuela-granja-rentable/pull/1117) | Abiertas, mergeable | Son documentales y no cambian los destinos del sitio. El archivo de este tramo tiene ruta nueva y no coincide con los archivos de esas PR.[1] [25] [43] |

Los estados anteriores se consultaron de nuevo en GitHub el 27 de diciembre. **Mergeable** describe la posibilidad técnica de integrar una PR; no constituye decisión de fusión. Esa decisión permanece en jefe maestro.[16]–[24] [43]

## Pendientes para el corte congelado

1. Resolver o retirar los enlaces a `/zona-academica/` que hoy conducen a 404. Revisar las demás rutas de navegación que no existen en el repositorio y conservar solo las que tengan una fuente de publicación reproducible.
2. Retirar o corregir los enlaces de afiliación y tienda presentes en las seis páginas muestreadas, según la instrucción de Juan. No basta con que los destinos estén inactivos: los vínculos siguen en el HTML de `main`.
3. Acordar la fuente que genera las páginas públicas ausentes del árbol. Repetir el recorrido después de esa decisión para distinguir 404, redirecciones intencionales y rutas generadas.
4. Resolver las PR abiertas que cambian generadores, navegación, fichas o sitemap; congelar el commit de `main`; volver a ejecutar la comprobación de URLs y anclas en todas las páginas indexables, incluyendo las que no estén en sitemap si se identifican como indexables.
5. Comprobar que las fuentes accesibles respaldan las afirmaciones a las que están enlazadas. Esta entrega solo probó el acceso HTTP.
6. Clasificar las páginas de interés por país para revisar los enlaces pertinentes a España, México, Perú, EE. UU., Argentina y Colombia. El análisis de esta entrega no supone ninguna conclusión sobre requisitos legales por país.

No se modificó ninguna página del sitio, `razas.html` ni `sitemap.xml`. No se usó Search Console ni se envió la solicitud de AdSense.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/pull/1109 "Plan de re-auditoría pre-AdSense"
[2]: https://github.com/darmo1986/escuela-granja-rentable/commit/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c "Snapshot de origin main"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/sitemap.xml "Sitemap del snapshot auditado"
[4]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/index.html "Navegación principal del snapshot"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/gallinas-ponedoras.html "Guía de gallinas ponedoras en main"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/alimentacion-gallinas-ponedoras.html "Alimentación de ponedoras en main"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/alimentacion-pollos-engorde-fases.html "Alimentación de pollos de engorde en main"
[8]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/codornices-ponedoras-cuidados.html "Cuidados de codornices en main"
[9]: https://granjarentable.com/afiliados.html "Ruta pública de afiliados, HTTP 404 al corte"
[10]: https://granjarentable.com/afiliados-condiciones.html "Ruta pública de condiciones de afiliados, HTTP 404 al corte"
[11]: https://granjarentable.com/tienda/ "Ruta pública de tienda, HTTP 404 al corte"
[12]: https://granjarentable.com/tienda/merchandising/ "Ruta pública de merchandising, HTTP 404 al corte"
[13]: https://granjarentable.com/tienda/p/comedero-de-pedal-grandpa-s-feeders-20-lb-antirratas/ "Ruta pública de producto enlazada, HTTP 404 al corte"
[14]: https://granjarentable.com/blog/codornices-ponedoras-cuidados.html "Página pública de cuidados de codornices, HTTP 200 al corte"
[15]: https://granjarentable.com/ebooks/ "Página pública de ebooks; las anclas revisadas existen en el HTML servido"
[16]: https://github.com/darmo1986/escuela-granja-rentable/pull/1025 "PR abierta de generación y artículos"
[17]: https://github.com/darmo1986/escuela-granja-rentable/pull/1027 "PR abierta de navegación y migas"
[18]: https://github.com/darmo1986/escuela-granja-rentable/pull/1026 "PR abierta de fichas de engorde y hubs"
[19]: https://github.com/darmo1986/escuela-granja-rentable/pull/927 "PR abierta de canonical y datos estructurados"
[20]: https://github.com/darmo1986/escuela-granja-rentable/pull/1020 "PR abierta de sitemap y generación"
[21]: https://github.com/darmo1986/escuela-granja-rentable/pull/1024 "PR abierta de enlaces a ebooks"
[22]: https://github.com/darmo1986/escuela-granja-rentable/pull/1014 "PR abierta de imágenes de líneas broiler"
[23]: https://github.com/darmo1986/escuela-granja-rentable/pull/918 "PR abierta de páginas legales y sitemap"
[24]: https://github.com/darmo1986/escuela-granja-rentable/pull/988 "PR abierta de índice y constructor de razas"
[25]: https://github.com/darmo1986/escuela-granja-rentable/pull/1110 "Inventario del Bloque 1: discrepancia entre sitio público y árbol local"
[26]: https://www.efsa.europa.eu/en/plain-language-summary/welfare-quail-farm "EFSA: bienestar de codornices"
[27]: https://extension.msstate.edu/agriculture/livestock/poultry/quail-feeding-programs "Mississippi State University: programa de alimentación de codornices"
[28]: https://extension.colostate.edu/resource/practical-feeding-methods-for-small-poultry-flocks/ "Colorado State University: métodos de alimentación de pequeñas bandadas"
[29]: https://granjarentable.com/zona-academica/ "Ruta pública de zona académica, HTTP 404 al corte"
[30]: https://granjarentable.com/blog/gallinas-ponedoras.html "Guía pública de gallinas ponedoras, HTTP 200 al corte"
[31]: https://granjarentable.com/blog/alimentacion-gallinas-ponedoras.html "Guía pública de alimentación de ponedoras, HTTP 200 al corte"
[32]: https://granjarentable.com/pollos-engorde.html "Hub público de pollos de engorde, HTTP 200 al corte"
[33]: https://granjarentable.com/blog/alimentacion-pollos-engorde-fases.html "Guía pública de alimentación de pollos de engorde, HTTP 200 al corte"
[34]: https://granjarentable.com/blog/codornices-ponedoras-cuidados.html "Guía pública de cuidados de codornices, HTTP 200 al corte"
[35]: https://granjarentable.com/blog/huevos-codorniz-recoger-limpiar-conservar.html "Guía pública sobre huevos de codorniz, HTTP 200 al corte"
[36]: https://granjarentable.com/blog/gallina-clueca-quitar-cluequez.html "Guía pública de gallina clueca, HTTP 200 al corte"
[37]: https://granjarentable.com/blog/ventilacion-amoniaco-gallinero.html "Guía pública sobre ventilación y amoníaco, HTTP 200 al corte"
[38]: https://granjarentable.com/noticias/ayudas-salmonela-andalucia.html "Noticia pública sobre ayudas, HTTP 200 al corte"
[39]: https://granjarentable.com/blog/patos-costes-margen-engorde-carne-desplumado.html "Artículo público de costes de engorde de patos, HTTP 200 al corte"
[40]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/ebooks.html "HTML de ebooks en el árbol de main"
[41]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/pollos-engorde.html "Hub de engorde en main"
[42]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/huevos-codorniz-recoger-limpiar-conservar.html "Guía de recogida de huevos de codorniz en main"
[43]: https://github.com/darmo1986/escuela-granja-rentable/pull/1117 "PR documental del Bloque 2"
[44]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/razas/leghorn.html "Ficha Leghorn en main"
[45]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/pollos/sasso.html "Ficha Sasso en main"
[46]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/lecciones/l01.html "Lección 1 en main"
