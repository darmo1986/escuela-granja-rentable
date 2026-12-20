# Ficha 8: resolución de denominación — Gallina Pedresa

**Fecha de comprobación:** 20 de diciembre de 2026
**Estado:** resuelta con evidencia suficiente para publicar la ficha bajo el nombre oficial **Gallina Pedresa**. No se crea una ficha separada llamada «Gallina Cántabra».

## Dictamen

Las fuentes oficiales consultadas identifican la raza como **Gallina Pedresa** y sitúan su origen en Cantabria. El catálogo del MAPA recoge además «Cuca» como otro nombre. La Orden MED/49/2017 de Cantabria crea el Libro Genealógico de la raza Pedresa y aprueba un patrón para su registro; ni esa norma ni las entradas estatales revisadas presentan «Gallina Cántabra» como una segunda raza oficial. El catálogo estatal de 2022 y la convocatoria cántabra de razas autóctonas de 2025 también enumeran la Pedresa.

«Pedresa Cántabra» aparece en la guía técnica del ICIA como descriptor geográfico, mientras el mismo documento trata la Pedresa en una sección propia y menciona el nombre histórico «Pedresa de Santander». La evidencia, por tanto, permite tratar «Cántabra» como una forma geográfica documentada, no como una raza oficial separada.

La variación interna sí debe explicarse. El estudio de la UCM realizado con participación del Gobierno de Cantabria describe dos poblaciones de Pedresa —ligera y semipesada—, dos patrones defendidos por asociaciones y diferencias genéticas entre las muestras estudiadas. Sus conclusiones se refieren a las poblaciones y situación documentadas en el estudio (información hasta 2011); no se extrapolan a todos los ejemplares actuales ni se asigna «Cántabra» a uno de esos tipos. La Orden MED/49/2017 es la referencia normativa posterior para el libro genealógico y el patrón oficial en Cantabria; los patrones de asociaciones se presentan como referencias asociativas, no como categorías oficiales distintas.

**Conclusión editorial:** publicar como **Gallina Pedresa**; explicar «Pedresa Cántabra» como descriptor geográfico recogido por una fuente técnica; describir la diversidad ligera/semipesada con atribución y límite temporal; no afirmar que exista una raza oficial independiente «Cántabra» ni asignar ese nombre a una población concreta.

## Fuentes consultadas

1. **MAPA/ARCA**, [Catálogo oficial de la raza aviar Gallina Pedresa](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/gallina-pedresa). Nombre catalogal, clasificación, «Cuca» como otro nombre y origen/distribución.
2. **Gobierno de Cantabria**, [Orden MED/49/2017, de 11 de diciembre (CVE-2017-11277)](https://boc.cantabria.es/boces/verAnuncioAction.do?idAnuBlob=320596). Libro genealógico de la raza Pedresa y patrón aprobado para Cantabria.
3. **MAPA**, [Catálogo Oficial de Razas de Ganado de España, edición 2022 (PDF)](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/libro_razas_09052022_es.pdf). Incluye Gallina Pedresa en el catálogo estatal revisado.
4. **Gobierno de Cantabria**, [Convocatoria 2025 de ayudas a asociaciones de razas autóctonas (PDF)](https://sede.cantabria.es/sede/catalogo-de-tramites/convocatoria/convocatoria-2025-real-decreto-1625-2011/2231/6165/855483c8f436f6df4021091f4ddd4baaab98780f4d9673d8bdc530ca59b4725f/CONVC%202025%20REAL%20DECRETO%201625-2011.pdf). Enumera Gallina Pedresa entre las razas reconocidas en Cantabria.
5. **Instituto Canario de Investigaciones Agrarias**, [*La Gallina Campera* (PDF)](https://www.icia.es/icia/download/publicaciones/Gallina_Campera.pdf). Usa «Pedresa Cántabra» en un contexto geográfico y trata la Pedresa bajo su propio nombre.
6. **Universidad Complutense de Madrid y Gobierno de Cantabria**, [*Historia, caracterización y situación actual de la gallina Pedresa* (PDF)](https://www.ucm.es/data/cont/docs/345-2016-12-07-Gallina_Pedresa.pdf). Estudio de poblaciones, diferencias morfológicas/genéticas y patrones defendidos por asociaciones; los resultados se limitan a las muestras y periodo estudiados.
7. **Asociación Cántabra para la Conservación y Fomento de la Gallina Pedresa**, [patrón de la gallina de raza Pedresa (PDF)](http://www.pedresa.es/Patron_raza_Pedresa.pdf). La asociación denomina Pedresa a la raza de su patrón ligero mediterráneo.
8. **Asociación de Criadores de la Gallina Pedresa**, [historia y material de la asociación](https://asociaciondelagallinapedresa.blogspot.com/). Fuente primaria asociativa para su uso del nombre Pedresa.
9. **Wikimedia Commons**, [*Pedresa clara.jpg*](https://commons.wikimedia.org/wiki/File:Pedresa_clara.jpg), autor Rramas, licencia [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Se conserva la imagen ya existente; la ficha no le atribuye ninguna de las poblaciones o estándares descritos.

## Decisión de implementación y URL

La matriz del PR #843 proponía `/razas/gallina-pedresa.html`. Sin embargo, la rama base `main` ya contiene `/razas/pedresa.html`, el directorio `razas.html` ya enlaza a esa ruta y el sitemap ya la enumera. Se actualiza la página existente y se conserva su canonical `https://granjarentable.com/razas/pedresa.html` para no crear dos URL con el mismo tema ni duplicar el enlace del directorio. El `lastmod` de esa URL se actualiza a `2026-12-20`.

La imagen existente es el derivado `img/razas/pedresa.webp` (1200 × 1600). La página muestra crédito a Rramas, enlaza la licencia CC BY-SA 4.0 y señala que el archivo del sitio fue redimensionado y convertido a WebP. La leyenda y el texto alternativo no afirman que represente a la población ligera o semipesada.

## Comprobaciones aplicadas

- Canonical único y conservado en la URL ya enlazada desde `razas.html`.
- Entrada única en `sitemap.xml`, con `lastmod` actualizado.
- Título/metadescripción ajustados a la matriz de planificación; título único entre las páginas HTML comprobadas.
- Bloques JSON-LD válidos; fuentes oficiales, técnicas, académicas y asociativas enlazadas visiblemente.
- Atribución y licencia de la imagen visibles.
- `git diff --check` sin errores; el cuerpo editorial reemplazado no contiene CTAs comerciales.
- No se modificaron `razas.html` ni componentes globales: el directorio ya enlazaba a la página y la navegación/pie comunes no son parte de esta resolución de ficha.

Esta nota documenta la decisión y sus límites; no sustituye la revisión editorial del jefe maestro ni implica fusión o envío de solicitud de AdSense.
