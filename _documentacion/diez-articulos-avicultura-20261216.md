# Diez borradores para revisión editorial

Granja Rentable · 16 de diciembre de 2026

Los diez Markdown están en `_articulos/` con `borrador: true`, autor Granja Rentable y fecha de revisión documental. Los campos `especies`, `temas` y `nivel` requieren la versión del generador de la propuesta de categorías. El prefijo común de los archivos es `2026-12-16-`. El orden de esta tabla sirve para la revisión, y el blog conserva sus criterios de ordenación.

## Qué añade cada artículo

| Archivo sin fecha ni extensión | Pregunta que resuelve | Fotografía reutilizada y crédito |
| --- | --- | --- |
| `masa-huevo-conversion-kilo-docena` | ¿Por qué cambia el resultado de dos lotes de ponedoras al pasar de docenas a kg vendibles? | Huevera de cartón, Krzysztof Golik, CC BY-SA 4.0 |
| `lisina-metionina-consumo-ponedoras` | ¿Qué cantidad diaria se estima con dos piensos y consumos distintos? | Lote de ponedoras, Sinikka Halme, CC BY-SA 4.0 |
| `resistencia-cascara-roturas-recogida` | ¿En qué tramo aparecen nuevas roturas y qué mide un ensayo de resistencia? | Huevos en el nido, brittgow, CC BY 2.0 |
| `consumo-agua-pollos-contador-fugas` | ¿Qué se puede reconstruir de lecturas tomadas tarde y de una purga medida? | Pollos y bebedero, Geoffrey McKim, CC BY-SA 2.0 |
| `energia-metabolizable-piensos-pollos-engorde` | ¿Qué cambia al expresar la EMAn de los dos piensos sobre la misma base de humedad? | Línea de comederos, Bob Nichols, USDA, CC BY 2.0 |
| `cierre-lote-pollos-salidas-parciales` | ¿Cómo cuadrar dos entregas de peso vivo con el censo, las aves-día y las plazas-día? | Interior de nave, Happydept, CC BY-SA 4.0 |
| `codorniz-japonesa-puesta-hembra-dia` | ¿Cómo influyen los cambios de censo y los descartes en el cálculo semanal? | Huevos de codorniz japonesa, © BrokenSphere / Wikimedia Commons, CC BY-SA 3.0 |
| `codorniz-japonesa-peso-engorde` | ¿Cómo comparar dos muestras del mismo peso medio y distinta dispersión? | Codornices jóvenes, © BrokenSphere / Wikimedia Commons, CC BY-SA 3.0 |
| `codorniz-japonesa-comparar-tandas-incubacion` | ¿Cómo puede empeorar el porcentaje global si mejoran los dos grupos de origen? | Polluelos de codorniz japonesa, © BrokenSphere / Wikimedia Commons, CC BY-SA 3.0 |
| `ventana-nacimiento-pollitos-gallina` | ¿Qué límites permite deducir una serie incompleta de imágenes del nacimiento? | Pollito y cáscara, VauxhallCityFarm, CC BY-SA 4.0 |

Las tres piezas de engorde tratan de pollos. Las tres de codorniz se limitan a codorniz japonesa. El ejercicio de incubación de gallina distingue la duración entre nacimientos del porcentaje de nacidos y se lee junto al calendario de incubación anterior. Las etiquetas de escala ayudan a navegar. No representan límites legales, densidades de alojamiento ni umbrales de inversión.

## Fotografías y referencias

Se aprovechan diez parejas de imágenes ya presentes en `img/blog/`, con sus textos alternativos, recortes y conversiones anteriores. Cada artículo lleva imagen de 1200 × 675, versión social de 1200 × 630 y pie enlazado con autor, origen y licencia. Las fotografías ilustran la especie o el entorno. Los datos simulados no proceden de las granjas fotografiadas.

Se contrastaron las nueve fichas de Wikimedia Commons y la [ficha original del USDA](https://www.flickr.com/photos/usdagov/9682284804/), incluida su [licencia CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Para Bob Nichols se usó esa atribución. Los tres pies de BrokenSphere incorporan la firma que solicita el autor. Para los aminoácidos se eligió la fotografía de Sinikka Halme porque se pudo comprobar su licencia en la ficha original. Los archivos gráficos se mantienen sin cambios.

Hay 24 enlaces de documentación en los cuerpos. Para la ventana de nacimiento se verificaron la [página 78 de Hatchery Tips 2025](https://eu.aviagen.com/assets/Tech_Center/BB_Resources_Tools/Hatchery_Tips/HatcheryTips-EN.pdf#page=78) y el [estudio de Okasha, El-Gendi y Eid](https://pmc.ncbi.nlm.nih.gov/articles/PMC10042909/). La cronología con cámara es un ejercicio propio, sin abrir ni manipular la máquina. En el artículo del agua, la guía de Cobb de 2018 se identifica por edición y apartado 1.8.2. La URL del PDF contiene un término que rechaza el generador. El cuerpo enlaza dos publicaciones de la Universidad de Georgia.

## Pruebas en copias locales

Se generó una referencia con la propuesta de categorías y se repitió la construcción con los diez borradores. Para comprobar qué ocurriría con la aprobación, en otra copia desechable se activaron exclusivamente estos diez Markdown. Para cada variante se repitió la generación dos veces y se comprobó la estabilidad del HTML del blog y del sitemap.

| Indicador | Referencia | Con borradores | Ensayo de activación |
| --- | ---: | ---: | ---: |
| Markdown de artículos | 164 | 174 | 174 |
| Artículos con HTML | 161 | 161 | 171 |
| Tarjetas visibles por fecha y por categoría | 160 | 160 | 170 |
| Resultados del índice local, incluidas otras secciones | 255 | 255 | 265 |
| URL del blog en el sitemap | 184 | 184 | 195 |
| URL totales del sitemap de prueba | 609 | 609 | 620 |

- Con los borradores, la portada, los HTML del blog y el sitemap generado coinciden byte a byte con la referencia.
- El ensayo conserva todas las direcciones, canónicas y directivas de robots anteriores. Añade diez artículos `index,follow` y `/blog/pagina-15.html`, sin URL duplicadas. Los nuevos artículos aparecen una sola vez en la navegación cronológica y en su categoría, con los filtros correspondientes.
- Se comprobaron los datos estructurados Article y BreadcrumbList, los créditos, las 14 tablas, 84 enlaces internos de navegación y lectura, incluidos 30 relacionados, y 55 anclas. Los máximos de título, título SEO y descripción son 55, 59 y 149 caracteres.
- Se revisaron las cuentas ilustrativas. En la ventana de nacimiento los límites originales son 11 h 30 min y 17 h 30 min. Con cuatro imágenes adicionales pasan a 14 h 30 min y 15 h 10 min.

## Lectura en pantalla

Se abrió el HTML de los diez artículos en Qt WebEngine, con y sin los scripts locales de navegación, a 320, 390, 768 y 1366 píxeles de ancho útil. Se comprobaron la carga de las diez fotos, los tres relacionados de cada artículo, los contenedores de las tablas y la ausencia de desplazamiento horizontal de la página en esos anchos. No se cargaron servicios publicitarios.

En la primera prueba sin JavaScript el menú desplegado se quedaba fijo y tapaba el artículo en móvil. El ajuste de la hoja de estilo del blog se entrega por separado en la propuesta de categorías. Tras aplicarlo en la copia de prueba, el menú se desplazó con la página sin JavaScript hasta 1039 píxeles, incluida la prueba en ese límite. Desde 1040 píxeles y con JavaScript se mantuvo el comportamiento original. Se revisaron además el índice, una categoría y un artículo anterior. Otras secciones conservaron su propio menú.

## Límites de la entrega

Las referencias y los cálculos se revisaron documentalmente. Algunas páginas de PubMed y PMC interponen una comprobación del navegador al repetir la consulta. Las referencias conservan sus identificadores y autores. La entrega no incluye validación clínica, formulación de raciones, dosis, cotizaciones ni testimonios. La autoría corresponde a Granja Rentable. Juan es creador educativo de avicultura.

En la referencia se conserva la ficha previa `grandpas-feeders-comedero-pedal-guia`, con HTML y `noindex`. Su atribución de funciones a Juan también requiere revisión independiente. No se modificó esa ficha. Las cifras del sitemap corresponden a la copia de prueba previa a los cambios paralelos. Repetir la verificación con el estado integrado antes de publicar. Ninguna de las copias activadas, sus HTML ni el sitemap de prueba forman parte de esta entrega.
