# Maquinaria de nave · revisión del 16 de diciembre de 2026

Borrador independiente del artículo de puesta en marcha y de la guía de alimentación automática. Conserva la dirección, los modelos, los precios con fecha y las cuatro imágenes locales del PR #660. La cabecera y el pie se han sustituido por los componentes del sitio.

## Verificación documental

Las fichas y documentos están enlazados en la guía. Las cifras se refieren a variantes concretas. Las pruebas de recepción y los ejemplos son ejercicios editoriales. La revisión de fuentes no certifica el funcionamiento de ninguna instalación.

- El [catálogo de Exafan, pág. 2](https://exafan.com/sites/default/files/2023-04/Cat%C3%A1logo%20ventilaci%C3%B3n%20_ESP%20ventiladores%20EX.pdf#page=2) identifica 0 Pa en la cabecera de la tabla del EX50-1. Sustituye la copia de un tercero. El [manual Euroemme EM, apartado 8.2](https://www.climatecontrolairtreatment.com/emea/wp-content/uploads/sites/climatecontrol/2026/07/EM-UM-EN.pdf#page=45) documenta tres caudales en la primera columna de la tabla inferior del EM50, seis aspas y 1,5 hp. Al pasar de 0 a 50 Pa el descenso relativo al primer valor es 20,3 %.
- El [catálogo ERMAF de Resideo, pág. 14](https://www.resideo.com/emea/en/-/media/EMEA%20Site%20Cluster/EMEA/Documents/Ermaf%20brochure%202025-2026.pdf/?rv=12b948d3f29c4e37b03384d45e10ef87#page=14) distingue GP0702100 de GLP y GP0701100 de gas natural. Se eliminan consumos y caudales que no se pudieron vincular a la variante con esta tabla. La [ficha de Roxell](https://www.roxell.com/sites/default/files/roxell/TD_Siroc%20Pure_EN.pdf#page=1) distingue carga, capacidad térmica, caudal y consumo eléctrico del Siroc Pure 80.
- El [catálogo de Colony 2+](https://www.bigdutchmanusa.com/wp-content/uploads/2025/10/Colony-2_Eng.pdf#page=6) indica 500 mm para Standard y 245 mm para la variante de pared. La [unidad de arrastre EggTrax](https://cdn.bigdutchman.com/fileadmin/content/egg/products/es/Manejo-de-gallinas-ponedoras-Sistemas-de-recoleccion-de-huevos-Big-Dutchman-es.pdf#page=2) se comprueba por separado del cierre basculante. Para huevo fértil se usa [Relax 2, pág. 13](https://cdn.bigdutchman.com/fileadmin/content/poultry/products/en/Poultry-growing-Broiler-breeder-management-Big-Dutchman-en.pdf#page=13). En el ejemplo, 9/180 menos 4/200 son tres puntos porcentuales entre muestras diferentes. Queda por investigar el origen de la diferencia.
- La [D8 de Marel, págs. 5 y 8](https://marel.com/media/4qdfhhe3/p3_frommanualtoautomatedprocessing_es.pdf#page=8) es una máquina de línea para pollo. El [Gamebird PLUCKER-PG de Featherman](https://www.feathermanequipment.com/shop/pluckers/featherman-gamebird-plucker/) identifica expresamente la codorniz. Las Cylindra 9900 y 9920 de River Systems la excluyen. Piumina 148/1-2 y Plucker.eu DIT 80 se tratan como formatos distintos. En el ejemplo por lotes, 100 canales sin repaso en 90 minutos dan 66,7 por hora.

## Comprobación de enlaces y tablas del 16/12/2026

En la cabeza `1e8c4c97` se recuperó contenido en 31 de las 33 direcciones externas originales mediante el lector web, incluida la foto de USDA a través de su álbum. Se cuentan los destinos de página de los PDF por separado. Tras los cambios de `abb04a32`, se abrieron en el navegador los dos documentos que faltaban. Las observaciones de tienda y el testimonio de esta revisión se detallan más abajo.

- **EM50.** La dirección anterior de Munters devolvió HTTP 404. La [ficha oficial de la serie](https://www.climatecontrolairtreatment.com/emea/en/products/air-outlet/exhaust-fans/munters-euroemme-em/) enlaza en «User Manual» el [manual Euroemme EM de GrainProteinTech Climate Control Air Treatment Italy](https://www.climatecontrolairtreatment.com/emea/wp-content/uploads/sites/climatecontrol/2026/07/EM-UM-EN.pdf#page=45). Se abrió el PDF con HTTP 200 y se leyó el apartado 8.2, página impresa 43, página 45 de 78 del visor. La primera columna de la tabla inferior da 42.400, 38.400 y 33.800 m³/h a 0, 25 y 50 Pa respectivamente. Las filas de la tabla superior para EM50 ErP y E-line corresponden a variantes distintas.
- **Siroc Pure 80.** El navegador abrió la [ficha original de Roxell](https://www.roxell.com/sites/default/files/roxell/TD_Siroc%20Pure_EN.pdf#page=1) con HTTP 200. La columna del modelo 80 confirma 80 kW de carga nominal, 73,2 kW de capacidad térmica, 7.500 m³/h y 870 W. Se descarta el precio que aparece en la [página del distribuidor británico](https://www.nationalheatershops.co.uk/p/roxell-siroc-pure-80-gas-farm-heater) porque corresponde a otro producto, Thermobile ITLS 80.
- **Gamebird.** Los requisitos eléctricos que figuran juntos en la ficha comercial de Featherman no son coherentes. Se omiten y se pide comprobar la placa con el fabricante.

## Observaciones de tienda

El 16/12/2026 se abrieron las cuatro fichas de venta en el navegador y se contrastaron código, importe y moneda. Se anotó la opción visible sin realizar compras. La consulta identifica mercado y vendedor, pero no acredita disponibilidad, tarifa futura ni coste instalado.

| Variante consultada | Precio visible en EUR | Tienda y comprobación |
|---|---:|---|
| Exafan EX50-1 de 1 CV, FAB05030062 | 769,51 € con IVA | [Berclima](https://www.berclima.net/ventilador-gran-caudal-exafan-ex50-1cv), [España](https://www.berclima.net/berclima). Opción seleccionada «Galvanizado / Inox 6 aspas malla», una unidad. La base mostrada fue 635,96 €. No se traslada a otras aspas o persianas. |
| ERMAF GP70 ACU, GP0702100 | 2.228,92 € | [Hodowca, artículo 585](https://sklep.hodowca.agro.pl/en_GB/p/Ermaf-GP70-kW-gas-heater/585), [Polonia](https://sklep.hodowca.agro.pl/pl/i/Contact-and-company-details/9). La versión inglesa en EUR separa precio y neto de 1.812,13 €. La descripción cita consumos para dos gases. Solo la referencia de GLP coincide con Resideo. No se atribuye tipo impositivo al país de destino. |
| River Systems Cylindra 9900 | 1.876,78 € con IVA | [AgriEuro España, 42547](https://www.agrieuro.es/river-systems-cylindra-desplumadora-circular-p-42547.html). Se reabrió el producto y se comprobó el valor de tienda frente a una copia anterior de búsqueda. |
| River Systems Piumina Standard 24, 148/1-2 | 549,00 € con IVA | [AgriEuro España, 42386](https://www.agrieuro.es/river-systems-piumina-standard-24-desplumadora-de-rodillos-p-42386.html). Se comprobó la referencia completa del modelo. |

Las [condiciones de AgriEuro](https://www.agrieuro.es/guia-de-compra.html) detallan la entrega en España peninsular. No se afirma el mismo precio para Canarias, Baleares u otros mercados. Revalidar los cuatro importes antes de publicar. Los impuestos del destino y los portes de la [DIT 80](https://www.plucker.eu/product/poultry-plucking-machine-dit80/) no se pudieron determinar. Se excluye su importe. La [ficha griega del EM50](https://www.poultryplus.gr/en/ventilation/em50-hp-15-f-3-ph-400-v50-339) devolvió 403 en el navegador y se descartó. Tampoco se incorporan valoraciones de servicio ni puntuaciones sin autor, modelo y fecha verificables.

## Testimonio histórico

Se consultaron el 16/12/2026 tres entradas de Chism Heritage Farm firmadas con el seudónimo Head Farm Steward. La [primera, del 18/04/2012](https://chismheritagefarm.com/2012/04/18/featherman-initial-thoughts/), identifica la Gamebird y menciona la limpieza. La [segunda, del 22/04/2012](https://chismheritagefarm.com/2012/04/22/featherman-product-review/), compara el resultado según el tamaño de lote. Estas dos entradas identifican expresamente la Gamebird. Se resumen como un solo testimonio de época, sin atribuirlo a la referencia actual o a una prueba en codorniz. Se excluye el [seguimiento del 29/06/2012](https://chismheritagefarm.com/2012/06/29/featherman-product-review-update/) porque habla de la desplumadora sin precisar el modelo. No se copian imágenes ni se asignan estrellas.

## Fotografías de contexto

Las cuatro fotos de la rama conservan sus créditos y ficheros originales. No se localizó permiso de reproducción ni licencia aplicable a fotos que identificasen de forma comprobable estos doce modelos. Se deja constancia en la guía. Se excluyen imágenes de catálogo, tiendas y reseñas sin permiso documentado. No se generaron sustitutos.

El [manual Euroemme EM, página 2 del PDF](https://www.climatecontrolairtreatment.com/emea/wp-content/uploads/sites/climatecontrol/2026/07/EM-UM-EN.pdf#page=2) requiere autorización previa para su reproducción. El [aviso legal de Exafan](https://exafan.com/aviso-legal) exige autorización escrita. Las [condiciones de Featherman](https://www.feathermanequipment.com/terms-and-conditions/) incluyen las imágenes entre los contenidos de su propiedad o de sus creadores. La ficha de Roxell no aporta una licencia fotográfica.

- [Poultry House Fans](https://commons.wikimedia.org/wiki/File:Poultry_House_Fans.jpg), Janet Guynn / Alabama Extension, CC0 1.0, 900 × 646 WebP redimensionada.
- [20110421-RD-LSC-0515, Molnar Farm](https://www.flickr.com/photos/usdagov/5647673996/in/album-72157626560716666), Lance Cheung / USDA, [CC BY-ND 2.0](https://creativecommons.org/licenses/by-nd/2.0/). JPEG 1024 × 678 de la rama. Se conserva entero, sin recortes, filtros ni recodificación. La prueba protege los bytes del archivo de partida.
- [Cinta de recogida](https://www.farmtransparency.org/photos/5726569ccd5ca5edd006), Farm Transparency Project, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), 900 × 600 WebP redimensionada y convertida. Sistema de jaulas en Australia, 2013. No se ve el nido ni el motor.
- [Poultry plucking machine 01](https://commons.wikimedia.org/wiki/File:Poultry_plucking_machine_01.jpg), Anna Frodesiak, CC0 1.0, 900 × 888 WebP redimensionada.

## Pruebas

`node blog/pruebas/comprobar_maquinaria.cjs` comprueba el HTML, seis destinos, doce modelos y referencias, tres cálculos, créditos de las cuatro fotos, integridad del JPEG sin derivados, cuatro precios por código, enlaces del testimonio, advertencia sobre derechos, canonical y directiva robots.

Con `PLAYWRIGHT_MODULE=/ruta/a/playwright` y `CHROMIUM=/ruta/a/chromium`, además de `pdfinfo` y `pdftotext`, el mismo comando prueba 320, 390, 768 y 1366 px, imágenes, teclado sin JavaScript y la impresión de una sola hoja A4. Para guardar la impresión de prueba, indicar `MACHINERY_PDF_PATH`. La prueba estática se ejecuta por separado del recorrido en navegador. El control de impresión exige que el menú y el pie no ocupen espacio en el PDF.

## Integración en la página de Guías

La ruta `/material-profesional/maquinaria-de-nave.html` conserva su canónica y declara `index,follow` en la rama de trabajo. Esto prepara la sección para su futura integración. La publicación requiere el visto bueno de jefe maestro.

Se ejecutó `node blog/pruebas/comprobar_maquinaria.cjs` antes y después de generar en una copia local. Se cotejaron el menú y el pie con las plantillas y se verificó la carga de boot.js, config.js, app.js y site.js. En Qt WebEngine, con y sin los scripts locales, el ancho de la página quedó dentro de 320, 390, 768 y 1366 píxeles. En móvil se comprobó la apertura y el cierre del menú con JavaScript. No se modificaron los programas globales.

Dos pasadas del generador en la copia conjunta conservaron el HTML y dejaron una única entrada de esta dirección en el XML. El control de integración debe comprobar también el acceso desde Guías, el sitemap y el HTML que entrega Jekyll con las ramas vigentes. La prueba local no acredita la indexación en buscadores.
