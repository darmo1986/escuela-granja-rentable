# Auditoría SEO y de enlazado de las fichas de razas en los PR #844, #846, #847, #848 y #851

La revisión cubre las 47 páginas entregadas en esos PR: 14 del #844 [1], 15 del #846 [2], 15 del #847 [3], dos del #848 [4] y Pedresa en el #851 [5]. Los 46 HTML de los cuatro lotes siguen en PR, no en `main`; el #851 actualiza la ficha Pedresa. Esta auditoría es documental y no modifica las páginas, `razas.html`, `sitemap.xml` ni las ramas auditadas.

## Resultado comprobado

Los 47 títulos, las 47 metadescripciones y los 47 canonical son distintos entre sí. La lectura local de los HTML confirma un título, una descripción y un canonical por página, con valores coincidentes con la auditoría ficha a ficha. Cada ficha tiene un H1. Los 48 bloques JSON-LD de las 47 páginas se parsearon correctamente como JSON; Pedresa contiene dos bloques y las demás fichas, uno cada una. `Article` aparece en las 47; `Organization`, en 24; y `BreadcrumbList`, en una. La validación se limita a sintaxis JSON.

Se documentan 35 fichas con imagen y atribución/licencia registradas, y 12 sin imagen por falta de licencia reutilizable verificable. En 14 fichas el checklist deja pendiente la comprobación HTTP/MIME por respuestas 429 y, en algunos reintentos, 400. Ese problema de disponibilidad no equivale a ausencia de licencia.

El grafo revisado incluye enlaces internos de las 774 páginas HTML de la instantánea de `main`, las 47 fichas y los enlaces añadidos en los directorios de los PR. La extracción inicial partió del commit [8]. `origin/main` avanzó a [7] durante esta tarea; las 24 páginas candidatas citadas en el mapa no cambiaron entre ambos commits. Los PR #844–#848, #851 y el checklist #852 [6] estaban abiertos al comprobarlos.

## Auditoría individual de las 47 páginas

En «entrantes» se muestran los enlaces detectados hacia la ficha dentro del conjunto escaneado. En «salientes» se muestran los enlaces internos editoriales de la ficha; se excluye la navegación común cuando el contexto la identifica como chrome del sitio. Las rutas se expresan desde la raíz del dominio.

### PR #844: lote 1 parcial (fichas 6–7 y 9–20) ([1])

#### `/razas/alicantina.html` — Gallina Alicantina: nombres y rasgos documentados

- **Título:** Gallina Alicantina: nombres y rasgos documentados — único dentro de las 47 fichas.
- **Metadescripción:** Conoce la gallina Alicantina y las referencias usadas, con atención a sus denominaciones y a los límites de los datos. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/alicantina.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Gallina Alicantina: nombres y rasgos documentados
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra la imagen remota [https://upload.wikimedia.org/wikipedia/commons/b/bc/Gallinas_pintadas.jpg](https://upload.wikimedia.org/wikipedia/commons/b/bc/Gallinas_pintadas.jpg) y un pie que identifica a Manel pv, enlaza la página original de Commons y declara la dedicación mundial al dominio público por el titular; indica que se conserva el crédito, que la imagen no fue modificada y que se verificó el 2026-12-20. El checklist del PR confirma la imagen usada, autor, dedicación al dominio público y URL del archivo original.
- **Fuentes visibles:**
  - [FESACOCUR](https://fesacocur.es/wp-content/uploads/2025/09/Estandar-Alacantina2025.pdf) — estándar; origen, rasgos, pesos y características del huevo.
  - [MAPA](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas) — catálogo oficial; presencia o ausencia de la raza en el listado aviar consultado.
  - [El Sitio Avícola](https://www.elsitioavicola.com/poultrynews/22446/salvar-especie-de-gallina-en-extincion) — reportaje de 2011 sobre un proyecto de recuperación de la gallina alicantina perdiz joya de Tibi.
  - [Club Gallina Alacantina](https://www.clubalacantina.com/historia) — historia del club; sección indicada como todavía en desarrollo.
  - [Club Gallina Alacantina](https://www.clubalacantina.com/estandar-1) — estándar; fuente citada sobre la capacidad de vuelo.
  - [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Gallinas_pintadas.jpg) — archivo de la imagen; autoría y dedicación al dominio público declaradas.
- **Enlaces entrantes detectados:**
  - /razas.html | Alicantina / Alacantina | PR #844
- **Enlaces salientes editoriales:**
  - /razas/alicantina.html → /index.html | Inicio | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/alicantina.html → /razas.html | Directorio de razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/alicantina.html → /razas.html | Razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/alicantina.html → /razas.html | Volver al directorio de razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844

#### `/razas/appenzeller-spitzhauben.html` — Appenzeller Spitzhauben: ficha de la raza

- **Título:** Appenzeller Spitzhauben: ficha de la raza — único dentro de las 47 fichas.
- **Metadescripción:** Historia, rasgos y fuentes de la Appenzeller Spitzhauben; consulta las referencias antes de comparar ejemplares. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/appenzeller-spitzhauben.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Appenzeller Spitzhauben: ficha de la raza
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen remota [https://upload.wikimedia.org/wikipedia/commons/0/0a/Appenzeller_Spitzhauben_trio.jpg](https://upload.wikimedia.org/wikipedia/commons/0/0a/Appenzeller_Spitzhauben_trio.jpg); pie atribuye a Alice Wilkman, enlaza el archivo original de Commons y declara CC BY-SA 2.0, imagen sin modificaciones y verificación 2026-12-20. El checklist individual de la ficha 13 confirma foto usada, autora, licencia, archivo original y crédito/licencia visibles. No es un caso de licencia no verificable ni de imagen sin declaración.
- **Fuentes visibles:**
  - [ProSpecieRara — Appenzeller Spitzhaubenhuhn](https://www.prospecierara.ch/tiere/rassenportraets/gefluegelportraets/appenzeller-spitzhaubenhuhn.html) — Conservación: origen, variedades, pesos, puesta y manejo.
  - [Zootier-Lexikon — Grosshuhnrassen](https://www.zootier-lexikon.org/voegel-aves/huehnervoegel-und-hoatzins/fasanenartige/haushuhn-grosse-rassen) — Referencia comparativa; distingue Spitzhauben de Barthuhn y describe rasgos y puesta.
  - [The Livestock Conservancy — Spitzhauben Chicken](https://livestockconservancy.org/spitzhauben-chicken/) — Conservación estadounidense: temperamento, tolerancia climática, puesta y pesos de su población.
  - [Wikimedia Commons — File: Appenzeller Spitzhauben trio.jpg](https://commons.wikimedia.org/wiki/File:Appenzeller_Spitzhauben_trio.jpg) — Archivo de imagen, identificación de los animales, licencia CC BY-SA 2.0 y condiciones de atribución/compartir igual.
- **Enlaces entrantes detectados:**
  - razas.html | Appenzeller Spitzhauben | PR #844
- **Enlaces salientes editoriales:**
  - /razas/appenzeller-spitzhauben.html → /blog/mejores-razas-gallinas-ponedoras.html | “Guía de razas de gallinas ponedoras (contexto de puesta)” | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844. Enlace editorial del bloque Lecturas relacionadas.

#### `/razas/chabo.html` — Chabo: ficha de la bantam japonesa

- **Título:** Chabo: ficha de la bantam japonesa — único dentro de las 47 fichas.
- **Metadescripción:** Revisa el estándar y las referencias de la Chabo, con contexto para distinguir rasgos de raza de resultados individuales. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/chabo.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Chabo: ficha de la bantam japonesa
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. Imagen presente: [https://upload.wikimedia.org/wikipedia/commons/3/38/Chabo_Haantje.jpg](https://upload.wikimedia.org/wikipedia/commons/3/38/Chabo_Haantje.jpg); alt «Gallo Chabo de variedad plateada.» El pie atribuye a Carolus at Dutch Wikipedia, identifica Chabo Haantje.jpg, enlaza la página original de Wikimedia Commons y declara CC BY 2.0 Bélgica; dice «Imagen original, sin modificaciones» y «Verificado el 2026-12-20». El checklist del PR confirma uso, autor Carolus, licencia CC BY 2.0 Bélgica y atribución/licencia exactas visibles.
- **Fuentes visibles:**
  - [Poultry Club of Great Britain, Japanese](https://www.poultryclub.org/breeds/chickens/true-bantam/japanese/) — fuente citada para historia, estándar y aptitud ornamental.
  - [Japanese Bantam breed standard, Japanesebantams.com](https://japanesebantams.com/japanese-bantam-breed-standard.html) — fuente citada para rasgos, plumajes y pesos de referencia del estándar.
  - [Japanese Bantam eggs, a complete guide, Japanesebantams.com](https://japanesebantams.com/japanese-bantam-eggs.html) — fuente citada para estimaciones de puesta, estacionalidad, tamaño y manejo de huevos.
  - [Chabo Haantje.jpg, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Chabo_Haantje.jpg) — página original de la imagen y evidencia de autoría/licencia.
- **Enlaces entrantes detectados:**
  - razas.html | Chabo | PR #844
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.

#### `/razas/easter-egger.html` — Easter Egger: tipo de gallina y variación

- **Título:** Easter Egger: tipo de gallina y variación — único dentro de las 47 fichas.
- **Metadescripción:** Qué significa Easter Egger en las fuentes consultadas y por qué sus rasgos pueden variar entre aves y líneas. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/easter-egger.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Easter Egger: tipo de gallina y variación
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen remota [https://upload.wikimedia.org/wikipedia/commons/7/71/Easter_Egger_Chickens_in_Canada.jpg](https://upload.wikimedia.org/wikipedia/commons/7/71/Easter_Egger_Chickens_in_Canada.jpg); pie identifica a Amanda DeVries y Easter Egger Chickens in Canada.jpg, enlaza la página original de Wikimedia Commons y declara CC BY 2.0, imagen original sin modificaciones y verificación 2026-12-20. El checklist del PR confirma usada, autoría/licencia CC BY 2.0 y enlace al archivo original.
- **Fuentes visibles:**
  - [Ameraucana Breeders Club: Frequently Asked Questions](https://ameraucanabreedersclub.org/faq.html) — categoría Easter Egger y distinción respecto a Ameraucana/Araucana (fuente 1)
  - [University of Kentucky Cooperative Extension: Selecting the Right Chicken Breed](https://publications.mgcafe.uky.edu/files/ASC190.pdf) — selección y variabilidad de razas/líneas (fuente 2)
  - [Utah State University Extension: Managing Chickens From Chicks to Peak Egg Production](https://extension.usu.edu/small-acreage-livestock/research/managing-chickens-from-chicks-to-peak-egg-production) — manejo de pollitas y ponedoras (fuente 3)
  - [Texas A&M AgriLife: Cracking the Mystery on Chicken Eggs](https://agrilifetoday.tamu.edu/2024/06/03/cracking-the-mystery-on-chicken-eggs/) — pigmentación y colores de cáscara; Olive Egger (fuente 4)
  - [Wikimedia Commons: Easter Egger Chickens in Canada, Amanda DeVries, CC BY 2.0](https://commons.wikimedia.org/wiki/File:Easter_Egger_Chickens_in_Canada.jpg) — archivo/atribución de la imagen (fuente 5)
- **Enlaces entrantes detectados:**
  - razas.html | Easter Egger | PR #844
- **Enlaces salientes editoriales:**
  - /razas/easter-egger.html → /blog/mejores-razas-gallinas-ponedoras.html | ancla: Guía de razas de gallinas ponedoras (contexto de color y puesta) | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/easter-egger.html → /blog/gallinas-ponedoras.html | ancla: Guía general de gallinas ponedoras | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
- **Observaciones editoriales específicas:**
  - El HTML y el checklist mantienen correctamente la cautela de que Easter Egger es una categoría/tipo variable, no una raza estandarizada, y presentan a Juan como creador de contenido educativo, no como veterinario ni avicultor.

#### `/razas/fenix-phoenix.html` — Fénix o Phoenix: ficha de la gallina ornamental

- **Título:** Fénix o Phoenix: ficha de la gallina ornamental — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes y denominaciones de la gallina Fénix/Phoenix, con los datos pendientes de confirmación señalados. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/fenix-phoenix.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Fénix o Phoenix: ficha de la gallina ornamental
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra una imagen servida desde [https://commons.wikimedia.org/wiki/Special:FilePath/Phoenix_rooster_and_hen.jpg](https://commons.wikimedia.org/wiki/Special:FilePath/Phoenix_rooster_and_hen.jpg) y un pie que identifica a JTdale, el archivo Phoenix rooster and hen.jpg, enlaza la página original de Commons, declara CC BY-SA 3.0 Unported, indica que no hubo modificaciones y dice verificado el 2026-12-20. La checklist confirma uso de esa imagen, atribución/licencia visibles, dimensions comprobadas y respuesta HTTP 200 como image/jpeg.
- **Fuentes visibles:**
  - [Bund Deutscher Rassegeflügelzüchter, tablas de razas de gallinas](https://www.bdrg.de/media/docs/Rassetafeln_Huehner.pdf) — origen tradicional, peso, número anual de huevos, color de cáscara y peso del huevo
  - [The Livestock Conservancy, “Phoenix Chicken”](https://livestockconservancy.org/phoenix-chicken/) — historia, variedades APA, aspecto, pesos, puesta, temperamento, clima y manejo
  - [Wikimedia Commons, “Phoenix rooster and hen.jpg”](https://commons.wikimedia.org/wiki/File:Phoenix_rooster_and_hen.jpg) — autoría, identificación y licencia de la imagen
  - [Hühner-Hof, “Phönix”](https://www.huehner-hof.com/rassen/huehnerrassen/phoenix-huhn/) — puesta en el primer año, tamaño de huevo y alojamiento higiénico con perchas altas; la ficha señala que sus cifras difieren de las otras fuentes
- **Enlaces entrantes detectados:**
  - razas.html | Fénix / Phoenix | PR #844
- **Enlaces salientes editoriales:**
  - /razas/fenix-phoenix.html → /index.html | ancla: Inicio | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/fenix-phoenix.html → /razas.html | ancla: Directorio de razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/fenix-phoenix.html → /razas.html | ancla: Razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/fenix-phoenix.html → /razas.html | ancla: Volver al directorio de razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
- **Observaciones editoriales específicas:**
  - La checklist advierte que la visibilidad de una referencia no implica que todas las afirmaciones del borrador hayan sido revalidadas independientemente; requiere revisión antes de fusión/publicación.
  - La checklist indica que el PR está preparado para revisión, no fusionado ni publicado.
  - El JSON-LD es JSON sintácticamente válido y declara Article con Organization para author y publisher; esto no equivale a una validación externa completa de Schema.org.

#### `/razas/indio-de-leon.html` — Indio de León: ficha de la raza aviar

- **Título:** Indio de León: ficha de la raza aviar — único dentro de las 47 fichas.
- **Metadescripción:** Referencias para conocer el Indio de León y los aspectos de su descripción que deben revisarse antes de publicar. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/indio-de-leon.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Indio de León: ficha de la raza aviar
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara: «Esta ficha se publica sin fotografía: no se identificó para este borrador una imagen cuya licencia y atribución pudieran verificarse para su reutilización». El checklist individual de la ficha 11 confirma «Sin foto» y dice que las imágenes oficiales examinadas no indicaban licencia reutilizable. No se declara ni se usa imagen en el HTML; no se infiere una licencia.
- **Fuentes visibles:**
  - [MAPA. Indio de León: información general, origen y distribución](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/indio-leon) — tema: información general, origen y distribución (fuente 1).
  - [MAPA. Indio de León: datos morfológicos](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/indio-leon/datos_morfologicos) — tema: datos morfológicos (fuente 2).
  - [MAPA. Indio de León: usos y sistema de explotación](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/indio-leon/usos_sistema) — tema: usos y sistema de explotación (fuente 3).
  - [MAPA. Razas de ganado del Catálogo Oficial de España](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/libro_razas_09052022_es.pdf) — tema: catálogo oficial de razas ganaderas de España (fuente 4).
- **Enlaces entrantes detectados:**
  - /razas.html | Indio de León | PR #844
- **Enlaces salientes editoriales:**
  - /razas/indio-de-leon.html → /index.html | ancla: Inicio | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/indio-de-leon.html → /razas.html | ancla: Directorio de razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/indio-de-leon.html → /razas.html | ancla: Razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/indio-de-leon.html → /razas.html | ancla: Volver al directorio de razas | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
- **Observaciones editoriales específicas:**
  - La meta description dice que los aspectos «deben revisarse antes de publicar», formulación que suena a borrador; el checklist confirma que el PR está preparado para revisión y no fusionado ni publicado.
  - El checklist y el HTML identifican a Juan como creador de contenido educativo, no como avicultor ni veterinario; no debe describirse como profesional de esas áreas.

#### `/razas/lakenvelder.html` — Lakenvelder: origen, aspecto y fuentes

- **Título:** Lakenvelder: origen, aspecto y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Ficha de la Lakenvelder con referencias y una lectura prudente de las descripciones disponibles. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/lakenvelder.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Lakenvelder: origen, aspecto y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra la imagen remota [https://upload.wikimedia.org/wikipedia/commons/2/2d/Poule_Lakenfelder.jpg](https://upload.wikimedia.org/wikipedia/commons/2/2d/Poule_Lakenfelder.jpg) y la atribuye a Uikitireza, con enlace a [https://commons.wikimedia.org/wiki/File:Poule_Lakenfelder.jpg](https://commons.wikimedia.org/wiki/File:Poule_Lakenfelder.jpg), licencia CC BY-SA 4.0 enlazada y declaración de que es original, sin modificaciones; indica verificación el 2026-12-20. El checklist del PR confirma la imagen usada, autoría y licencia CC BY-SA 4.0, con crédito/licencia visibles.
- **Fuentes visibles:**
  - [Cackle Hatchery](https://www.cacklehatchery.com/product/lakenvelder/) — ficha de criadero: puesta, tamaño y color del huevo, pesos aproximados, temperamento y recomendaciones de manejo.
  - [Dombird](https://dombird.org/breeds/Continental/Lakenvelder.htm) — síntesis de origen, identificación, medidas aproximadas y temperamento.
  - [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Poule_Lakenfelder.jpg) — página original de la imagen y datos de autoría/licencia declarados.
  - [Willis Grant Johnson, George O. Brown y Harrison Weir (eds.), The Poultry Book, vol. III (1905)](https://dn710600.ca.archive.org/0/items/cu31924001090202/cu31924001090202.pdf) — índice con apartados “Lakenvelders” y “Lakenvelder Standard”, como evidencia bibliográfica histórica.
- **Enlaces entrantes detectados:**
  - /razas.html | Lakenvelder | PR #844
- **Enlaces salientes editoriales:**
  - /razas/lakenvelder.html → /blog/mejores-razas-gallinas-ponedoras.html | Guía de razas de gallinas ponedoras (contexto de puesta) | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
- **Observaciones editoriales específicas:**
  - El checklist marca la revisión/fusión por jefe maestro como pendiente; declara que el PR no está fusionado ni publicado.

#### `/razas/olive-egger.html` — Olive Egger: tipo de gallina y fuentes

- **Título:** Olive Egger: tipo de gallina y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Ficha del tipo Olive Egger: fuentes consultadas, variación entre cruces y cautelas sobre la imagen propuesta. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/olive-egger.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Olive Egger: tipo de gallina y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra la imagen remota [https://upload.wikimedia.org/wikipedia/commons/7/73/Blue_Easter_Egger.jpg](https://upload.wikimedia.org/wikipedia/commons/7/73/Blue_Easter_Egger.jpg) y una leyenda que atribuye Blue Easter Egger.jpg a HZOfficial1, enlaza la página original de Wikimedia Commons y declara CC BY-SA 4.0, imagen original sin modificaciones y verificación el 2026-12-20. La leyenda especifica que el ejemplar identificado como Olive Egger está al extremo derecho y que la imagen no representa todos los cruces. El checklist del PR corrobora archivo, autoría, licencia y uso con cautela.
- **Fuentes visibles:**
  - [Olive Eggers, The Chick Hatchery](https://www.thechickhatchery.com/product/olive-eggers/) — línea/cruce comercial, apariencia, puesta, aptitud y temperamento.
  - [Olive Egger Chicken Breed: The Ultimate Guide, My Pet Chicken](https://www.mypetchicken.com/blogs/our-blog/olive-egger-chicken-the-ultimate-guide) — variación de cruces, puesta, temperamento y registros.
  - [Raising chickens for eggs, University of Minnesota Extension](https://extension.umn.edu/agriculture/animals-and-livestock/poultry/raising-chickens-for-eggs) — manejo general de ponedoras, espacio, nidales, protección y agua.
  - [Blue Easter Egger.jpg, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Blue_Easter_Egger.jpg) — identidad/atribución y licencia de la fotografía.
- **Enlaces entrantes detectados:**
  - razas.html | «Olive Egger» | PR #844
- **Enlaces salientes editoriales:**
  - /razas/olive-egger.html → /blog/mejores-razas-gallinas-ponedoras.html | «Guía de razas de gallinas ponedoras (contexto de puesta)» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
  - /razas/olive-egger.html → /blog/gallinas-ponedoras.html | «Guía general de gallinas ponedoras» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
- **Observaciones editoriales específicas:**
  - El checklist limita expresamente su validación editorial: que una fuente sea visible no significa que todas las afirmaciones del borrador se hayan revalidado independientemente.
  - No hay enlaces comerciales en la cabecera, menú o pie de esta página; no se identifica incidencia de enlaces comerciales en chrome global.
  - El contenido identifica a Juan como creador de contenido educativo, no como avicultor ni veterinario, y aclara que no sustituye el asesoramiento veterinario.

#### `/razas/paduana-padovana.html` — Paduana o Padovana: ficha y denominaciones

- **Título:** Paduana o Padovana: ficha y denominaciones — único dentro de las 47 fichas.
- **Metadescripción:** Compara las denominaciones Paduana y Padovana según las fuentes de la ficha, sin asumir que cada estándar sea intercambiable. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/paduana-padovana.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Paduana o Padovana: ficha y denominaciones
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen remota de Wikimedia Commons (Padoue dorée à liserés blancs.jpg), alt indica gallina Padovana enana dorada; pie acredita a Camille Gillet (usuario Naetoru), enlaza la página original y declara CC BY-SA 4.0, imagen original sin modificaciones y verificación 2026-12-20. El checklist confirma foto usada, autor/licencia y archivo original. El pie aclara que es una variedad enana y no representa el tamaño adulto de talla grande descrito.
- **Fuentes visibles:**
  - [Ficha técnica de la raza Padovana, proyecto Tutela della biodiversità nelle razze avicole italiane; poblaciones Sasse Rami, actualización del 11 de junio de 2024](https://www.pollitaliani.it/wp-content/uploads/2025/05/Padovana_A4-1.pdf) — Tema: historia, estándar, características, puesta y poblaciones de conservación.
  - [Rizzi et al., Egg Quality of Italian Local Chicken Breeds: I. Yield Performance and Physical Characteristics, Animals, 2023](https://www.mdpi.com/2076-2615/13/1/148) — Tema: rendimiento y características físicas/calidad de huevos de razas locales italianas.
  - [La gallina Padovana dal gran ciuffo y disciplinario de producción de Pro Avibus Nostris](https://www.tuttosullegalline.it/newsite/wp-content/uploads/2017/01/gallina-padovana.pdf) — Tema: denominación Padovana e información/reglamento de producción.
  - [Página del archivo fotográfico Padoue dorée à liserés blancs, Wikimedia Commons; autor Camille Gillet; licencia CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Padoue_dor%C3%A9e_%C3%A0_liser%C3%A9s_blancs.jpg) — Tema: archivo, autoría y licencia de la fotografía.
- **Enlaces entrantes detectados:**
  - razas.html | Paduana / Padovana | PR #844
- **Enlaces salientes editoriales:**
  - /razas/paduana-padovana.html → /blog/mejores-razas-gallinas-ponedoras.html | Guía de razas de gallinas ponedoras (contexto de puesta) | destino MAIN; el vínculo desde la ficha depende de fusionar PR #844
- **Observaciones editoriales específicas:**
  - El checklist advierte que la visibilidad de una referencia no implica revalidación independiente de todas las afirmaciones del borrador; afirma que las que necesiten mayor respaldo deben revisarse antes de fusionar/publicar.
  - En la ficha, Juan se identifica correctamente como creador de contenido educativo, no veterinario ni avicultor, y se indica que el texto no sustituye asesoramiento veterinario.

#### `/razas/pardo-de-leon.html` — Pardo de León: rasgos y referencias

- **Título:** Pardo de León: rasgos y referencias — único dentro de las 47 fichas.
- **Metadescripción:** Ficha del Pardo de León basada en fuentes identificadas, con límites explícitos donde no hay datos verificables. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pardo-de-leon.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Pardo de León: rasgos y referencias
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara expresamente: “Esta ficha se publica sin fotografía: no se identificó para este borrador una imagen cuya licencia y atribución pudieran verificarse para su reutilización.” (línea 33); no contiene imagen. El checklist individual de la ficha 12 confirma “Sin foto” porque no se localizó imagen con identidad, autoría y licencia verificables. No se atribuye una licencia a ninguna imagen.
- **Fuentes visibles:**
  - [Instituto Nacional de Investigación y Tecnología Agraria y Alimentaria (INIA), Catálogo de razas de gallinas españolas, apartado “Pardo de León”](https://www.inia.es/serviciosyrecursos/Recursos%20gen%C3%A9ticos/zoogeneticos/Documents/CATALOGO%20INIA_Gallinas.pdf) — origen, uso de plumas, puesta y pesos según la descripción técnica del catálogo.
  - [Federación Española de Avicultura, Colombicultura y Cunicultura de Raza (FESACOCUR), Comisión Nacional de Estándares, Gallo Pardo de León](https://fesacocur.es/wp-content/uploads/2025/03/estandar11_pardo.pdf) — estándar revisado el 28/12/2024: origen, rasgos, variantes y pesos mínimos/máximos.
  - [Ministerio de Agricultura, Pesca y Alimentación (MAPA), Razas de ganado del Catálogo Oficial de España, apartado de razas aviares y ficha “Pardo de León”](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/libro_razas_09052022_es.pdf) — catalogación de la raza y contexto/origen.
  - [FESACOCUR, Comisión Nacional de Estándares, Pardo de León, ficha de estándar anterior actualizada el 12/09/2020](https://fesacocur.es/wp-content/uploads/2021/11/Pardo-de-Leon.pdf) — estándar anterior y rangos de peso citados para contraste.
- **Enlaces entrantes detectados:**
  - /razas.html | Pardo de León | PR #844
- **Enlaces salientes editoriales:**
  - /razas/pardo-de-leon.html → /blog/mejores-razas-gallinas-ponedoras.html | “Guía de razas de gallinas ponedoras (contexto de puesta)” | PR #844 (según contexto de enlaces)
- **Observaciones editoriales específicas:**
  - El checklist aclara que la presencia visible de una referencia no significa que todas las afirmaciones del borrador hayan sido revalidadas de forma independiente; recomienda revisar las afirmaciones que necesiten mayor respaldo antes de fusionar/publicar.
  - El checklist marca pendiente la revisión/fusión; la ficha está preparada en la rama/PR y no está fusionada ni publicada. No se observa enlace comercial en la cabecera o pie de esta ficha; los enlaces de navegación global no se cuentan como editoriales.

#### `/razas/pekin-enana.html` — Pekín enana: ficha de la gallina bantam

- **Título:** Pekín enana: ficha de la gallina bantam — único dentro de las 47 fichas.
- **Metadescripción:** Consulta los rasgos y referencias de la Pekín enana; la ficha distingue el estándar racial de las aves que aparecen en la fotografía. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pekin-enana.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Pekín enana: ficha de la gallina bantam
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye una imagen remota de Wikimedia Commons y un pie que identifica a Calistemon, enlaza la página original y declara CC BY-SA 4.0 mediante enlace rel=license; indica que es la imagen original sin modificaciones y aclara que los pollitos son cruces Pekin bantam–Belgian d’Uccle. El checklist del PR confirma la atribución/licencia CC BY-SA 4.0 y esa aclaración. Evidencia documental suficiente en los archivos revisados.
- **Fuentes visibles:**
  - [Pierre Fressy](https://sf736a4f28221d7cb.jimcontent.com/download/version/1546631237/module/9404550286/name/origine%20des%20P%C3%A9kin%20%20PF%20%28anglais%29.pdf) — historia de las primeras importaciones y desarrollo posterior de la Cochin bantam/Pekin.
  - [American Poultry Association, The American Standard of Perfection (edición de 1958 de la revisión de 1953)](https://ia801404.us.archive.org/4/items/in.ernet.dli.2015.139972/2015.139972.The-American-Standard-Of-Perfection_text.pdf) — definición general de bantam y descripción histórica del plumaje Cochin; no valida pesos vigentes.
  - [British Columbia 4-H, Poultry Activity Guide / B.C. 4-H Poultry Manual, Publicación n.º 1110](https://www.4hab.com/wp-content/uploads/2022/05/Poultry-Activity-Guide.pdf) — manejo avícola general, incubación y observaciones generales sobre bantams; no específica de Pekin.
  - [Calistemon, “Pekin hen with seven chicks, March 2021 03.jpg”](https://commons.wikimedia.org/wiki/File:Pekin_hen_with_seven_chicks,_March_2021_03.jpg) — archivo original, identificación de la imagen y licencia; Commons describe los pollitos como cruces Pekin bantam–Belgian d’Uccle.
- **Enlaces entrantes detectados:**
  - /razas.html | Pekín enana | PR #844
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.
- **Observaciones editoriales específicas:**
  - El cuerpo no contiene enlaces editoriales internos contextuales a otras páginas; los enlaces internos de la ficha son navegación (migas de pan/directorio), no se cuentan como enlaces editoriales. No aparecen enlaces comerciales en el chrome de este HTML.
  - La ficha declara que no verificó puesta anual, color/peso del huevo ni pesos actuales de la raza; no conviene enlazarla como recomendación de ponedoras productivas ni atribuirle rendimientos.
  - La ficha recomienda cotejar un estándar vigente específico; la fuente APA visible es histórica y la página reconoce esa limitación.

#### `/razas/serrana-de-teruel.html` — Serrana de Teruel: ficha y referencias

- **Título:** Serrana de Teruel: ficha y referencias — único dentro de las 47 fichas.
- **Metadescripción:** Ficha de la Serrana de Teruel con fuentes identificadas y los datos que aún requieren confirmación editorial. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/serrana-de-teruel.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Serrana de Teruel: ficha y referencias
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. No hay elemento de imagen en la ficha. El HTML declara: «Esta ficha se publica sin fotografía: no se identificó para este borrador una imagen cuya licencia y atribución pudieran verificarse para su reutilización». El checklist confirma “Sin foto” porque la galería localizada no indicaba licencia de reutilización confirmada. No se atribuye licencia a ninguna imagen.
- **Fuentes visibles:**
  - [FESACOCUR, Estándar 18: Serrana de Teruel, Comisión Nacional de Estándares](https://fesacocur.es/wp-content/uploads/2025/09/Estandar-18-SERRANA-TERUEL.pdf) — estándar morfológico, variedades, pesos y características del huevo
  - [MAPA, Catálogo Oficial de Razas de Ganado de España, edición 2022](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/libro_razas_09052022_es.pdf) — lista oficial de razas aviares de la edición consultada
  - [AVIGASTER, Apuntes para la recuperación de la gallina Serrana de Teruel](https://www.avigaster.com/images/Apuntes-para-la-recuperacin-de-la-gallina-serrana-de-teruel.pdf) — antecedentes históricos, distribución, morfología, rusticidad y puesta
  - [AVIGASTER, Comparación productiva de la gallina Serrana de Teruel](https://www.avigaster.com/images/COMPARACION-PRODUCTIVA.pdf) — resultados de ensayo sobre crecimiento y puesta
  - [AVIGASTER, Asociación de Criadores de la Gallina Serrana de Teruel](https://www.avigaster.com/) — descripción general y cifras productivas publicadas por la asociación
  - [Diario de Teruel, “La candidatura de la gallina serrana de Teruel se atasca en el comité de razas”, 9 de mayo de 2024](https://www.diariodeteruel.es/bajoaragon/la-candidatura-de-la-gallina-serrana-de-teruel-se-atasca-en-el-comite-de-razas) — candidatura, fundación de la asociación e información censal publicada en 2024
  - [AVIGASTER, Galería de imágenes de la Gallina Serrana de Teruel](https://www.avigaster.com/index.php/galeria) — galería identificada; la ficha indica que la página consultada no declara licencia de reutilización comercial
- **Enlaces entrantes detectados:**
  - /razas.html | Serrana de Teruel | PR #844
- **Enlaces salientes editoriales:**
  - /razas/serrana-de-teruel.html (PR #844) → /index.html (PR #844) | Inicio | PR #844 (breadcrumb dentro de main)
  - /razas/serrana-de-teruel.html (PR #844) → /razas.html (PR #844) | Razas | PR #844 (breadcrumb dentro de main)
  - /razas/serrana-de-teruel.html (PR #844) → /razas.html (PR #844) | Volver al directorio de razas | PR #844
- **Observaciones editoriales específicas:**
  - No hay fotografía, de acuerdo con la nota explícita del HTML y el checklist; no es una imagen presente con licencia incompleta.

#### `/razas/vorwerk.html` — Gallina Vorwerk: origen, rasgos y fuentes

- **Título:** Gallina Vorwerk: origen, rasgos y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Una ficha de la Vorwerk con referencias para consultar su historia y características, sin convertir cifras descriptivas en promesas. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/vorwerk.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Gallina Vorwerk: origen, rasgos y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra la imagen [https://upload.wikimedia.org/wikipedia/commons/f/f1/Vorwerkhuhn.JPG](https://upload.wikimedia.org/wikipedia/commons/f/f1/Vorwerkhuhn.JPG), alt «Gallina Vorwerk, descrita en Wikimedia Commons como Vorwerkhuhn, Henne.» y una leyenda que atribuye Vorwerkhuhn.JPG a Marcus Pötschke-Schneider; enlaza la página original [https://commons.wikimedia.org/wiki/File:Vorwerkhuhn.JPG](https://commons.wikimedia.org/wiki/File:Vorwerkhuhn.JPG) y la licencia [https://creativecommons.org/licenses/by-sa/4.0/](https://creativecommons.org/licenses/by-sa/4.0/), declara «CC BY-SA 4.0», «Imagen original, sin modificaciones» y verificación el 2026-12-20. El checklist confirma que la fotografía usada es CC BY-SA 4.0 y que el crédito/licencia son visibles junto a ella.
- **Fuentes visibles:**
  - [Sonderverein der Züchter des Vorwerkhuhnes und des Zwerg-Vorwerkhuhnes, estándar de la raza](https://www.sv-vorwerk.de/standard-der-rassen/) — estándar, rasgos, pesos y peso mínimo de huevo incubable
  - [Gesellschaft zur Erhaltung alter und gefährdeter Haustierrassen (GEH), «Vorwerkhühner»](https://www.g-e-h.de/rassebeschreibungen/55-gefluegelhuhn/159-vorwerkhuhn) — historia, características, puesta y aptitud
  - [PROVIEH, «Vorwerkhühner»](https://www.provieh.de/tiere/alte-nutztierrassen/alte-huehnerrassen/vorwerkhuehner/) — historia, producción, huevos, temperamento y manejo
  - [Marcus Pötschke-Schneider, fotografía «Vorwerkhuhn.JPG», Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Vorwerkhuhn.JPG) — identificación de la fotografía y licencia CC BY-SA 4.0
- **Enlaces entrantes detectados:**
  - razas.html | Vorwerk | PR #844
- **Enlaces salientes editoriales:**
  - /blog/mejores-razas-gallinas-ponedoras.html | Guía de razas de gallinas ponedoras (contexto de puesta) | destino MAIN; enlace de la ficha PR #844
- **Observaciones editoriales específicas:**
  - Sin incidencia de enlaces comerciales en el chrome de este HTML: la cabecera contiene Inicio y Directorio de razas, y el pie no muestra enlaces comerciales.

#### `/razas/yokohama.html` — Yokohama: historia y rasgos de la raza

- **Título:** Yokohama: historia y rasgos de la raza — único dentro de las 47 fichas.
- **Metadescripción:** Ficha de la Yokohama con fuentes de estándar y conservación, separando descripción histórica de datos de manejo. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/yokohama.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization (author)`, `Organization (publisher)`.
- **H1:** Yokohama: historia y rasgos de la raza
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye una imagen de [https://upload.wikimedia.org/wikipedia/commons/c/c3/Ykohamahuhn1.jpg](https://upload.wikimedia.org/wikipedia/commons/c/c3/Ykohamahuhn1.jpg). El pie identifica a Hagen Graebner, enlaza el archivo original de Wikimedia Commons, declara CC BY-SA 3.0 Unported, indica que es original sin modificaciones y dice verificado el 2026-12-20. El checklist del PR identifica la misma imagen y licencia, y confirma crédito/licencia visibles.
- **Fuentes visibles:**
  - [The Poultry Club of Great Britain, Yokohama breed standard and history](https://www.poultryclub.org/breeds/chickens/rare-soft-feather-light/yokohama/) — estándar e historia; origen y variedades de la raza.
  - [The Livestock Conservancy, Yokohama Chicken](https://livestockconservancy.org/yokohama-chicken/) — ficha técnica de la raza: aspecto, peso, puesta, carácter, aptitud y manejo.
  - [Hobby Farms, Yokohama Chickens](https://www.hobbyfarms.com/yokohama/) — guía avícola: estándar resumido, carácter y manejo.
  - [Wikimedia Commons, Yokhama-Hühner, Hagen Graebner, CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Ykohamahuhn1.jpg) — archivo, autoría y licencia de la fotografía.
- **Enlaces entrantes detectados:**
  - /razas.html | Yokohama | PR #844
- **Enlaces salientes editoriales:**
  - /index.html | Inicio (breadcrumb dentro del contenido principal) | PR #844
  - /razas.html | Directorio de razas (breadcrumb dentro del contenido principal) | PR #844
  - /razas.html | Razas (breadcrumb dentro del contenido principal) | PR #844
  - /razas.html | Volver al directorio de razas | PR #844

### PR #846: lote 2 (fichas 21–35) ([2])

#### `/razas/asil-aseel.html` — Asil o Aseel: ficha y estándares citados

- **Título:** Asil o Aseel: ficha y estándares citados — único dentro de las 47 fichas.
- **Metadescripción:** Consulta las denominaciones y fuentes de la Asil/Aseel con un enfoque descriptivo y sin instrucciones de combate. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/asil-aseel.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization (author)`, `Organization (publisher)`.
- **H1:** Asil o Aseel: ficha y estándares citados
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen [https://upload.wikimedia.org/wikipedia/commons/5/55/Asil_chicken_Chicken_breed.jpg](https://upload.wikimedia.org/wikipedia/commons/5/55/Asil_chicken_Chicken_breed.jpg); pie atribuye a V. Thamaraiselvi, identifica Asil_chicken_Chicken_breed.jpg, enlaza la ficha original de Commons y declara CC BY-SA 4.0, con verificación indicada el 2026-12-20. Checklist del PR #846 confirma autoría y licencia. La comprobación HTTP/MIME quedó pendiente: las nueve URLs originales consultadas en el entorno devolvieron 429, y el segundo intento con miniaturas 400; no consta verificación de respuesta para esta imagen.
- **Fuentes visibles:**
  - [Estimation of genetic parameters of important economic traits in Aseel chicken, Indian Journal of Poultry Science, 2024](https://epubs.icar.org.in/index.php/IJPS/article/download/165157/60987/473508) — genética, puesta y peso del huevo en población de estudio.
  - [Asil, The Poultry Club of Great Britain](https://www.poultryclub.org/breeds/chickens/asian-hard-feather/asil/) — descripción del estándar de exhibición, comportamiento e historia.
  - [Asil Aseel Chickens, Poultry Keeper](https://poultrykeeper.com/chicken-breeds/asil-chickens/) — orientación secundaria sobre pesos y variedades/colores.
  - [Production and reproduction performance of Aseel under intensive system in tropical climate condition, 2020](https://www.entomoljournal.com/archives/2020/vol8issue1/PartT/9-1-350-586.pdf) — producción y reproducción bajo manejo intensivo tropical.
  - [Asil chicken Chicken breed.jpg, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Asil_chicken_Chicken_breed.jpg) — imagen, autoría y licencia declaradas.
- **Enlaces entrantes detectados:**
  - razas.html → /razas/asil-aseel.html | Asil / Aseel | PR #846
- **Enlaces salientes editoriales:**
  - /razas/asil-aseel.html → /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | MAIN
- **Observaciones editoriales específicas:**
  - Checklist: la comprobación directa HTTP/MIME de la imagen no quedó aprobada; reintentar antes de fusionar/publicar.
  - Checklist: el PR está preparado para revisión, no fusionado; la fusión/revisión sigue pendiente.

#### `/razas/ayam-ketawa.html` — Ayam Ketawa: fuentes sobre la gallina cantora

- **Título:** Ayam Ketawa: fuentes sobre la gallina cantora — único dentro de las 47 fichas.
- **Metadescripción:** Qué informan las fuentes sobre Ayam Ketawa y qué límites tienen los estudios de poblaciones locales. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/ayam-ketawa.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization (author)`, `Organization (publisher)`.
- **H1:** Ayam Ketawa: fuentes sobre la gallina cantora
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara literalmente: «Imagen: Sin foto: Commons no identifica inequívocamente la raza en la descripción del ejemplar». No hay imagen insertada. El checklist confirma que el archivo de Commons no identifica inequívocamente la raza. No se usó imagen; por tanto, no se atribuye licencia ni autoría de una imagen utilizada.
- **Fuentes visibles:**
  - [The long-crowing chickens in Indonesia: A review](https://www.degruyterbrill.com/document/doi/10.1515/opag-2022-0220/html) — revisión sobre gallinas indonesias de canto largo, historia y vocalización del Gaga/Ketawa
  - [Phenotype characteristics of Gaga chicken from Sidrap regency, South Sulawesi](https://iopscience.iop.org/article/10.1088/1755-1315/492/1/012103/pdf) — características fenotípicas observadas en Ayam Gaga de Sidrap
  - [The genetic diversity of ayam ketawa in Bangkalan District, Madura Island, Indonesia](https://biodiversitas.mipa.uns.ac.id/D/D2206/D220617.pdf) — diversidad genética y diferencias entre poblaciones de Ayam Ketawa en Bangkalan
  - [Early nutrition programing - an approach for improving production performance of Indonesian Native Chicken – Kampung Chicken](https://iopscience.iop.org/article/10.1088/1755-1315/788/1/012084/pdf) — datos generales de gallinas locales indonesias; no desglosa Ayam Ketawa
  - [Small-scale poultry production: technical guide](https://openknowledge.fao.org/server/api/core/bitstreams/73edfce9-c9a1-4814-b907-d86917967ed3/content) — guía general de producción avícola a pequeña escala y manejo
  - [The Laughing Chicken.jpg, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:The_Laughing_Chicken.jpg) — archivo consultado para identificación de imagen; el checklist señala que no identifica inequívocamente la raza
- **Enlaces entrantes detectados:**
  - razas.html | Ayam Ketawa | PR #846
- **Enlaces salientes editoriales:**
  - /razas/ayam-ketawa.html → /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 (origen PR #846)
- **Observaciones editoriales específicas:**
  - La ficha está en PR #846, que el checklist marca como no fusionado; no equivale a una página publicada en MAIN.
  - El checklist advierte que la inclusión de una referencia no constituye auditoría independiente de cada afirmación ni validación integral del borrador. No hay foto, según declaración explícita y checklist; la mención de Commons es evidencia de identificación fallida, no una licencia aplicable.

#### `/razas/campine.html` — Campine: origen, rasgos y fuentes

- **Título:** Campine: origen, rasgos y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Ficha de Campine con fuentes de raza y referencias técnicas, diferenciando información general de avicultura. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/campine.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Campine: origen, rasgos y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye la imagen [https://upload.wikimedia.org/wikipedia/commons/5/5c/Campine_Silver.jpg](https://upload.wikimedia.org/wikipedia/commons/5/5c/Campine_Silver.jpg), alt «Gallina Campine plateada», y atribuye a Cirasa Giovanni, Campine_Silver.jpg. El pie enlaza la página original de Wikimedia Commons y declara CC BY-SA 3.0 con rel=license y verificación el 2026-12-20. El checklist confirma autor, archivo, licencia y dimensiones originales de 1024×768. La respuesta HTTP/MIME de la URL de imagen no quedó verificada: el checklist informa HTTP 429 para las nueve URLs originales restantes y HTTP 400 en el segundo intento con miniaturas; por tanto, la licencia/atribución está documentada, pero no se afirma disponibilidad HTTP comprobada.
- **Fuentes visibles:**
  - [The Livestock Conservancy — Campine Chicken](https://livestockconservancy.org/campine-chicken/) — Tema: origen, rasgos, puesta, carácter y aptitud de la Campine.
  - [Oklahoma State University — Campine Chickens](https://breeds.okstate.edu/poultry/chickens/campine-chickens) — Tema: estándar y aspecto, pesos y características de los huevos.
  - [Government of British Columbia — Small Flock Poultry Health](https://www2.gov.bc.ca/assets/gov/farming-natural-resources-and-industry/agriculture-and-seafood/animal-and-crops/animal-production/small_flock_manual.pdf) — Tema: orientación general para pequeños lotes sobre ventilación, cama y superficie interior; no específica de Campine.
  - [Wikimedia Commons — Campine Silver.jpg](https://commons.wikimedia.org/wiki/File:Campine_Silver.jpg) — Tema: registro de la imagen y licencia.
- **Enlaces entrantes detectados:**
  - razas.html | Campine | PR #846
- **Enlaces salientes editoriales:**
  - /razas/campine.html → /blog/gallinas-ponedoras.html | ancla: «Guía de gallinas ponedoras» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 (según main-targets.md).
- **Observaciones editoriales específicas:**
  - El checklist deja pendiente la comprobación HTTP/MIME de la imagen de Campine (la URL original respondió HTTP 429 desde el entorno; el intento con miniatura, HTTP 400). No confundir la licencia documentada con disponibilidad de la imagen verificada.
  - El checklist indica que la rama está preparada para revisión, no fusionada, y deja pendiente la revisión/fusión final.

#### `/razas/croad-langshan.html` — Croad Langshan: historia y estándar

- **Título:** Croad Langshan: historia y estándar — único dentro de las 47 fichas.
- **Metadescripción:** Historia y estándares citados para la Croad Langshan, distinguiendo la ilustración histórica de una imagen de aves actuales. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/croad-langshan.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Croad Langshan: historia y estándar
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye una imagen de Wikimedia de una lámina histórica genérica titulada Langshan (Allen & Ginter, 1891; litografía de August Gast), alt y dimensiones 1572×2818; el pie identifica autoría/obra, enlaza la página original de Commons y declara CC0 1.0 con enlace rel=license. El checklist del PR confirma uso, atribución y CC0 1.0 tras contrastar metadatos de Commons. El HTML advierte expresamente que no es foto ni prueba de ejemplares Croad Langshan actuales. La respuesta HTTP/MIME de esta imagen no está verificada: checklist informa que nueve URLs originales, incluida esta por el alcance de diez imágenes, respondieron HTTP 429 y deja esa revisión pendiente.
- **Fuentes visibles:**
  - [The Poultry Club: Croad Langshan](https://www.poultryclub.org/breeds/chickens/soft-feather-heavy/croad-langshan/) — Historia y tipo Croad Langshan; cita para historia y estándar.
  - [The Livestock Conservancy: Langshan Chicken](https://livestockconservancy.org/langshan-chicken/) — Pesos, puesta, carácter, aptitud y condiciones de manejo.
  - [Open Poultry Standards: Croad Langshan](https://www.openpoultrystandards.com/chicken-breeds/croad-langshan) — Estándar y pesos de referencia.
  - [Backyard Poultry: Breed Profile: Langshan Chicken](https://backyardpoultry.iamcountryside.com/chickens-101/langshan-chicken-breed-profile/) — Puesta, carácter, aptitud y manejo.
  - [Wikimedia Commons: Langshan, Prize and Game Chickens series](https://commons.wikimedia.org/wiki/File:Langshan,_from_the_Prize_and_Game_Chickens_series_%28N20%29_for_Allen_&_Ginter_Cigarettes_MET_DP835075.jpg) — Registro de la ilustración usada y licencia indicada.
  - La descripción de temas resume las atribuciones visibles en el cuerpo; no implica auditoría independiente de las fuentes.
- **Enlaces entrantes detectados:**
  - razas.html | Croad Langshan | PR #846
- **Enlaces salientes editoriales:**
  - /razas/croad-langshan.html → /blog/gallinas-ponedoras.html | ancla: Guía de gallinas ponedoras | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 (según contexto)
  - /razas/croad-langshan.html → /blog/mejores-razas-gallinas-ponedoras.html | ancla: Comparativa de razas ponedoras | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 (según contexto)
- **Observaciones editoriales específicas:**
  - La verificación directa HTTP/MIME de la imagen sigue pendiente (HTTP 429 en el entorno según el checklist), aunque el HTML y el checklist documentan imagen, atribución y licencia CC0 1.0.
  - Los pesos publicados difieren entre fuentes (estándar británico y The Livestock Conservancy); el cuerpo los atribuye por separado y el checklist pide conservar esa cautela.
  - El aviso educativo identifica correctamente a Juan como creador de contenido educativo, no veterinario ni avicultor.

#### `/razas/cuclillo-de-rennes.html` — Cuclillo de Rennes: ficha y denominación

- **Título:** Cuclillo de Rennes: ficha y denominación — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre el Coucou de Rennes y su denominación en español, con rasgos y datos atribuidos a su referencia. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/cuclillo-de-rennes.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Cuclillo de Rennes: ficha y denominación
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. Imagen presente: [https://upload.wikimedia.org/wikipedia/commons/8/87/Poule_coucou_de_Rennes_2019.jpg](https://upload.wikimedia.org/wikipedia/commons/8/87/Poule_coucou_de_Rennes_2019.jpg). El pie identifica a Thomon y el archivo Poule_coucou_de_Rennes_2019.jpg, enlaza la página original de Commons y declara CC BY-SA 4.0; la checklist confirma autoría, licencia y dimensiones originales 3864×5152. La comprobación directa HTTP/MIME quedó pendiente: la checklist informa respuesta 429 para las URL originales desde ese entorno.
- **Fuentes visibles:**
  - [Federación de Razas de Bretaña, Coucou de Rennes](https://www.races-de-bretagne.fr/decouvrez-les-races/coucou-de-rennes/) — origen e historia, estándar, rasgos, puesta, aptitud y sistema regional de producción
  - [Jean-Luc Maillard, La poule Coucou de Rennes : de la conservation du patrimoine à sa valorisation économique](https://journals.openedition.org/essais/7956) — conservación de la raza e historia de su valorización económica
  - [Asociación de Productores de Coucou de Rennes, Notre histoire](https://coucouderennes.com/index.php/category/notre-histoire/) — historia y circuito regional de productores
  - [Wikimedia Commons, Poule coucou de Rennes 2019](https://commons.wikimedia.org/wiki/File:Poule_coucou_de_Rennes_2019.jpg) — página de la imagen y registro de licencia
- **Enlaces entrantes detectados:**
  - /razas.html | Cuclillo de Rennes / Coucou de Rennes | PR #846
- **Enlaces salientes editoriales:**
  - /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras
  - /pollos-engorde.html | Guía de pollos de engorde
- **Observaciones editoriales específicas:**
  - La checklist deja pendiente verificar respuesta HTTP/MIME de la imagen original: la respuesta desde el entorno de revisión fue 429; no equivale a falta de atribución o licencia declarada.
  - La ficha declara que no pudo verificar una cifra anual fiable de puesta ni el color o peso del huevo; evita publicar valores no corroborados.
  - El HTML de esta ficha no muestra enlaces comerciales en su cabecera, navegación o pie. El aviso identifica correctamente a Juan como creador de contenido educativo, no veterinario ni avicultor.

#### `/razas/fayoumi.html` — Fayoumi: fuentes sobre la gallina egipcia

- **Título:** Fayoumi: fuentes sobre la gallina egipcia — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre Fayoumi y adaptación, con contexto para distinguir resultados experimentales de datos de campo. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/fayoumi.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Fayoumi: fuentes sobre la gallina egipcia
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML declara la imagen en [https://upload.wikimedia.org/wikipedia/commons/9/93/Cory%27s_chickens_09_-_Egyptian_Fayoumi_pullet_%2828488787120%29_%28cropped%29.jpg](https://upload.wikimedia.org/wikipedia/commons/9/93/Cory%27s_chickens_09_-_Egyptian_Fayoumi_pullet_%2828488787120%29_%28cropped%29.jpg), alt «Pollita Fayoumi egipcia de plumaje plateado pencillado», dimensiones 2058×2255 y pie con atribución a Joe Mabel, nombre del archivo, enlace a Wikimedia Commons y licencia CC BY-SA 3.0 con enlace a la licencia. El pie dice que la licencia se corrigió desde CC BY-SA 2.0 del borrador y que se verificó el 2026-12-20; el checklist confirma esa corrección y el archivo/original. La comprobación directa HTTP/MIME quedó pendiente en el checklist por respuestas HTTP 429 a las URL originales restantes; esto no equivale a falta de licencia documentada.
- **Fuentes visibles:**
  - [Improvement and adaptation of the Fayoumi chicken](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5FEABA1F2E9C446EF2E5AC6032AB9A07/S1014233900000328a.pdf/improvement_and_adaptation_of_the_fayoumi_chicken.pdf) — tema: origen, adaptación e investigación técnica sobre Fayoumi.
  - [Chicken genetic resources used in smallholder production systems and opportunities for their development](https://www.fao.org/4/al675e/al675e00.pdf) — tema: recursos genéticos, líneas y resultados de estudios de Fayoumi; se distinguen resultados experimentales de datos de campo.
  - [Egyptian Fayoumi Chicken: Breed Profile](https://backyardpoultry.iamcountryside.com/chickens-101/egyptian-fayoumi-chicken-breed-profile/) — tema: perfil divulgativo de raza, aspecto, temperamento y cifras orientativas de puesta/peso.
  - [Fayoumi pullet photograph: author and license](https://commons.wikimedia.org/wiki/File:Cory%27s_chickens_09_-_Egyptian_Fayoumi_pullet_%2828488787120%29_%28cropped%29.jpg) — tema: autoría y registro de licencia de la imagen; no fuente de afirmaciones zootécnicas.
- **Enlaces entrantes detectados:**
  - razas.html | Fayoumi | PR #846
- **Enlaces salientes editoriales:**
  - /razas/fayoumi.html (PR #846) | «Guía de gallinas ponedoras» | /blog/gallinas-ponedoras.html (MAIN)
- **Observaciones editoriales específicas:**
  - El checklist del lote deja pendiente la comprobación directa de HTTP/MIME para las imágenes originales restantes: se registraron HTTP 429 desde ese entorno. La autoría y licencia de esta imagen sí están documentadas en HTML y checklist.
  - La ficha indica expresamente que Juan es creador de contenido educativo, no veterinario ni avicultor; conserva ese encuadre y no lo presenta como profesional o criador.

#### `/razas/flor-d-ametller.html` — Flor d’Ametller: denominación y fuentes

- **Título:** Flor d’Ametller: denominación y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre la Flor d’Ametller y los límites de la documentación e imagen identificadas hasta ahora. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/flor-d-ametller.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Flor d’Ametller: denominación y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara literalmente: «Imagen: Sin foto: la candidata de Commons corresponde a flores de almendro, no a una gallina». El checklist del lote confirma que no se usa foto por esa misma razón. La ficha no declara una imagen utilizada; no corresponde inferir ni atribuir una licencia.
- **Fuentes visibles:**
  - [Estándar de la Flor D’Ametller, FESACOCUR](https://fesacocur.es/wp-content/uploads/2025/09/Estandar-Flor-D-Ametller.pdf) — estándar, origen, rasgos, pesos y mínimo de peso del huevo.
  - [Gallos y gallinas pequeñas, AUFÈNIX Barcelona](https://aufenixbarcelona.cat/es/nus/fichas-didacticas/gallos-y-gallinas-pequenas/) — descripción y conservación de aves pequeñas; el texto la cita sobre aptitud clueca y recuperación.
  - [Descriptores sencillos para la diferenciación de huevos en fenotipos aviares, AICA 10, 2017](https://www.aicarevista.com/app/download/16491151625/AICA2017GUAT_Trabajo001.pdf?t=1635175165) — muestra de 40 huevos y descripción de aptitud materna.
  - [Archivo Flor d’ametller en Wikimedia Commons: flores de almendro, no una gallina](https://commons.wikimedia.org/wiki/File:Flor_d%27ametller.JPG) — archivo candidato descartado porque representa flores, no un ave.
- **Enlaces entrantes detectados:**
  - razas.html | Flor d’Ametller | PR #846
- **Enlaces salientes editoriales:**
  - /razas/flor-d-ametller.html → /blog/gallinas-ponedoras.html | «Guía de gallinas ponedoras» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 (enlace del cuerpo, Lecturas relacionadas).
  - /razas/flor-d-ametller.html → /guia-incubadora.html | «Guía general de incubación» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 según el contexto de enlaces (enlace del cuerpo, Lecturas relacionadas).
- **Observaciones editoriales específicas:**
  - El checklist indica que la rama del lote está preparada para revisión/PR y no fusionada; la ficha no debe tratarse como publicada en MAIN.
  - El propio texto advierte que no se verificó una cifra fiable de huevos por gallina y año; no presenta el peso mínimo del estándar ni la media de la muestra como una tasa anual de puesta.

#### `/razas/golden-comet-red-star.html` — Golden Comet y Red Star: líneas de puesta

- **Título:** Golden Comet y Red Star: líneas de puesta — único dentro de las 47 fichas.
- **Metadescripción:** Diferencias de denominación y referencias para Golden Comet y Red Star; los datos de líneas no son garantías de resultados. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/golden-comet-red-star.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Golden Comet y Red Star: líneas de puesta
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara literalmente: «Imagen: Sin foto: no se halló imagen identificada inequívocamente con licencia comercial verificable.» El checklist del lote confirma para la ficha 24: «Sin foto: no se verificó una imagen identificada inequívocamente y con licencia comercial.» No hay imagen presente cuya licencia o atribución evaluar.
- **Fuentes visibles:**
  - [Hoover's Hatchery, Golden Comet](https://www.hoovershatchery.com/golden-comet) — denominación, características y estimación de puesta del producto Golden Comet.
  - [McMurray Hatchery, Red Star](https://www.mcmurrayhatchery.com/red_star.html) — denominación, características y puesta del producto Red Star.
  - [Penn State Extension, Management Requirements for Laying Flocks](https://extension.psu.edu/management-requirements-for-laying-flocks/) — pautas generales para manejo de lotes ponedores.
  - [University of Minnesota Extension, Caring for Chickens in Cold Weather](https://extension.umn.edu/agriculture/animals-and-livestock/poultry/caring-for-chickens-in-cold-weather) — manejo de gallinas en tiempo frío.
- **Enlaces entrantes detectados:**
  - razas.html | Golden Comet y Red Star | PR #846
- **Enlaces salientes editoriales:**
  - /blog/mejores-razas-gallinas-ponedoras.html | Comparativa de razas ponedoras | PR #846
  - /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | PR #846
- **Observaciones editoriales específicas:**
  - Sin imagen explícitamente declarada; no hay evidencia de una imagen con licencia pendiente de atribución. El HTML inspeccionado no contiene enlaces comerciales en su cabecera o pie.

#### `/razas/la-fleche.html` — La Flèche: historia y referencias de la raza

- **Título:** La Flèche: historia y referencias de la raza — único dentro de las 47 fichas.
- **Metadescripción:** Consulta las fuentes de La Flèche y los límites de los datos de estándar y manejo citados en su ficha. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/la-fleche.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** La Flèche: historia y referencias de la raza
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye imagen de Gord Webster (La Flèche close-up.jpg), enlace a su página de Wikimedia Commons y atribución/licencia CC BY-SA 2.0; aclara que el sexo no se confirma y consigna verificación el 2026-12-20. El checklist del PR también registra autor, licencia y original 2048×1536, y dice que las licencias/autorías se contrastaron con metadatos de Commons. La respuesta HTTP/MIME de esta URL quedó pendiente en el checklist; no se presenta como verificada.
- **Fuentes visibles:**
  - [The Livestock Conservancy, “La Fleche Chicken”](https://livestockconservancy.org/la-fleche-chicken/) — conservación, datos de producción y manejo.
  - [Poules de France, ficha “La Flèche”, colección editada por BODIN SA, mayo de 2011](https://www.poules-racesdefrance.fr/wp-content/uploads/2017/03/32_FLECHE.pdf) — historia, estándar, puesta y manejo.
  - [Oklahoma State University, “La Fleche Chickens”](https://breeds.okstate.edu/poultry/chickens/la-fleche-chickens) — características, peso, huevos y referencias bibliográficas.
  - [Volaille-Poultry, “La Flèche”](https://www.volaille-poultry.eu/La%20Fleche.pdf) — descripción del estándar francés; indica revisión del estándar en 2015.
  - [Penn State Extension, “Small Scale Poultry Housing”](https://extension.psu.edu/small-scale-poultry-housing) — guía general de alojamiento para aves a pequeña escala; actualizada el 25 de junio de 2026.
  - [Wikimedia Commons, “File: La Flèche close-up.jpg”](https://commons.wikimedia.org/wiki/File:La_Fl%C3%A8che_close-up.jpg) — autoría y licencia de la fotografía.
- **Enlaces entrantes detectados:**
  - /razas.html | La Flèche | PR #846
- **Enlaces salientes editoriales:**
  - /razas/la-fleche.html → /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | MAIN
  - /razas/la-fleche.html → /blog/mejores-razas-gallinas-ponedoras.html | Comparativa de razas ponedoras | MAIN
- **Observaciones editoriales específicas:**
  - La comprobación directa HTTP/MIME de la imagen no quedó aprobada: el checklist indica que nueve URLs originales, incluida esta, respondieron HTTP 429 en ese entorno y que debe reintentarse antes de fusionar/publicar.
  - En el texto visible de las fuentes 1, 3, 4 y 5 queda abierta la nota parentética descriptiva sin paréntesis de cierre; incidencia menor de edición.
  - El aviso educativo identifica a Juan como creador de contenido educativo, no veterinario ni avicultor; el HTML no lo presenta con esas profesiones.

#### `/razas/onagadori.html` — Onagadori: historia y rasgos de la raza

- **Título:** Onagadori: historia y rasgos de la raza — único dentro de las 47 fichas.
- **Metadescripción:** Ficha de Onagadori con fuentes de su historia y cautelas al interpretar descripciones del plumaje. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/onagadori.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Onagadori: historia y rasgos de la raza
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen [https://upload.wikimedia.org/wikipedia/commons/8/89/Gold_Onagadori.jpg](https://upload.wikimedia.org/wikipedia/commons/8/89/Gold_Onagadori.jpg), alt «Gallo Onagadori Goshiki, plumaje negro pechiblanco dorado»; pie atribuye a Diandra Dills, Gold_Onagadori.jpg, enlaza la página original de Commons y declara CC BY-SA 3.0 con enlace rel=license; indica verificación 2026-12-20. Checklist individual ficha 25 confirma autoría/licencia y Commons, original 480×611; registra comprobación inicial HTTP 200 e image/jpeg para Onagadori.
- **Fuentes visibles:**
  - [Tosa Onagadori Long-tailed Fowl: designación e historia local; recopila referencias de la Agencia de Asuntos Culturales de Japón y de Nankoku](https://animal.jtrip-portal.com/en/animals/onagadori/) — tema: designación e historia local.
  - [Marcin Różewicz y Karol Kaszperuk, Long-crowing and Long-tailed Chickens - Characteristics of the Breeds, Wiadomości Zootechniczne, 2018](https://wz.iz.edu.pl/files/WZ_2018_4_art22_en.pdf) — tema: características y manejo de razas de cola larga, incluido Onagadori.
  - [Tatsuhiko Goto y coautores, Characteristics of Egg-related Traits in the Onagadori Breed of Chickens, The Journal of Poultry Science, 2015](https://www.jstage.jst.go.jp/article/jpsa/52/2/52_0140109/_article) — tema: rasgos relacionados con los huevos y madurez sexual.
  - [Takao Oka y coautores, Time-Dependent Changes in the Genetic Diversity and Structure of the Onagadori Breed of Chickens, The Journal of Poultry Science, 2014](https://www.jstage.jst.go.jp/article/jpsa/51/3/51_0130199/_article) — tema: diversidad y estructura genética/conservación.
  - [Diandra Dills, Gold Onagadori, página original del archivo en Wikimedia Commons, CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Gold_Onagadori.jpg) — tema: procedencia, atribución y licencia de la imagen.
- **Enlaces entrantes detectados:**
  - razas.html → /razas/onagadori.html | Onagadori | PR #846
- **Enlaces salientes editoriales:**
  - /razas/onagadori.html → /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846; enlace en PR #846

#### `/razas/pairal.html` — Gallina Pairal: ficha y fuentes disponibles

- **Título:** Gallina Pairal: ficha y fuentes disponibles — único dentro de las 47 fichas.
- **Metadescripción:** Revisa lo documentado sobre la Pairal y los límites de la información y de las imágenes disponibles. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pairal.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Gallina Pairal: ficha y fuentes disponibles
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara: «Imagen: Sin foto: no se encontró archivo original con autoría y licencia comercial verificables.» El checklist confirma para Pairal: «Sin foto: no se halló archivo original con autoría/licencia comercial verificables». No se declara imagen presente ni una licencia; corresponde a omisión explícita de imagen.
- **Fuentes visibles:**
  - [FESACOCUR, «Pairal», estándar de raza, código ESGE002, actualización del 25/05/2025](https://fesacocur.es/wp-content/uploads/2025/09/Modelo-Estandar-E2-PAIRAL.pdf) — estándar y características de la raza
  - [Parés-Casanova, P. M., Sagrera, M. y Mira, E. (2017), «Descriptores sencillos para la diferenciación de huevos en fenotipos aviares», Actas Iberoamericanas de Conservación Animal, 10, pp. 1–6](https://www.aicarevista.com/app/download/16491151625/AICA2017GUAT_Trabajo001.pdf?t=1635175165) — estudio descriptivo de huevos Pairal y otros fenotipos aviares
  - [Associació d’Amics de la Gallina Pairal, página de inicio y presentación de la labor de recuperación y conservación](https://www.gallinapairal.org/) — recuperación y conservación de la población Pairal
  - [Department for Environment, Food &amp; Rural Affairs, Reino Unido, «Poultry welfare recommendations», guía de bienestar avícola en granja](https://www.gov.uk/government/publications/poultry-on-farm-welfare/poultry-welfare-recommendations) — recomendaciones generales de bienestar y alojamiento avícola
- **Enlaces entrantes detectados:**
  - razas.html | Pairal | PR #846
- **Enlaces salientes editoriales:**
  - /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | destino MAIN (según main-targets.md; el contexto de enlaces lo marca PR #846)
  - /blog/mejores-razas-gallinas-ponedoras.html | Comparativa de razas ponedoras | destino MAIN (según main-targets.md; el contexto de enlaces lo marca PR #846)
- **Observaciones editoriales específicas:**
  - El JSON-LD es JSON sintácticamente válido y declara el tipo schema.org Article.
  - La ausencia de foto está declarada explícitamente y respaldada por el checklist; no hay imagen presente a la que atribuir licencia.
  - Incidencia separada de chrome global: los extractos de páginas MAIN en main-targets.md muestran las etiquetas «Afiliados» y «Ebooks» en navegación global. No son enlaces editoriales del cuerpo de Pairal y no se recomiendan; el HTML auditado no las muestra en su cabecera o pie.
  - El checklist indica que la rama está preparada para revisión y no fusionada; no se debe tratar la página como publicada.

#### `/razas/paraiso.html` — Gallina Paraíso: historia y documentación

- **Título:** Gallina Paraíso: historia y documentación — único dentro de las 47 fichas.
- **Metadescripción:** Historia y referencias citadas para la gallina Paraíso, diferenciando fuentes históricas de información actual. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/paraiso.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Gallina Paraíso: historia y documentación
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara literalmente: «Imagen: Sin foto: la fotografía asociativa consultada no confirma una licencia de reutilización comercial». El checklist del PR confirma para Paraíso: «Sin foto: la fotografía consultada no acredita licencia de reutilización comercial». No hay imagen insertada ni atribución/licencia de imagen en el HTML; no se infiere ni inventa licencia.
- **Fuentes visibles:**
  - [Mundo Avícola, 1927, número 61: características y estándar de Paraíso blanca](https://ddd.uab.cat/pub/munavi/munavi_a1927m1v6n61@reavicultura.pdf) — características y estándar histórico de Paraíso blanca
  - [Mundo Avícola, 1927, número 72: historia, aptitudes y resultados de puesta de Paraíso](https://ddd.uab.cat/pub/munavi/munavi_a1927m12v6n72@reavicultura.pdf) — historia, aptitudes y resultados históricos de puesta
  - [Entrevista a criador sobre la recuperación de Paraíso, 16 de noviembre de 2018](https://www.fincacasarejo.com/razas/tras-los-origenes-de-la-raza-de-gallina-paraiso) — testimonio sobre recuperación de la línea Paraíso leonado
  - [Gallina Paraíso: historia, origen y características, TRI-TRO](https://www.tri-tro.com/gallina-paraiso-raza/) — historia, origen y características
  - [Catálogo oficial de razas ganaderas: especies aviares, MAPA](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar) — consulta del catálogo oficial de especies aviares
- **Enlaces entrantes detectados:**
  - razas.html | Paraíso | PR #846
- **Enlaces salientes editoriales:**
  - /razas/paraiso.html → /blog/gallinas-ponedoras.html | «Guía de gallinas ponedoras» | PR #846
  - /razas/paraiso.html → /guia-incubadora.html | «Guía general de incubación» | PR #846
- **Observaciones editoriales específicas:**
  - El JSON-LD es JSON sintácticamente válido; declara Article y objetos Organization para author y publisher.
  - Sin imagen por falta de verificación de licencia comercial de la fotografía consultada; se distingue de una imagen presente con evidencia incompleta.
  - El checklist deja pendiente la verificación HTTP/MIME de nueve URLs de imágenes de otras fichas del lote; no atribuye una comprobación de imagen a Paraíso.
  - El contexto de enlaces cubre documento completo. Los enlaces a Inicio y Directorio de razas/Razas/Volver al directorio de razas son navegación o ruta, no enlaces editoriales; no aparecen enlaces comerciales en la cabecera o pie de este HTML.

#### `/razas/shamo.html` — Shamo: ficha de la raza y referencias

- **Título:** Shamo: ficha de la raza y referencias — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre la Shamo y sus estándares, tratadas desde una perspectiva descriptiva y de bienestar aviar. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/shamo.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Shamo: ficha de la raza y referencias
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra la imagen [https://upload.wikimedia.org/wikipedia/commons/9/97/Shamo_chicken.jpg](https://upload.wikimedia.org/wikipedia/commons/9/97/Shamo_chicken.jpg), alt «Gallo Shamo fotografiado por Minseong Kim», pie con autor Minseong Kim, enlace a la página original de Commons y licencia CC BY-SA 4.0; el checklist del lote confirma archivo, autoría, licencia y dimensiones 2258×4009 contrastados con metadatos de Commons. El checklist deja pendiente la comprobación HTTP/MIME: las nueve URLs originales restantes respondieron 429 desde ese entorno; no se debe interpretar como licencia ausente.
- **Fuentes visibles:**
  - [The Livestock Conservancy, Shamo Chicken](https://livestockconservancy.org/shamo-chicken/) — Historia, estado de conservación, estándar, pesos, puesta, carácter y manejo de Shamo.
  - [The Poultry Club, Shamo](https://www.poultryclub.org/breeds/chickens/asian-hard-feather/shamo/) — Historia y descripción de la raza; contexto histórico de las peleas.
  - [SASPO, O Shamo, Chu Shamo and Bantam Shamo Breed Standard, 2011](https://saspo.org.za/wp-content/uploads/2026/07/SASPO-O-Shamo-Chu-Shamo-and-Bantam-Chamo-Breed-Standard.pdf) — Estándar de variedades Shamo, aspecto, pesos y color del huevo.
  - [Utah State University Extension, Housing Backyard Chickens](https://extension.usu.edu/poultry/research/housing-backyard-chickens) — Pautas generales de alojamiento de gallinas de traspatio, no específicas de Shamo.
  - [Wikimedia Commons, Shamo chicken.jpg, Minseong Kim, CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Shamo_chicken.jpg) — Procedencia, autoría y licencia declaradas para la imagen.
- **Enlaces entrantes detectados:**
  - razas.html | Shamo | PR #846
- **Enlaces salientes editoriales:**
  - /razas/shamo.html → /blog/gallinas-ponedoras.html | «Guía de gallinas ponedoras» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846; enlace del bloque Lecturas relacionadas.
- **Observaciones editoriales específicas:**
  - La comprobación directa de disponibilidad y MIME de la imagen original quedó pendiente según el checklist; esto no contradice la atribución/licencia documentada.

#### `/razas/siciliana-buttercup.html` — Siciliana o Buttercup: ficha de la gallina

- **Título:** Siciliana o Buttercup: ficha de la gallina — único dentro de las 47 fichas.
- **Metadescripción:** Denominaciones y fuentes de la Siciliana/Buttercup; consulta qué rasgos describen las referencias citadas. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/siciliana-buttercup.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Siciliana o Buttercup: ficha de la gallina
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen presente en [https://upload.wikimedia.org/wikipedia/commons/b/b2/Sicilian_Buttercup_Chicken.jpg](https://upload.wikimedia.org/wikipedia/commons/b/b2/Sicilian_Buttercup_Chicken.jpg), alt «Gallina Siciliana Buttercup»; pie atribuye a Just chaos, identifica Sicilian_Buttercup_Chicken.jpg y enlaza la página original de Commons y CC BY 2.0 ([https://creativecommons.org/licenses/by/2.0/)](https://creativecommons.org/licenses/by/2.0/%29), con verificación indicada el 2026-12-20. El checklist del lote confirma autor, licencia y dimensiones originales 799×655. La comprobación directa HTTP/MIME quedó pendiente: el checklist informa que nueve URL originales respondieron HTTP 429 desde ese entorno; no afirma que esta imagen haya pasado esa comprobación.
- **Fuentes visibles:**
  - [The Livestock Conservancy, Buttercup Chicken](https://livestockconservancy.org/buttercup-chicken/) — historia, pesos, puesta, carácter, clima y manejo.
  - [Oklahoma State University, Buttercup Chickens](https://breeds.okstate.edu/poultry/chickens/buttercup-chickens) — estándar/aspecto, pesos, huevos y aptitud.
  - [American Buttercup Club, About the Breed](https://www.americanbuttercupclub.org/about-the-breed.html) — historia, estándar y aspecto.
  - [Wikimedia Commons, Sicilian Buttercup Chicken](https://commons.wikimedia.org/wiki/File:Sicilian_Buttercup_Chicken.jpg) — archivo y registro de licencia de la imagen.
- **Enlaces entrantes detectados:**
  - razas.html | Siciliana / Buttercup | PR #846
- **Enlaces salientes editoriales:**
  - /razas/siciliana-buttercup.html → /blog/gallinas-ponedoras.html | «Guía de gallinas ponedoras» | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846 (ya presente en «Lecturas relacionadas»).
- **Observaciones editoriales específicas:**
  - La verificación directa HTTP/MIME de las imágenes originales permanece pendiente según el checklist del lote; no se debe presentar como aprobada. La licencia y atribución de esta imagen sí están documentadas en el HTML y el checklist.

#### `/razas/sumatra.html` — Sumatra: ficha de la raza de gallina

- **Título:** Sumatra: ficha de la raza de gallina — único dentro de las 47 fichas.
- **Metadescripción:** Historia, características y referencias de la Sumatra con cautela ante datos que dependan de población o variedad. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/sumatra.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization (author)`, `Organization (publisher)`.
- **H1:** Sumatra: ficha de la raza de gallina
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen [https://upload.wikimedia.org/wikipedia/commons/8/84/Ayam_black_sumatra.jpg](https://upload.wikimedia.org/wikipedia/commons/8/84/Ayam_black_sumatra.jpg), alt «Ejemplar de Sumatra negra»; pie atribuye «Dimas pramuditha; Ayam_black_sumatra.jpg», enlaza la página original de Commons y declara CC BY-SA 4.0 con enlace de licencia; indica verificación 2026-12-20. La checklist confirma Dimas pramuditha, CC BY-SA 4.0, Commons y original 602×448; la comprobación HTTP/MIME quedó pendiente/no aprobada para las nueve URLs restantes, por respuestas 429 en este entorno y 400 en el segundo intento con miniaturas. No equivale a licencia no verificada: la evidencia de atribución/licencia sí consta en HTML y checklist.
- **Fuentes visibles:**
  - [The Livestock Conservancy: Sumatra Chicken](https://livestockconservancy.org/sumatra-chicken/) — tema: origen e historia, estándar/aspecto, puesta y carácter/reproducción de la Sumatra.
  - [University of Wisconsin-Madison Extension: Chicken Breeds and Varieties](https://4h.extension.wisc.edu/files/2026/02/Chicken-breeds-and-varieties.pdf) — tema: variedades, rasgos, pesos estándar y color de cáscara.
  - [NC State Extension: Keeping Garden Chickens in North Carolina](https://content.ces.ncsu.edu/keeping-garden-chickens-in-north-carolina) — tema: pautas generales de alojamiento, ventilación y protección del gallinero/corral.
  - [Wikimedia Commons: Ayam black sumatra.jpg](https://commons.wikimedia.org/wiki/File:Ayam_black_sumatra.jpg) — tema: página original/registro de licencia de la imagen.
- **Enlaces entrantes detectados:**
  - razas.html | Sumatra | PR #846
- **Enlaces salientes editoriales:**
  - /razas/sumatra.html → /blog/gallinas-ponedoras.html | Guía de gallinas ponedoras | destino MAIN; el vínculo desde la ficha depende de fusionar PR #846; enlace editorial en «Lecturas relacionadas» (origen PR #846).
- **Observaciones editoriales específicas:**
  - La checklist deja pendiente la comprobación HTTP/MIME de las imágenes: indica que las nueve URLs originales restantes respondieron 429 y que el segundo intento con miniaturas respondió 400; debe reintentarse antes de fusionar/publicar. No se marca esa comprobación como aprobada.
  - La checklist indica que este PR está preparado para revisión, no fusionado; la revisión/fusión permanece pendiente.
  - El aviso educativo de la ficha identifica a Juan como creador de contenido educativo, no veterinario ni avicultor, y aclara que el texto no sustituye asesoramiento veterinario.

### PR #847: lote 3 (fichas 36–50) ([3])

#### `/razas/barbuda-de-uccle.html` — Barbuda de Uccle: ficha de la bantam

- **Título:** Barbuda de Uccle: ficha de la bantam — único dentro de las 47 fichas.
- **Metadescripción:** Rasgos y estándares citados para la Barbuda de Uccle, con fuentes claramente diferenciadas de recomendaciones generales. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/barbuda-de-uccle.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Barbuda de Uccle: ficha de la bantam
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen remota de Wikimedia Commons (Poule Barbue d’Uccle.jpg), alt atribuye la fotografía a Abrahami; el pie enlaza la página original de Commons y declara CC BY-SA 4.0, fotografía sin modificaciones y verificación de metadatos 2026-12-20. El checklist del lote confirma autoría, licencia y página original; documenta HTTP 429 para los bytes originales, pero señala que la licencia sí quedó verificada en la página/metadatos. JSON-LD también incluye la URL de la imagen.
- **Fuentes visibles:**
  - [Belgian Bearded D’uccle Bantam Chicken, The Livestock Conservancy](https://livestockconservancy.org/belgian-bearded-duccle-bantam/) — origen, estándar, puesta, comportamiento y manejo de la raza.
  - [Breed Standards, British Belgian Bantam Club](http://www.britishbelgianbantamclub.org/breed-standards.html) — estándares, pesos orientativos y temperamento.
  - [Belgian, The Poultry Club of Great Britain](https://www.poultryclub.org/breeds/chickens/true-bantam/belgian/) — características de la raza y plumaje.
  - [Backyard Poultry: Welcome to the Club, Purdue Extension](https://extension.purdue.edu/county/spencer/_docs/swinhc/mosiman_backyard-poultry.pdf) — incubación y manejo general de aves de corral.
  - [Poultry Health and Care, Penn State Extension](https://extension.psu.edu/animals-and-livestock/poultry/health-and-care) — salud, cuidado e higiene avícola.
  - [Poule Barbue d’Uccle, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Poule_Barbue_d%27Uccle.jpg) — registro de imagen, autoría y licencia; fotografía de Abrahami, CC BY-SA 4.0.
- **Enlaces entrantes detectados:**
  - /razas.html | Barbuda de Uccle | PR #847
- **Enlaces salientes editoriales:**
  - /razas/barbuda-de-uccle.html → /index.html | Inicio | PR #847 (navegación interna del cuerpo).
  - /razas/barbuda-de-uccle.html → /razas.html | Directorio de razas | PR #847 (navegación interna del cuerpo).
  - /razas/barbuda-de-uccle.html → /razas.html | Razas | PR #847 (miga de pan).
  - /razas/barbuda-de-uccle.html → /razas.html | Volver al directorio de razas | PR #847 (enlace al cierre del contenido).

#### `/razas/cayuga.html` — Pato Cayuga: datos y fuentes comparadas

- **Título:** Pato Cayuga: datos y fuentes comparadas — único dentro de las 47 fichas.
- **Metadescripción:** Las fuentes consultadas dan referencias distintas para Cayuga; la ficha conserva su contexto en vez de prometer una producción única. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/cayuga.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Pato Cayuga: datos y fuentes comparadas
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye la fotografía de Gzen92, Canard (Cayuga duck).jpg, desde upload.wikimedia.org, texto alternativo, enlace a la página original de Commons y atribución; declara CC BY-SA 4.0, fotografía sin modificaciones, lugar y fecha de verificación de metadatos (2026-12-20). El checklist del PR confirma autoría, licencia CC BY-SA 4.0 y página original de Commons; registra HTTP 429 para los bytes originales. La evidencia documenta licencia y atribución, sin afirmar que se verificara la descarga de bytes en esa comprobación.
- **Fuentes visibles:**
  - [Cayuga Duck, The Livestock Conservancy](https://livestockconservancy.org/cayuga-duck/) — origen, estándar, puesta y manejo de la raza.
  - [Cayuga Ducks, Oklahoma State University](https://breeds.okstate.edu/poultry/ducks/cayuga-ducks) — origen, reconocimiento, estándar, puesta y aptitudes.
  - [Selecting Ducks, University of Kentucky Cooperative Extension Service](https://publications.mgcafe.uky.edu/sites/publications.ca.uky.edu/files/ASC198_0.pdf) — selección, pesos, incubación y manejo de patos.
  - [Compare Duck Breeds, Metzer Farms](https://www.metzerfarms.com/compare-duck-breeds.html) — comparación comercial de razas, cifras de puesta y tamaño de huevo.
  - [Canard (Cayuga duck), Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Canard_%28Cayuga_duck%29.jpg) — fotografía y registro de derechos de imagen.
- **Enlaces entrantes detectados:**
  - /razas.html | Cayuga | PR #847
- **Enlaces salientes editoriales:**
  - /razas/cayuga.html → /index.html | “Inicio” (miga de pan dentro del contenido; PR #847)
  - /razas/cayuga.html → /razas.html | “Razas” (miga de pan; PR #847)
  - /razas/cayuga.html → /razas.html | “Volver al directorio de razas” (PR #847)
- **Observaciones editoriales específicas:**
  - El checklist indica que el lote está preparado para revisión y no fusionado; la fusión/publicación sigue pendiente.
  - El enlace a Metzer Farms es una fuente comercial citada en el cuerpo, no un enlace interno recomendado.
  - La ficha declara explícitamente que Juan es creador de contenido educativo, no veterinario ni avicultor; conservar esa caracterización.

#### `/razas/corredor-indio.html` — Pato Corredor Indio: historia y referencias

- **Título:** Pato Corredor Indio: historia y referencias — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre el Corredor Indio y sus rasgos; interpreta las cifras de puesta según la línea y el sistema descritos. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/corredor-indio.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Pato Corredor Indio: historia y referencias
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen [https://upload.wikimedia.org/wikipedia/commons/a/a2/Indian_runner_ducks.JPG](https://upload.wikimedia.org/wikipedia/commons/a/a2/Indian_runner_ducks.JPG), atribución visible «Alan Rockefeller; Indian_runner_ducks.JPG», enlace a la página original de Wikimedia Commons y declaración CC BY-SA 4.0; se indica fotografía de 2015, original verificado y sin modificaciones (verificación de metadatos: 2026-12-20). Checklist, ficha 41: confirma autoría/licencia y que se enlaza el original verificado de Commons; el adjunto del ZIP no coincide byte a byte y fue descartado. Evidencia documental de licencia/atribución presente; no se infiere otra licencia.
- **Fuentes visibles:**
  - [Indian Runner Duck Standards 2008, Indian Runner Duck Club](https://runnerduck.net/standards.php) — origen, historia, estándar, peso y aptitud de la raza.
  - [Colour of Runner Duck Eggs, Indian Runner Duck Club](https://runnerduck.net/egg-colours.php) — color de cáscara y referencias históricas de los huevos.
  - [Wayne County Poultry Resource Book, Wayne County Ohio 4-H, versión 1.0, marzo de 2020](https://wayne.osu.edu/sites/wayne/files/imce/Poultry_Book_Final_1_2020.pdf) — puesta, incubación, comportamiento y aptitud.
  - [Providing shelter and outdoor space for ducks and geese, RSPCA](https://www.rspca.org.uk/adviceandwelfare/farm/farmanimals/ducksandgeese/outdoorenvironment) — alojamiento, espacio exterior, agua y bienestar.
  - [Indian runner ducks, fotografía de Alan Rockefeller, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Indian_runner_ducks.JPG) — atribución y registro de licencia de la fotografía.
- **Enlaces entrantes detectados:**
  - /razas.html | Corredor Indio | PR #847
- **Enlaces salientes editoriales:**
  - /razas/corredor-indio.html → /index.html | Inicio | PR #847
  - /razas/corredor-indio.html → /razas.html | Directorio de razas | PR #847
  - /razas/corredor-indio.html → /razas.html | Razas | PR #847
  - /razas/corredor-indio.html → /razas.html | Volver al directorio de razas | PR #847
- **Observaciones editoriales específicas:**
  - El aviso educativo identifica a Juan como creador de contenido educativo, no veterinario ni avicultor; conserva la advertencia de consultar a un veterinario.
  - No se recomienda enlazar páginas de gallinas ponedoras, engorde o codornices: los destinos MAIN disponibles se refieren a otras especies y no son pertinentes para esta ficha de pato.

#### `/razas/dong-tao.html` — Dong Tao: estudios y rasgos de la gallina vietnamita

- **Título:** Dong Tao: estudios y rasgos de la gallina vietnamita — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes académicas sobre Dong Tao con contexto de población y sistema; sus resultados no describen automáticamente cualquier crianza. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/dong-tao.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Dong Tao: estudios y rasgos de la gallina vietnamita
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye la imagen [https://upload.wikimedia.org/wikipedia/commons/b/b3/Pouletdong.jpg](https://upload.wikimedia.org/wikipedia/commons/b/b3/Pouletdong.jpg), alt ‘Gallo Dong Tao de Vietnam, fotografía de Computer0001’ y atribución a Computer0001, Pouletdong.jpg, enlace a la página original de Commons y licencia CC BY-SA 4.0; declara que no se modificó y fecha de verificación 2026-12-20. La checklist de integración, fila 39, confirma imagen usada, autoría/licencia CC BY-SA 4.0 y respuesta HTTP 200 de la página original. Evidencia documentada en HTML y checklist; no se hizo búsqueda externa.
- **Fuentes visibles:**
  - [[1] Productive Performance and Egg and Meat Quality of Two Indigenous Poultry Breeds in Vietnam, Ho and Dong Tao, Fed on Commercial Feed](https://pmc.ncbi.nlm.nih.gov/articles/PMC7143232/) — tema: rendimiento productivo y calidad de huevos y carne.
  - [[2] Monograph on Indigenous Chicken Breeds/Ecotypes in Vietnam](https://cgspace.cgiar.org/server/api/core/bitstreams/d86bc07d-86f7-4445-8ea9-112f11f3b19e/content) — tema: razas/ecotipos avícolas vietnamitas, conservación, distribución, pesos y puesta.
  - [[3] Impact of Farming Models on the Reproductive Performance and Egg Quality of Vietnamese Local Chicken Breeds: Ho and Dong Tao](https://eng.vjas.vn/index.php/vjas/article/view/111) — tema: modelos de crianza, rendimiento reproductivo y calidad de huevos.
  - [[4] File:Pouletdong.jpg, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pouletdong.jpg) — tema: imagen de la ficha y registro de autoría/licencia.
- **Enlaces entrantes detectados:**
  - /razas.html | Dong Tao | PR #847
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.

#### `/razas/euskal-antzara.html` — Euskal Antzara: fuentes y estándar

- **Título:** Euskal Antzara: fuentes y estándar — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes oficiales y de estándar de Euskal Antzara; no se incorpora imagen hasta documentar derechos de uso y correspondencia. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/euskal-antzara.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Euskal Antzara: fuentes y estándar
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. HTML, nota de imagen: «No se incorpora. El MAPA muestra fotografías de la raza, pero no publica una licencia de reutilización comercial en la ficha consultada. La imagen de Commons revisada con licencia CC BY-SA 3.0 representa una oca feroesa, no Euskal Antzara, así que no es una sustitución válida»; la nota remite a fuentes 1 y 7. Checklist, fila 46: «Sin imagen: la fuente del borrador no concede derechos de reutilización verificables para una fotografía inequívoca; no se incorpora». Es una ausencia de imagen declarada expresamente, no una imagen presente con licencia incompleta ni una imagen sin declaración.
- **Fuentes visibles:**
  - [MAPA, información sobre la raza Euskal Antzara](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/euskal-antzara) — ficha de raza, clasificación y distribución geográfica
  - [Gobierno Vasco, Orden de 9 de diciembre de 2003 y reglamentación específica de Euskal Antzara](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/catalogo/raza-autoctona-en-peligro-de-extincion/aviar/euskal-antzara/documentacion/euskal-antzara_-orden-9-diciembre-2003.pdf) — reglamentación y estándar racial
  - [Euskal Antzara, estándar racial difundido por FESACOCUR](https://fesacocur.es/wp-content/uploads/2025/09/EUSKAL-ANTZARA_estandar_ok.pdf) — estándar y origen racial
  - [RFEAGAS, ficha de Euskal Antzara](https://rfeagas.es/razas/avicultura/euskal-antzara/) — ficha de raza y estado de amenaza
  - [FAO, Goose Production Systems](https://www.fao.org/4/y4359e/y4359e02.htm) — manejo general, pastoreo y alimentación de ocas
  - [FAO, Incubation](https://www.fao.org/4/y4359e/y4359e0a.htm) — incubación general de huevos de oca
  - [Wikimedia Commons, Image-Porkeri 001: ganso feroés, autor Erik Christensen, CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Image-Porkeri_001.jpg) — referencia revisada para imagen; representa oca feroesa, no Euskal Antzara
- **Enlaces entrantes detectados:**
  - /razas.html | Euskal Antzara | PR #847
- **Enlaces salientes editoriales:**
  - /razas/euskal-antzara.html → /index.html | Inicio | PR #847 (enlace de la ruta/breadcrumb dentro de main)
  - /razas/euskal-antzara.html → /razas.html | Razas | PR #847 (enlace de la ruta/breadcrumb dentro de main)
  - /razas/euskal-antzara.html → /razas.html | Volver al directorio de razas | PR #847
- **Observaciones editoriales específicas:**
  - El HTML no incorpora fotografía. La ficha consultada del MAPA no acredita licencia de reutilización comercial; la imagen de Commons citada es de una oca feroesa y no representa la raza auditada. No atribuir licencia a una imagen de Euskal Antzara.
  - La ficha declara que no se verificó una cifra de huevos por año ni una temporada de puesta específica; presenta el mínimo de 160 g como umbral del estándar, no como promedio.
  - No se detectan enlaces comerciales en el chrome global de esta ficha; el checklist común también indica que las páginas nuevas no incluyen tienda, afiliados, ebooks, precios ni llamadas a compra.

#### `/razas/gall-d-indies-menorqui.html` — Gall d’Indies Menorquí: ficha de la población

- **Título:** Gall d’Indies Menorquí: ficha de la población — único dentro de las 47 fichas.
- **Metadescripción:** Lo que documenta la guía sobre Gall d’Indies Menorquí, diferenciándolo de otras poblaciones de pavo nombradas en la misma obra. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/gall-d-indies-menorqui.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Gall d’Indies Menorquí: ficha de la población
- **H2:** Origen e historia; Estándar y aspecto; Puesta y finalidad reproductiva; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara «no se incorpora» y dice que no se verificó una fotografía inequívoca del Gall d’Indies Menorquí con licencia que autorice reutilización comercial. La nota indica que la guía consultada acredita fotografías de la entrada a Jaume Falconer, pero no especifica licencia de reutilización; el checklist del PR confirma «Sin imagen» por falta de derechos de reutilización verificables. No se declara ni se acredita una imagen utilizada.
- **Fuentes visibles:**
  - [Ministerio de Agricultura, Pesca y Alimentación](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/1.1-guia-de-campo-de-las-razas-autoctonas-espanolas..pdf) — Guía de campo de las razas autóctonas españolas, apartado «Gall d’Indies Menorquí», pp. 688–689; población, antecedentes, rasgos y usos.
  - [USDA Animal and Plant Health Inspection Service](https://www.aphis.usda.gov/livestock-poultry-disease/avian/defend-the-flock/biosecurity-basics) — recomendaciones generales de bioseguridad para lotes avícolas.
- **Enlaces entrantes detectados:**
  - /razas.html | Gall d’Indies Menorquí | PR #847
- **Enlaces salientes editoriales:**
  - /razas/gall-d-indies-menorqui.html | Volver al directorio de razas | PR #847 → /razas.html | PR #847

#### `/razas/janze.html` — Janzé: historia y referencias de la raza

- **Título:** Janzé: historia y referencias de la raza — único dentro de las 47 fichas.
- **Metadescripción:** Ficha de Janzé con fuentes locales y técnicas, separando la historia de la raza de datos de líneas concretas. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/janze.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Janzé: historia y referencias de la raza
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra la imagen [https://upload.wikimedia.org/wikipedia/commons/2/22/Coq_de_Janz%C3%A9-5.jpg](https://upload.wikimedia.org/wikipedia/commons/2/22/Coq_de_Janz%C3%A9-5.jpg), alt «Gallo Janzé fotografiado en el Ecomuseo del País de Rennes» y pie con autor Trizek, título de archivo, enlace a la página original de Commons, licencia CC BY-SA 4.0, declaración de imagen sin modificaciones y fecha de verificación de metadatos 2026-12-20. El checklist confirma uso y verificación en la página original; documenta HTTP 429 para los bytes de Wikimedia, sin invalidar esa evidencia de licencia.
- **Fuentes visibles:**
  - [Ecomuseo del País de Rennes, la gallina negra de Janzé](https://www.ecomusee-rennes-metropole.fr/la-poule-noire-de-janze/) — origen, historia, recuperación y características locales de la raza.
  - [Poules de France, ficha La Janzé, edición de mayo de 2011](https://www.poules-racesdefrance.fr/wp-content/uploads/2017/03/30_JANZE.pdf) — estándar, aspecto, masas, puesta y aptitudes/manejo descritos en la ficha.
  - [Elsanor, datos de producción y descripción de la línea Janzé, temporadas S2026 y R2027](https://elsanor.com/production/race/poule-janze) — resultados de puesta y características de esa línea concreta.
  - [Poules de France, presentación de la colección y sus criterios pedagógicos](https://www.poules-racesdefrance.fr/) — presentación de la colección y criterios pedagógicos.
  - [Wikimedia Commons, Coq de Janzé-5.jpg, autor Trizek, CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Coq_de_Janz%C3%A9-5.jpg) — autoría/licencia y procedencia de la fotografía.
- **Enlaces entrantes detectados:**
  - /razas.html | «Janzé» | PR #847
- **Enlaces salientes editoriales:**
  - /blog/gallinas-ponedoras.html | «Guía de gallinas ponedoras» | MAIN
- **Observaciones editoriales específicas:**
  - La fuente visible 4 (presentación de la colección y criterios pedagógicos) está listada, pero no aparece citada con marcador [4] en el cuerpo.
  - El checklist documenta una respuesta HTTP 429 al solicitar los bytes de Wikimedia para la imagen; la página original de Commons sí permitió verificar autoría y licencia, y el HTML conserva la atribución.
  - El aviso educativo identifica a Juan como creador de contenido educativo y especifica que no es veterinario ni avicultor; no debe presentarse como profesional de esas áreas.

#### `/razas/khaki-campbell.html` — Pato Khaki Campbell: ficha y referencias

- **Título:** Pato Khaki Campbell: ficha y referencias — único dentro de las 47 fichas.
- **Metadescripción:** Consulta las fuentes sobre Khaki Campbell y el contexto de sus datos descriptivos y productivos. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/khaki-campbell.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Pato Khaki Campbell: ficha y referencias
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML contiene la imagen [https://upload.wikimedia.org/wikipedia/commons/c/ca/Khaki_Campbell_Duck.jpg](https://upload.wikimedia.org/wikipedia/commons/c/ca/Khaki_Campbell_Duck.jpg), con alt «Pato Khaki Campbell fotografiado en Occombe Farm, Devon». El pie atribuye la foto a Partonez, la identifica como «Khaki Campbell Duck.jpg», enlaza la página original de Wikimedia Commons y declara CC BY-SA 4.0 mediante enlace a la licencia; declara que fue tomada en Occombe Farm (Devon, Inglaterra), sin modificaciones, con verificación de metadatos el 2026-12-20. El checklist del PR confirma Partonez, CC BY-SA 4.0 y HTTP original 200.
- **Fuentes visibles:**
  - [The Livestock Conservancy](https://livestockconservancy.org/khaki-campbell-duck/) — historia, aspecto, pesos descriptivos, puesta y adaptación climática.
  - [Oklahoma State University, Department of Animal and Food Sciences](https://breeds.okstate.edu/poultry/ducks/khaki-campbell-ducks) — puesta, peso del huevo, peso adulto, plumaje, comportamiento y uso del agua.
  - [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Khaki_Campbell_Duck.jpg) — identidad de la fotografía, autoría y licencia.
  - [University of Minnesota Extension](https://extension.umn.edu/agriculture/animals-and-livestock/poultry/avian-influenza-basics-for-noncommercial-poultry-flock-owners) — bioseguridad, aislamiento de aves y riesgos asociados a aves acuáticas.
- **Enlaces entrantes detectados:**
  - /razas.html | Khaki Campbell | PR #847
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.

#### `/razas/oca-empordanesa.html` — Oca Empordanesa: programa y referencias

- **Título:** Oca Empordanesa: programa y referencias — único dentro de las 47 fichas.
- **Metadescripción:** Consulta las fuentes oficiales y el programa de cría de la Oca Empordanesa; los datos se atribuyen a su periodo y fuente. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/oca-empordanesa.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Oca Empordanesa: programa y referencias
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. HTML, nota de imagen: «No se incorpora. La ficha oficial del MAPA muestra fotografías de la raza y atribuye una de ellas a Jaume Berenguer i Boix, pero no indica una licencia que autorice la reutilización comercial. En la búsqueda de imágenes no se localizó una fotografía inequívoca con licencia comercial verificable.» El checklist del PR confirma: «Sin imagen: la fuente del borrador no concede derechos de reutilización verificables para una fotografía inequívoca; no se incorpora.» No se atribuye licencia a ninguna imagen.
- **Fuentes visibles:**
  - [MAPA](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/oca-empordanesa) — denominación, estatus e imágenes de la ficha.
  - [Jaume Berenguer i Boix](https://www.mapa.gob.es/es/dam/jcr:98f23267-628f-450d-a15a-540e67478933/programacriaocaempordanesa.2026-04-14-10-01-19.pdf) — historia, descripción general, controles productivos, época reproductiva y conservación; 25 de octubre de 2025.
  - [MAPA](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/oca-empordanesa/datos_morfologicos) — patrón, colores y pesos.
  - [MAPA](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/oca-empordanesa/datos_productivos) — edad de primera puesta, puesta anual, peso del huevo y duración productiva.
  - [MAPA](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/bioseguridad-buenas-practicas/aves_bioseguridad) — medidas frente a influenza aviar, limpieza, protección del agua y separación de aves acuáticas.
- **Enlaces entrantes detectados:**
  - razas.html | Oca Empordanesa | PR #847
- **Enlaces salientes editoriales:**
  - /razas.html | «Volver al directorio de razas» | PR #847 (enlace del cuerpo al directorio; navegacional, no una guía editorial).
- **Observaciones editoriales específicas:**
  - El contexto de enlaces incluye navegación del documento completo. Los enlaces de Inicio/directorio/«Razas» que pertenecen a cabecera o breadcrumb no se cuentan como enlaces editoriales salientes; el enlace al directorio al final del cuerpo sí se consigna aparte.
  - La nota y el checklist documentan que no se incorpora imagen por falta de licencia comercial verificable para una fotografía inequívoca; esto es ausencia declarada, no una imagen presente sin licencia.
  - El checklist advierte que la presencia de fuentes visibles no equivale a auditoría independiente de cada afirmación ni a certificación de toda la ficha.

#### `/razas/pato-moscovita.html` — Pato Moscovita o de Berbería: ficha

- **Título:** Pato Moscovita o de Berbería: ficha — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre el pato Moscovita, con cifras y descripciones presentadas según las poblaciones y sistemas citados. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pato-moscovita.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Pato Moscovita o de Berbería: ficha
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen [https://upload.wikimedia.org/wikipedia/commons/7/7e/MuscovyDuck.jpg](https://upload.wikimedia.org/wikipedia/commons/7/7e/MuscovyDuck.jpg); atribuye a Gerard Hogervorst (Gmhogervorst), identifica MuscovyDuck.jpg, enlaza la página original de Wikimedia Commons y declara CC BY-SA 3.0; añade que Commons también declara GFDL 1.2 o posterior, que no se modificó la imagen y que los metadatos se verificaron el 2026-12-20. Checklist del lote, ficha 43: confirma autoría/licencia, HTTP original 200 y coincidencia exacta del JPG adjunto con el original (SHA-1 1faa13ac9f2620b21a8c54bd14b0d700178fef9b).
- **Fuentes visibles:**
  - [Encyclopaedia Britannica: Muscovy duck](https://www.britannica.com/animal/Muscovy-duck) — taxonomía, origen e historia; aspecto (refs. 1–2).
  - [University of Kentucky Cooperative Extension: Selecting Ducks, ASC-198](https://publications.mgcafe.uky.edu/sites/publications.ca.uky.edu/files/ASC198_0.pdf) — características, pesos de referencia, puesta, incubación y aptitud/manejo (ref. 2).
  - [FAO, International Network for Family Poultry Development: Muscovy ducks in rural Assam, India](https://www.fao.org/3/aq608e/aq608e.pdf) — observaciones de campo sobre pesos, puesta, huevos y cría en Assam (ref. 3).
  - [Poultry Extension: Raising Meat Ducks in Small and Backyard Flocks](https://poultry.extension.org/articles/poultry-management/raising-meat-ducks-in-small-and-backyard-flocks/) — alojamiento, espacio, agua, manejo e higiene de patos (ref. 4).
  - [Wikimedia Commons: MuscovyDuck.jpg, información del archivo y licencia](https://commons.wikimedia.org/wiki/File:MuscovyDuck.jpg) — registro de archivo/licencia y evidencia de imagen (ref. 5).
- **Enlaces entrantes detectados:**
  - /razas.html | Pato Moscovita o de Berbería | PR #847
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.

#### `/razas/pato-pekin.html` — Pato Pekín: ficha de la raza doméstica

- **Título:** Pato Pekín: ficha de la raza doméstica — único dentro de las 47 fichas.
- **Metadescripción:** Revisa la historia, características y fuentes del Pato Pekín, diferenciando referencias de producción y estándares. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pato-pekin.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Pato Pekín: ficha de la raza doméstica
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra <img src="[https://upload.wikimedia.org/wikipedia/commons/7/77/Pekin_Ducks_cropped.jpg">](https://upload.wikimedia.org/wikipedia/commons/7/77/Pekin_Ducks_cropped.jpg">) y alt que identifica patos Pekín blancos y la foto de Katie Chodil, recortada y ligeramente girada por Iridescent. El pie nombra Pekin Ducks cropped.jpg, enlaza la página original de Commons y la licencia CC BY 2.0, declara la modificación realizada en Commons y que la ficha conserva esa versión sin cambios; indica verificación de metadatos el 2026-12-20. El checklist del PR #847 confirma autoría, recorte/giro, CC BY 2.0 y HTTP original 200.
- **Fuentes visibles:**
  - [1. Selecting a Duck Breed for Small or Backyard Poultry Flocks, University of Kentucky Extension](https://poultry.extension.org/articles/getting-started-with-small-and-backyard-poultry/selecting-birds-to-get-for-a-small-or-backyard-poultry-flock/selecting-a-duck-breed-for-small-or-backyard-poultry-flocks/) — selección de raza, producción de carne y huevos, crecimiento e incubación.
  - [2. Pekin, Open Poultry Standards; síntesis de puntos del British Poultry Standards](https://www.openpoultrystandards.com/duck-breeds/pekin) — historia, estándar británico, aspecto, peso de exposición y huevos.
  - [3. Centennial Review: History and Husbandry Recommendations for Raising Pekin Ducks in Research or Commercial Production, Poultry Science, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8261006/) — historia y producción comercial/investigación del Pekín.
  - [4. Raising Meat Ducks in Small and Backyard Flocks, University of Kentucky Extension](https://poultry.extension.org/articles/poultry-management/raising-meat-ducks-in-small-and-backyard-flocks/) — manejo de patos de carne, alojamiento, agua, higiene y normativa local.
  - [5. Pekin Ducks cropped.jpg, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Pekin_Ducks_cropped.jpg) — imagen; autoría y licencia CC BY 2.0 declaradas.
- **Enlaces entrantes detectados:**
  - /razas.html | Pato Pekín | PR #847
- **Enlaces salientes editoriales:**
  - /index.html | Inicio | PR #847
  - /razas.html | Razas | PR #847
  - /razas.html | Volver al directorio de razas | PR #847

#### `/razas/pavo-mallorquin.html` — Pavo mallorquín: nombres y fuentes

- **Título:** Pavo mallorquín: nombres y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes de Baleares sobre el pavo mallorquín y las denominaciones afines; se distingue de la población menorquina. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pavo-mallorquin.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization`.
- **H1:** Pavo mallorquín: nombres y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye una imagen de Andreu Adrover con nombre del archivo, enlace a la página original de Commons, atribución y licencia CC BY-SA 3.0; indica que no fue modificada. El checklist confirma que la página original se obtuvo correctamente y confirmó autoría/licencia, aunque API y descarga directa de bytes dieron HTTP 429. No es una imagen sin licencia verificable.
- **Fuentes visibles:**
  - [Pavo mallorquín — Orígenes, Govern de les Illes Balears](https://www.caib.es/sites/racesautoctones/es/pavo_mallorquin_-_origenes-4060) — origen e historia y denominaciones
  - [Pavo mallorquín — Datos generales, Govern de les Illes Balears](https://www.caib.es/sites/racesautoctones/es/pavo_mallorquin_-_datos_generales-4062) — puesta, aptitud, conservación y manejo
  - [Mallorquín — estándar de raza, FESACOCUR](https://fesacocur.es/mallorquin/) — estándar, aspecto y datos publicados de peso/puesta
  - [RRAA1107 — Gall d’Indi de Menorca, IRFAP](https://www.irfap.org/es/rraa1107-gall-dindi-de-menorca/) — población menorquina diferenciada
  - [Guía de campo de las razas autóctonas españolas, MAPA/SERGA](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/1.1-guia-de-campo-de-las-razas-autoctonas-espanolas..pdf) — denominaciones de razas, incluida la mallorquina y otras poblaciones
  - [Indiot mallorquí.JPG, Andreu Adrover, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Indiot_mallorqu%C3%AD.JPG) — fotografía y atribución/licencia de imagen
- **Enlaces entrantes detectados:**
  - /razas.html | Pavo mallorquín | PR #847
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.
- **Observaciones editoriales específicas:**
  - El contexto de documento completo registra enlaces internos a Inicio y al directorio de razas, pero son navegación/migas de pan/retorno, no enlaces editoriales contextuales; por eso no se cuentan como enlaces editoriales salientes. No hay enlaces editoriales internos salientes del cuerpo según el contexto.
  - El aviso educativo identifica a Juan como creador de contenido educativo, no veterinario ni avicultor, y aclara que el texto no sustituye asesoramiento veterinario.
  - La verificación de licencia de la imagen está documentada por la página original de Commons y el checklist; el HTTP 429 corresponde a API/bytes, no a ausencia de atribución o licencia.

#### `/razas/pavo-oscense.html` — Pavo Oscense: patrón y fuentes consultadas

- **Título:** Pavo Oscense: patrón y fuentes consultadas — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes del Pavo Oscense y límites de los datos publicados, incluida la variación entre referencias citadas. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pavo-oscense.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Pavo Oscense: patrón y fuentes consultadas
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Sin imagen; la ficha declara que no se incorporó por no contar con una imagen inequívoca con licencia reutilizable verificable. El HTML declara: «No se incorpora. La página de la asociación muestra ejemplares de la raza y acredita algunas fotografías a sus autores, pero no declara una licencia que autorice la reutilización comercial.» El checklist del PR confirma que la ficha 48 queda sin imagen porque no hay derechos de reutilización verificables para una fotografía inequívoca. No hay imagen ni atribución/licencia de imagen incorporada en la ficha; no se infiere licencia.
- **Fuentes visibles:**
  - [Guía de campo de las razas autóctonas españolas](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/1.1-guia-de-campo-de-las-razas-autoctonas-espanolas..pdf) — Tema: guía de razas autóctonas; se cita para distinguir denominaciones de pavos (Pavo Oscense, Gall d’Indies Menorquí e Indiot Mallorquí).
  - [Patrón racial del Pavo Oscense](https://www.gallinadelsobrarbe.es/documentacion/PROTOTIPO_PAVO_OSCENSE_version_definitiva.pdf) — Tema: estándar racial, aspecto, peso, huevo, carácter y aptitudes; citado en el cuerpo.
  - [Pavo Oscense, Asociación de Criadores de Gallina del Sobrarbe](https://www.gallinadelsobrarbe.es/pavo_oscense.html) — Tema: historia y crianza, puesta y aptitud maternal, peso del huevo; citado en el cuerpo.
  - [Small-Flock Turkey Production, Penn State Extension](https://extension.psu.edu/small-flock-turkey-production) — Tema: referencia general para pavos sobre incubación y manejo, alojamiento, ventilación y crianza inicial; citada en el cuerpo.
  - [Catálogo oficial de razas, MAPA](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas) — Tema: catálogo oficial de razas. Aparece en la lista de fuentes, sin llamada [5] visible en el cuerpo.
- **Enlaces entrantes detectados:**
  - /razas.html | Pavo Oscense | PR #847
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.
- **Observaciones editoriales específicas:**
  - El JSON-LD es JSON sintácticamente válido y usa el tipo Article.
  - La fuente 5 (Catálogo oficial de razas, MAPA) figura en la lista, pero no tiene llamada [5] visible en el cuerpo.
  - No se detectan enlaces comerciales en el HTML de esta página; el checklist también indica que las nuevas fichas no incluyen tienda, afiliados, ebooks ni llamadas a compra.
  - El contexto registra como salientes solo enlaces a Inicio/directorio de razas, pero en el HTML son navegación, migas/ruta y retorno al directorio, no enlaces editoriales del cuerpo; por eso se excluyen de outgoing_editorial_links.

#### `/razas/rouen.html` — Pato Rouen: estándar y fuentes

- **Título:** Pato Rouen: estándar y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Ficha del Rouen que distingue los pesos de estándar y las referencias de manejo citadas por las fuentes. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/rouen.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Pato Rouen: estándar y fuentes
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML muestra [https://upload.wikimedia.org/wikipedia/commons/9/9f/Rouen_duck.jpg](https://upload.wikimedia.org/wikipedia/commons/9/9f/Rouen_duck.jpg), alt «Pato Rouen» y atribuye «valtercirillo; Rouen duck.jpg»; enlaza la página original de Commons y CC0 1.0, declara que no hubo modificaciones y registra verificación de metadatos el 2026-12-20. El checklist del lote confirma autor, archivo y CC0 1.0, y registra HTTP 429 para los bytes originales; señala que la licencia se verificó en la página original. La atribución se conserva como buena práctica según el HTML.
- **Fuentes visibles:**
  - [Rouen – Non-Industrial Duck, The Livestock Conservancy](https://livestockconservancy.org/rouen-duck/) — Historia, tipo no industrial, pesos, puesta, carácter, aptitud y manejo.
  - [Rouen, Open Poultry Standards: transcripción del estándar británico](https://www.openpoultrystandards.com/duck-breeds/rouen) — Estándar, aspecto, pesos normativos e incubación.
  - [Raising Meat Ducks in Small and Backyard Flocks, Poultry Extension](https://poultry.extension.org/articles/poultry-management/raising-meat-ducks-in-small-and-backyard-flocks/) — Cría de patos de carne, manejo, agua y eficiencia cárnica.
  - [Care of Ducks, University of Wisconsin–Madison Extension](https://livestock.extension.wisc.edu/articles/care-of-ducks/) — Alojamiento y cuidados generales de patos.
  - [File:Rouen duck.jpg, Wikimedia Commons: autor y licencia CC0 1.0](https://commons.wikimedia.org/wiki/File:Rouen_duck.jpg) — Autoría y licencia de la imagen.
- **Enlaces entrantes detectados:**
  - /razas.html | Rouen | PR #847
- **Enlaces salientes editoriales:**
  - Ninguno registrado en el contexto de página.
- **Observaciones editoriales específicas:**
  - El cuerpo no tiene enlaces editoriales contextuales salientes a páginas elegibles; los enlaces internos identificados en el contexto son navegación hacia Inicio/directorio, y las referencias del texto apuntan a fuentes externas o notas de fuente.
  - La lista de fuentes visible usa los identificadores fuente-1, fuente-2, fuente-3, fuente-4 y fuente-6; no aparece fuente-5.
  - La revisión del lote figura como preparada pero no fusionada; el checklist deja pendiente la revisión y fusión.

#### `/razas/sulmtaler.html` — Sulmtaler: historia y datos de referencia

- **Título:** Sulmtaler: historia y datos de referencia — único dentro de las 47 fichas.
- **Metadescripción:** Referencias para conocer la Sulmtaler y distinguir los datos de estándar de los resultados observados. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/sulmtaler.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`.
- **H1:** Sulmtaler: historia y datos de referencia
- **H2:** Origen e historia; Estándar y aspecto; Puesta; Carácter y aptitud; Clima y manejo para pequeños criadores; Ventajas e inconvenientes; Fuentes visibles del borrador; Lecturas relacionadas
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. El HTML incluye la imagen [https://upload.wikimedia.org/wikipedia/commons/9/91/Sulmtaler.png](https://upload.wikimedia.org/wikipedia/commons/9/91/Sulmtaler.png) con alt «Ejemplar Sulmtaler». La leyenda atribuye la imagen a Krapfengut, enlaza la página original de Commons, declara licencia CC BY-SA 3.0 Alemania, indica «Imagen sin modificaciones» y fecha de verificación de metadatos 2026-12-20. La checklist del lote confirma autoría/licencia y página original verificadas para la ficha 38, y documenta HTTP 429 al solicitar los bytes originales. Evidencia disponible suficiente para marcar licencia y atribución documentadas; no se infiere ninguna otra licencia.
- **Fuentes visibles:**
  - [Ministerio Federal de Agricultura, Silvicultura, Clima y Protección Ambiental de Austria, Sulmtaler Huhn](https://www.bmluk.gv.at/themen/lebensmittel/trad-lebensmittel/Fleisch/gefluegelfleisch/sulmtaler_huhn.html) — Tema: historia, estándar, pesos, puesta, aptitud y manejo (citas [1]).
  - [Arche Austria y ÖKL, Seltene Nutztierrassen: Handbuch der Vielfalt, edición 2019](https://www.oebsz.at/fileadmin/user_upload/handbuch_seltene_nutztierrassen.pdf) — Tema: variedades reconocidas, estándar y aptitud (citas [2]).
  - [Slow Food Foundation, Sulmtaler Chicken](https://www.fondazioneslowfood.com/en/ark-of-taste-slow-food/sulmtaler-chicken/) — Tema: historia, peso y puesta, entre otros datos de la raza (citas [3]).
  - [Mississippi State University Extension, Incubation duration periods](https://extension.msstate.edu/agriculture/livestock/poultry/incubation-duration-periods) — Tema: duración de incubación habitual para huevos de gallina (cita [4]; dato de especie, no específico de Sulmtaler).
  - [Wikimedia Commons, File: Sulmtaler.png, autor Krapfengut; licencia CC BY-SA 3.0 Alemania](https://commons.wikimedia.org/wiki/File:Sulmtaler.png) — Tema: autoría y licencia de la imagen; fuente de atribución, no referencia de datos zootécnicos (cita [5]).
- **Enlaces entrantes detectados:**
  - /razas.html | Sulmtaler | PR #847
- **Enlaces salientes editoriales:**
  - /razas/sulmtaler.html → /blog/gallinas-ponedoras.html | ancla: «Guía de gallinas ponedoras» | PR #847 (bloque Lecturas relacionadas).

### PR #848: lote 4 (fichas 51–52) ([4])

#### `/razas/codorniz-china-pintada.html` — Codorniz china o pintada: especie y fuentes

- **Título:** Codorniz china o pintada: especie y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Fuentes sobre Synoicus chinensis, con una distinción explícita frente a la codorniz japonesa y sin atribuirle su producción. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/codorniz-china-pintada.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization (author)`, `Organization (publisher)`.
- **H1:** Codorniz china o pintada: especie y fuentes
- **H2:** Nombre y clasificación; Aspecto y tamaño descritos; Reproducción: datos de campo y de estudio; Comportamiento y ambiente; Qué no se debe inferir; Fuentes visibles
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: imagen presente en [https://upload.wikimedia.org/wikipedia/commons/0/01/Coturnix_chinensis_qtl1.jpg](https://upload.wikimedia.org/wikipedia/commons/0/01/Coturnix_chinensis_qtl1.jpg); alt: “Codorniz china o pintada fotografiada en Wilhelma, Stuttgart”. El pie atribuye la fotografía a Quartl, indica Wilhelma (Stuttgart), identifica el archivo Commons como Coturnix chinensis, declara CC BY-SA 3.0 y que no se modificó, y enlaza la ficha original y la licencia. El checklist del PR confirma Quartl, CC BY-SA 3.0 y que no hubo modificación local.
- **Fuentes visibles:**
  - [Integrated Taxonomic Information System (ITIS)](https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=176009) — registro TSN 176009: nombre válido Synoicus chinensis y estado de la combinación Coturnix chinensis.
  - [Animal Diversity Web](https://animaldiversity.org/accounts/Coturnix_chinensis/) — distribución, morfología, reproducción, conducta y alimentación.
  - [Nakamura, Y.; Nakane, Y.; Tsudzuki, M. (2018), “Developmental stages of the blue-breasted quail (Coturnix chinensis)”, Animal Science Journal 90(1): 35–48](https://pmc.ncbi.nlm.nih.gov/articles/PMC6587530/) — estudio experimental de condiciones y etapas de desarrollo embrionario.
  - [Wikimedia Commons, archivo de Quartl](https://commons.wikimedia.org/wiki/File:Coturnix_chinensis_qtl1.jpg) — archivo de imagen, descripción y licencia CC BY-SA 3.0.
  - [Creative Commons](https://creativecommons.org/licenses/by-sa/3.0/deed.es) — resumen de la licencia Atribución-CompartirIgual 3.0.
- **Enlaces entrantes detectados:**
  - /razas.html | Codorniz china o pintada ( Synoicus chinensis ) | PR #848
- **Enlaces salientes editoriales:**
  - /razas/codorniz-china-pintada.html → /blog/codornices-ponedoras-cuidados.html | ancla: “cuidados de codornices ponedoras” | destino MAIN; el vínculo desde la ficha depende de fusionar PR #848

#### `/razas/colin-de-virginia.html` — Colín de Virginia: especie y fuentes

- **Título:** Colín de Virginia: especie y fuentes — único dentro de las 47 fichas.
- **Metadescripción:** Ficha naturalista del colín de Virginia con fuentes de identificación y un aviso de que la situación legal depende de la consulta normativa vigente. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/colin-de-virginia.html` — único dentro de las 47 fichas.
- **JSON-LD:** 1 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `Organization (author)`, `Organization (publisher)`.
- **H1:** Colín de Virginia: especie y fuentes
- **H2:** Origen, clasificación y distribución; Identificación y tamaño; Reproducción silvestre, no producción de granja; Hábitat y cautelas de manejo; Legalidad: alcance limitado de las fuentes; Interés y límites de los datos; Fuentes visibles
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. Imagen presente en <img>: URL de Wikimedia Commons para Colinus_virginianus_Chincoteague.jpg; alt: “Colín de Virginia (Colinus virginianus) en Chincoteague, Virginia”. El figcaption atribuye la fotografía a Matt Tillett, enlaza la ficha de Commons y la licencia CC BY 2.0, y declara el ajuste de niveles de luz/color registrado por MPF y que la página no modificó la imagen. El checklist del PR confirma archivo original, atribución, licencia CC BY 2.0 y ausencia de modificación local.
- **Fuentes visibles:**
  - [Innes, Robin J. (2024), U.S. Department of Agriculture, Forest Service, Fire Effects Information System — biología y ecología](https://research.fs.usda.gov/feis/species-reviews/covi)
  - [Cornell Lab of Ornithology — hábitat, alimento, anidación y conducta](https://www.allaboutbirds.org/guide/Northern_Bobwhite/lifehistory)
  - [Mississippi State University Extension — ecología y manejo de hábitat silvestre (no pautas de alojamiento doméstico)](https://extension.msstate.edu/publications/ecology-management-the-northern-bobwhite)
  - [Sol, Daniel; Santos, David M.; Clavell, Jordi, documento técnico alojado por MITECO — inventario de especies introducidas en España](https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/especies_introducidas_tcm30-99900.pdf)
  - [Agencia Estatal Boletín Oficial del Estado — texto consolidado del Real Decreto 630/2013; el HTML advierte que la consolidación es informativa](https://www.boe.es/buscar/act.php?id=BOE-A-2013-8565)
  - [Wikimedia Commons, fotografía de Matt Tillett — archivo, historial y atribución de la imagen](https://commons.wikimedia.org/wiki/File:Colinus_virginianus_Chincoteague.jpg)
  - [Creative Commons — resumen de licencia CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.es)
- **Enlaces entrantes detectados:**
  - razas.html | Colín de Virginia (Colinus virginianus) | PR #848
- **Enlaces salientes editoriales:**
  - Ancla “Revisión del USDA Forest Service” | https://research.fs.usda.gov/feis/species-reviews/covi | biología y ecología; ref. [1].
  - Ancla “Cuenta de historia natural” | https://www.allaboutbirds.org/guide/Northern_Bobwhite/lifehistory | hábitat, alimentación, anidación y conducta; ref. [2].
  - Ancla “Publicación P2179” | https://extension.msstate.edu/publications/ecology-management-the-northern-bobwhite | ecología y manejo de hábitat silvestre; ref. [3].
  - Ancla “PDF del inventario” | https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/especies_introducidas_tcm30-99900.pdf | clasificación en inventario de especies introducidas; ref. [4].
  - Ancla “Real Decreto 630/2013, texto consolidado” | https://www.boe.es/buscar/act.php?id=BOE-A-2013-8565 | catálogo y cautelas legales; ref. [5].
  - Ancla “Ficha original, historial y atribución” (en la figura también “Ficha original, historial y atribución” y en fuentes “fotografía de Matt Tillett”) | https://commons.wikimedia.org/wiki/File:Colinus_virginianus_Chincoteague.jpg | origen e historial de imagen; ref. [6].
  - Ancla “Licencia” (en fuentes también “resumen de la licencia Atribución 2.0 Genérica (CC BY 2.0)”) | https://creativecommons.org/licenses/by/2.0/deed.es | términos de licencia de imagen; ref. [7].
- **Observaciones editoriales específicas:**
  - El JSON-LD es JSON sintácticamente válido y declara Article; author y publisher se tipan como Organization. No atribuir a Juan credenciales de avicultor o veterinario: mantenerlo como creador educativo; el HTML declara a Granja Rentable como autor del artículo estructurado.
  - El contexto de enlaces reporta enlaces de navegación en el documento; excluidos cabecera, navegación y pie, no se identifica enlace interno contextual en el cuerpo editorial. El enlace “Volver al directorio” es navegación y no se cuenta como enlace editorial.
  - La página y el checklist explicitan que la ausencia en el catálogo citado no acredita autorización legal y que los datos de poblaciones silvestres no son recomendaciones de producción o alojamiento en cautividad.

### PR #851: ficha Pedresa ([5])

#### `/razas/pedresa.html` — Gallina Pedresa: denominación y fuentes | Granja Rentable

- **Título:** Gallina Pedresa: denominación y fuentes | Granja Rentable — único dentro de las 47 fichas.
- **Metadescripción:** Qué documentan las fuentes sobre la gallina Pedresa, sus nombres y los límites de la información disponible. — única dentro de las 47 fichas.
- **Canonical:** `https://granjarentable.com/razas/pedresa.html` — único dentro de las 47 fichas.
- **JSON-LD:** 2 bloque(s), sintaxis válida; tipo(s) informado(s): `Article`, `BreadcrumbList`.
- **H1:** Gallina Pedresa
- **H2:** Ficha rápida; Qué significa «Cántabra»; Dos poblaciones descritas dentro de la Pedresa; Conclusión sobre el nombre; Fuentes
- **Imagen:** Licencia/atribución documentadas en HTML y checklist; disponibilidad HTTP/MIME no forma parte de esta clasificación. HTML: ../img/razas/pedresa.webp (1200 × 1600); la leyenda atribuye la foto a Rramas, enlaza CC BY-SA 4.0 ([https://creativecommons.org/licenses/by-sa/4.0/deed.en)](https://creativecommons.org/licenses/by-sa/4.0/deed.en%29) y Wikimedia Commons ([https://commons.wikimedia.org/wiki/File:Pedresa_clara.jpg)](https://commons.wikimedia.org/wiki/File:Pedresa_clara.jpg%29), y declara redimensionado/conversión a WebP. La resolución del PR confirma autor, licencia, derivado 1200 × 1600 y atribución visible. Evidencia documental del HTML y checklist; no se hizo verificación externa independiente.
- **Fuentes visibles:**
  - [Ministerio de Agricultura, Pesca y Alimentación](https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/gallina-pedresa) — nombre catalogal, otros nombres, clasificación, origen y distribución.
  - [Gobierno de Cantabria](https://boc.cantabria.es/boces/verAnuncioAction.do?idAnuBlob=320596) — Orden MED/49/2017: Libro Genealógico de la raza Pedresa y patrón aprobado para Cantabria.
  - [Instituto Canario de Investigaciones Agrarias](https://www.icia.es/icia/download/publicaciones/Gallina_Campera.pdf) — uso de «Pedresa Cántabra» como descriptor geográfico y sección propia sobre Pedresa.
  - [Universidad Complutense de Madrid y Gobierno de Cantabria](https://www.ucm.es/data/cont/docs/345-2016-12-07-Gallina_Pedresa.pdf) — estudio de dos poblaciones y diferencias morfológicas/genéticas en muestras referidas hasta 2011.
  - [Asociación Cántabra para la Conservación y Fomento de la Gallina Pedresa](http://www.pedresa.es/Patron_raza_Pedresa.pdf) — patrón de población ligera mediterránea defendida por la asociación.
  - [Asociación de Criadores de la Gallina Pedresa](https://asociaciondelagallinapedresa.blogspot.com/) — historia de recuperación y uso asociativo del nombre Pedresa.
  - [Ministerio de Agricultura, Pesca y Alimentación](https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/libro_razas_09052022_es.pdf) — catálogo oficial estatal, edición 2022, que incluye Gallina Pedresa.
  - [Gobierno de Cantabria](https://sede.cantabria.es/sede/catalogo-de-tramites/convocatoria/convocatoria-2025-real-decreto-1625-2011/2231/6165/855483c8f436f6df4021091f4ddd4baaab98780f4d9673d8bdc530ca59b4725f/CONVC%202025%20REAL%20DECRETO%201625-2011.pdf) — convocatoria 2025 de ayudas que enumera Gallina Pedresa entre las razas reconocidas en Cantabria.
- **Enlaces entrantes detectados:**
  - razas.html | Pedresa | MAIN
  - razas.html | Ver la ficha · con vídeo | MAIN
  - razas.html | razas/pedresa.html | MAIN
  - razas/australorp.html | Pedresa | MAIN
  - razas/euskal-oiloa.html | Pedresa | MAIN
  - razas/huevos-por-color.html | Pedresa | MAIN
- **Enlaces salientes editoriales:**
  - Catálogo oficial: raza aviar Gallina Pedresa → https://www.mapa.gob.es/es/ganaderia/temas/zootecnia/razas-ganaderas/razas/catalogo-razas/aviar/gallina-pedresa
  - Orden MED/49/2017, de 11 de diciembre → https://boc.cantabria.es/boces/verAnuncioAction.do?idAnuBlob=320596
  - La Gallina Campera → https://www.icia.es/icia/download/publicaciones/Gallina_Campera.pdf
  - Historia, caracterización y situación actual de la gallina Pedresa → https://www.ucm.es/data/cont/docs/345-2016-12-07-Gallina_Pedresa.pdf
  - Patrón de la gallina de raza Pedresa → http://www.pedresa.es/Patron_raza_Pedresa.pdf
  - Historia de la recuperación → https://asociaciondelagallinapedresa.blogspot.com/
  - Catálogo Oficial de Razas de Ganado de España, edición 2022 → https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/zootecnia/arca/razas/publicaciones-de-interes/libros/libro_razas_09052022_es.pdf
  - Convocatoria 2025 de ayudas a asociaciones de razas autóctonas → https://sede.cantabria.es/sede/catalogo-de-tramites/convocatoria/convocatoria-2025-real-decreto-1625-2011/2231/6165/855483c8f436f6df4021091f4ddd4baaab98780f4d9673d8bdc530ca59b4725f/CONVC%202025%20REAL%20DECRETO%201625-2011.pdf
- **Observaciones editoriales específicas:**
  - Los textos alternativos de imagen no coinciden: el alt del <img> dice «Gallina identificada en Wikimedia Commons como Pedresa clara», mientras og:image:alt dice «Gallina Pedresa barrada picoteando en un corral». Conviene alinear la descripción con la evidencia visual/documentada.
  - El chrome global incluye enlaces comerciales/afiliados (Afiliados, Ebooks, Tienda/Material avícola en Amazon y merchandising) en cabecera/menú/pie. Son enlaces globales, no enlaces editoriales del cuerpo; se señalan como incidencia separada y no se recomiendan.

## Mapa de enlaces recomendado

Las recomendaciones mantienen el contexto que justifica cada vínculo. `MAIN` indica un destino publicado en `origin/main` en el corte revisado; `PR #…` indica una ficha todavía abierta dentro del alcance. «Añadir» significa que el enlace editorial no aparece en la ficha de origen según el grafo revisado. Cuando ya existe el enlace, la recomendación pide aclarar la diferencia de especie, no duplicarlo. No se recomienda enlazar fichas de patos, ocas o pavos con guías de gallinas por mera similitud.

| Prioridad | Origen | Destino | Ancla propuesta | Estado / nota |
|---|---|---|---|---|
| Ponedoras | `/razas/alicantina.html` (PR #844) | `/blog/gallinas-ponedoras.html` (MAIN) | «gallinas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/chabo.html` (PR #844) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «no se presenta como raza de alta producción de huevos» | Añadir. destino MAIN. |
| Ponedoras | `/razas/easter-egger.html` (PR #844) | `/blog/empezar-con-10-gallinas-ponedoras.html` (MAIN) | «planificar un pequeño lote de ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/easter-egger.html` (PR #844) | `/blog/nidos-gallinas-ponedoras.html` (MAIN) | «mantener nidos limpios» | Añadir. destino MAIN. |
| Ponedoras | `/razas/fenix-phoenix.html` (PR #844) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/indio-de-leon.html` (PR #844) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «razas de ponedoras para comparar» | Añadir. destino MAIN. |
| Ponedoras | `/razas/lakenvelder.html` (PR #844) | `/blog/empezar-con-10-gallinas-ponedoras.html` (MAIN) | «preparar el gallinero y la alimentación de ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/olive-egger.html` (PR #844) | `/blog/nidos-gallinas-ponedoras.html` (MAIN) | «nidos para ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/serrana-de-teruel.html` (PR #844) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/yokohama.html` (PR #844) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «razas de ponedoras para comparar» | Añadir. destino MAIN. |
| Ponedoras | `/razas/asil-aseel.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/campine.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas de ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/cuclillo-de-rennes.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas seleccionadas para la puesta» | Añadir. destino MAIN. |
| Ponedoras | `/razas/fayoumi.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/fayoumi.html` (PR #846) | `/blog/agua-gallinas-ponedoras-bebederos.html` (MAIN) | «manejo del agua y los bebederos» | Añadir. destino MAIN. |
| Ponedoras | `/razas/flor-d-ametller.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/golden-comet-red-star.html` (PR #846) | `/blog/empezar-con-10-gallinas-ponedoras.html` (MAIN) | «cómo empezar con diez gallinas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/paraiso.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas de ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/shamo.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «razas especializadas en huevos» | Añadir. destino MAIN. |
| Ponedoras | `/razas/siciliana-buttercup.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas de gallinas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/sumatra.html` (PR #846) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas de gallinas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/barbuda-de-uccle.html` (PR #847) | `/blog/nidos-gallinas-ponedoras.html` (MAIN) | «revisar el nido» | Añadir. destino MAIN. |
| Ponedoras | `/razas/dong-tao.html` (PR #847) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «puesta modesta frente a ponedoras seleccionadas» | Añadir. destino MAIN. |
| Ponedoras | `/razas/janze.html` (PR #847) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas de ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/sulmtaler.html` (PR #847) | `/blog/mejores-razas-gallinas-ponedoras.html` (MAIN) | «comparar razas de gallinas ponedoras» | Añadir. destino MAIN. |
| Ponedoras | `/razas/colin-de-virginia.html` (PR #848) | `/blog/gallinas-ponedoras.html` (MAIN) | «guías sobre gallinas ponedoras» | Añadir. destino MAIN como ruta alternativa claramente diferenciada, no como equivalencia productiva. |
| Engorde | `/razas/cuclillo-de-rennes.html` (PR #846) | `/blog/razas-pollos-engorde-cobb-ross-camperos.html` (MAIN) | «comparar con líneas de crecimiento rápido» | Añadir. destino MAIN. |
| Engorde | `/razas/dong-tao.html` (PR #847) | `/blog/razas-pollos-engorde-cobb-ross-camperos.html` (MAIN) | «líneas comerciales intensivas» | Añadir. destino MAIN. |
| Engorde | `/razas/sulmtaler.html` (PR #847) | `/blog/razas-pollos-engorde-cobb-ross-camperos.html` (MAIN) | «comparar líneas de engorde y camperos» | Añadir. destino MAIN. |
| Codornices | `/razas/codorniz-china-pintada.html` (PR #848) | `/blog/codornices-ponedoras-cuidados.html` (MAIN) | «cuidados de codornices ponedoras» | Ya presente en el grafo; revisar claridad del ancla/especie. destino MAIN ya enlazado; la guía es de codorniz japonesa y no debe extrapolarse a Synoicus chinensis. |
| Enfermedades y bioseguridad | `/razas/ayam-ketawa.html` (PR #846) | `/blog/bioseguridad-10-puntos-granja.html` (MAIN) | «separar aves nuevas o enfermas» | Añadir. destino MAIN. |
| Enfermedades y bioseguridad | `/razas/barbuda-de-uccle.html` (PR #847) | `/blog/bioseguridad-10-puntos-granja.html` (MAIN) | «limite el contacto con aves silvestres y mantenga limpios el equipo y el alojamiento» | Añadir. destino MAIN. |
| Enfermedades y bioseguridad | `/razas/dong-tao.html` (PR #847) | `/blog/bioseguridad-10-puntos-granja.html` (MAIN) | «Mantenga cuarentena para aves nuevas» | Añadir. destino MAIN. |
| Enfermedades y bioseguridad | `/razas/euskal-antzara.html` (PR #847) | `/blog/bioseguridad-10-puntos-granja.html` (MAIN) | «medidas de bioseguridad para la granja» | Añadir. destino MAIN. |
| Enfermedades y bioseguridad | `/razas/gall-d-indies-menorqui.html` (PR #847) | `/blog/bioseguridad-10-puntos-granja.html` (MAIN) | «La bioseguridad es importante en cualquier lote de pavos» | Añadir. destino MAIN. |
| Enfermedades y bioseguridad | `/razas/khaki-campbell.html` (PR #847) | `/blog/bioseguridad-10-puntos-granja.html` (MAIN) | «Aplique bioseguridad aunque el grupo sea pequeño» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/alicantina.html` (PR #844) | `/blog/registros-granja-avicola.html` (MAIN) | «llevar registros individuales de nacimientos, parentesco y características observadas» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/easter-egger.html` (PR #844) | `/blog/registros-granja-avicola.html` (MAIN) | «llevar registros de puesta» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/olive-egger.html` (PR #844) | `/blog/registros-granja-avicola.html` (MAIN) | «registrar la puesta por gallina» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/pardo-de-leon.html` (PR #844) | `/blog/registros-granja-avicola.html` (MAIN) | «registros propios» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/pairal.html` (PR #846) | `/blog/registros-granja-avicola.html` (MAIN) | «llevar registros separados de puesta, peso de los huevos, incubación y nacimientos» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/corredor-indio.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «normativa avícola por país y escala» | Añadir. destino MAIN; no presentarlo como guía local específica. |
| Trámites y registros generales | `/razas/euskal-antzara.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «normativa avícola por país y escala» | Añadir. destino MAIN; orientación general, no local. |
| Trámites y registros generales | `/razas/gall-d-indies-menorqui.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «normativa de tenencia, identificación, movimiento o sacrificio» | Añadir. destino MAIN; orientación general, no guía específica de Menorca. |
| Trámites y registros generales | `/razas/khaki-campbell.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «compruebe los requisitos aplicables antes de adquirir animales» | Añadir. destino MAIN; sin atribuir cobertura local específica. |
| Trámites y registros generales | `/razas/khaki-campbell.html` (PR #847) | `/blog/registros-granja-avicola.html` (MAIN) | «preguntar al criador por registros de puesta y procedencia» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/oca-empordanesa.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «requisitos de registro, sanidad y tenencia» | Añadir. destino MAIN; orientación general. |
| Trámites y registros generales | `/razas/pavo-mallorquin.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «requisitos vigentes de registro, sanidad, bienestar y uso del suelo» | Añadir. destino MAIN; no presupone requisitos locales. |
| Trámites y registros generales | `/razas/pavo-oscense.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «requisitos que se apliquen en su municipio y comunidad autónoma» | Añadir. destino MAIN; recurso general, no guía específica de la comunidad. |
| Trámites y registros generales | `/razas/sulmtaler.html` (PR #847) | `/normativa-avicola/index.html` (MAIN) | «consultar la normativa avícola aplicable» | Añadir. destino MAIN. |
| Trámites y registros generales | `/razas/colin-de-virginia.html` (PR #848) | `/normativa-avicola/index.html` (MAIN) | «consulta la normativa avícola general de tu país y escala» | Añadir. destino MAIN; no es guía de tenencia de fauna silvestre. |
| Enlaces entre fichas de razas | `/razas/euskal-antzara.html` (PR #847) | `/razas/oca-empordanesa.html` (PR #847) | «oca empordanesa» | Añadir. destino PR #847; enlace relacionado entre fichas del mismo lote, no MAIN. |
| Enlaces entre fichas de razas | `/razas/pato-moscovita.html` (PR #847) | `/razas/corredor-indio.html` (PR #847) | «No es una línea especializada de alta puesta» | Añadir. destino PR #847; no MAIN. |
| Enlaces entre fichas de razas | `/razas/pato-moscovita.html` (PR #847) | `/razas/pato-pekin.html` (PR #847) | «Es un ave de carne» | Añadir. destino PR #847; no MAIN. |
| Enlaces entre fichas de razas | `/razas/pato-pekin.html` (PR #847) | `/razas/khaki-campbell.html` (PR #847) | «Pato Khaki Campbell» | Añadir. destino PR #847; no MAIN. |
| Enlaces entre fichas de razas | `/razas/pato-pekin.html` (PR #847) | `/razas/corredor-indio.html` (PR #847) | «Pato Corredor Indio» | Añadir. destino PR #847; no MAIN. |
| Enlaces entre fichas de razas | `/razas/pato-pekin.html` (PR #847) | `/razas/pato-moscovita.html` (PR #847) | «Pato moscovita» | Añadir. destino PR #847; no MAIN. |

No se recomienda enlace nuevo para fichas sin recomendación explícita, incluyendo entre otras Appenzeller Spitzhauben, Paduana/Padovana, Pekín enana, Vorwerk, Croad Langshan, Cayuga, Rouen y Gallina Pedresa (#851). No convertir enlaces de navegación, referencias externas ni enlaces ya presentes en recomendaciones nuevas.

La ficha de codorniz china/pintada ya apunta a la guía MAIN de codornices japonesas. Mantener el enlace solo con una frase que marque que la guía trata de otra especie y no traslade sus pautas a `Synoicus chinensis`. La normativa avícola general de MAIN puede servir como referencia de orientación, pero no es una guía específica de país, municipio o especie.

## Integración escalonada y comprobaciones

El checklist #852 recomienda integrar los cuatro lotes en este orden: #844, #846, #847 y #848 [6]. Las ramas insertan bloques en anclas compartidas de `razas.html` y `sitemap.xml`; el estado `MERGEABLE` de cada PR por separado no garantiza una combinación limpia tras fusionar otro lote.

1. **#844:** conservar una sola sección `fichas-lote-6-7-9-20`, sus 14 destinos válidos y 14 URL únicas en el sitemap. Mantener las fichas 1–5 pendientes y la 8 fuera.
2. **#846:** conservar la sección `fichas-lote-21-35` además de la de #844. Revisar conflicto en el punto de inserción. El total de URL nuevas debe ser 29 y todas únicas.
3. **#847:** conservar `fichas-editoriales-otras-especies` y sus 15 destinos. El acumulado debe ser 44 URL nuevas, sin contar como nuevas las entradas que solo aparecen como contexto en el diff.
4. **#848:** conservar aparte `fichas-editoriales-especies-silvestres` para codorniz china/pintada y colín de Virginia. El acumulado de los cuatro lotes debe ser 46 URL nuevas.
5. **#851:** coordinar por separado después de revisar su diff completo, porque #852 no determina su orden ni presupone cambios de sitemap. Si se integra Pedresa, comprobar el HTML y resolver las menciones obsoletas sobre la ficha 8 pendiente en el directorio y en los lotes, sin reescribir esos PR.

Después de cada fusión, comprobar que `razas.html` conserve la sección e ID correctos, todos los destinos existan y no haya IDs duplicados. Mantener el comparador existente sin añadirle estas páginas complementarias. Validar el sitemap como XML, contar las URL nuevas únicas y confirmar `lastmod`. Ejecutar `git diff --check` y revisar la vista previa del directorio y el diff combinado. Repetir las comprobaciones después de resolver cada conflicto.

## Huecos y seguimiento

Las fichas 1–5 siguen pendientes de traslado por el jefe maestro desde la tarea de origen. No se reconstruyen ni se incorporan en este documento. La ficha 8 queda fuera de los cuatro lotes; el PR #851 la presenta como Gallina Pedresa y requiere coordinar su revisión y publicación por separado.

Las 12 fichas sin imagen por falta de licencia reutilizable verificable son: Indio de León: ficha de la raza aviar, Pardo de León: rasgos y referencias, Serrana de Teruel: ficha y referencias, Ayam Ketawa: fuentes sobre la gallina cantora, Flor d’Ametller: denominación y fuentes, Golden Comet y Red Star: líneas de puesta, Gallina Pairal: ficha y fuentes disponibles, Gallina Paraíso: historia y documentación, Euskal Antzara: fuentes y estándar, Gall d’Indies Menorquí: ficha de la población, Oca Empordanesa: programa y referencias, Pavo Oscense: patrón y fuentes consultadas.

La verificación de disponibilidad HTTP/MIME quedó pendiente para estas 14 fichas: Asil, Campine, Croad Langshan, Cuclillo de Rennes, Fayoumi, La Flèche, Shamo, Siciliana/Buttercup, Sumatra, Barbuda de Uccle, Cayuga, Janzé, Rouen, Sulmtaler. Los checklists registran respuestas 429 y, en algunos reintentos, 400; la licencia y la atribución constan en sus fichas.

Incidencias editoriales específicas: Pedresa (#851) tiene valores distintos en `alt` y `og:image:alt`, y su navegación común conserva enlaces comerciales/afiliados; La Flèche tiene una nota parentética sin cierre en las fuentes; Janzé muestra la fuente [4] sin llamada visible; Pavo Oscense lista la fuente [5] sin llamada visible; Rouen salta `fuente-5`; la metadescripción de Indio de León suena a borrador. Se registran aquí para revisión del jefe maestro; no se modifican en este PR documental.

Para Search Console, usar solo la línea base agregada recibida: 7 días, 37 clics, 2.680 impresiones y posición media aproximada 9,7; 24 horas, 4 clics y 561 impresiones. Tras las fusiones, comparar las mismas ventanas como variación del sitio, sin atribuir resultados a fichas o enlaces individuales. No se requiere login ni exportación por URL.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/pull/844 "PR #844, lote 1 parcial (fichas 6–7 y 9–20)"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/846 "PR #846, lote 2 (fichas 21–35)"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/847 "PR #847, lote 3 (fichas 36–50)"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/848 "PR #848, lote 4 (fichas 51–52)"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/851 "PR #851, ficha Pedresa"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/852 "Checklist de integración para los lotes #844 a #848"
[7]: https://github.com/darmo1986/escuela-granja-rentable/commit/c48c2dcd2b92241b6c851d755180b84fbbc16f9e "origin/main comprobado durante la auditoría"
[8]: https://github.com/darmo1986/escuela-granja-rentable/commit/888ff60f4ae99195e53965825ea0fd5763aa5535 "Corte inicial de main usado para extraer el grafo"
