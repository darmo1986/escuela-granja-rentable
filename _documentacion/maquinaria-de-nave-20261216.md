# Maquinaria de nave · revisión del 16 de diciembre de 2026

Borrador independiente del artículo de puesta en marcha y de la guía de alimentación automática. Conserva la dirección, la hoja de estilo, el logo y las cuatro imágenes locales del PR #660. Mantiene `noindex,follow` mientras se revisa. Pendiente de autorización editorial para retirar esa directiva y comprobar la ruta publicada, sus enlaces de entrada y su aparición única en el sitemap.

## Verificación documental

Las fichas y documentos están enlazados en la guía. Las cifras se refieren a variantes concretas. Las pruebas de recepción y los ejemplos son ejercicios editoriales. La revisión de fuentes no certifica el funcionamiento de ninguna instalación.

- El [catálogo de Exafan, pág. 2](https://exafan.com/sites/default/files/2023-04/Cat%C3%A1logo%20ventilaci%C3%B3n%20_ESP%20ventiladores%20EX.pdf#page=2) identifica 0 Pa en la cabecera de la tabla del EX50-1. Sustituye la copia de un tercero. La [tabla 16 del manual EM50, pág. 32](https://www.munters.com/globalassets/inriver/manual/em50_manual_usemaintenance_en2.pdf#page=32) documenta tres caudales para el motor de 1,5 hp. Al pasar de 0 a 50 Pa el descenso relativo al primer valor es 20,3 %.
- El [catálogo ERMAF de Resideo, pág. 14](https://www.resideo.com/emea/en/-/media/EMEA%20Site%20Cluster/EMEA/Documents/Ermaf%20brochure%202025-2026.pdf/?rv=12b948d3f29c4e37b03384d45e10ef87#page=14) distingue GP0702100 de GLP y GP0701100 de gas natural. Se eliminan consumos y caudales que no se pudieron vincular a la variante con esta tabla. La [ficha de Roxell](https://www.roxell.com/sites/default/files/roxell/TD_Siroc%20Pure_EN.pdf#page=1) distingue carga, capacidad térmica, caudal y consumo eléctrico del Siroc Pure 80.
- El [catálogo de Colony 2+](https://www.bigdutchmanusa.com/wp-content/uploads/2025/10/Colony-2_Eng.pdf#page=6) indica 500 mm para Standard y 245 mm para la variante de pared. La [unidad de arrastre EggTrax](https://cdn.bigdutchman.com/fileadmin/content/egg/products/es/Manejo-de-gallinas-ponedoras-Sistemas-de-recoleccion-de-huevos-Big-Dutchman-es.pdf#page=2) se comprueba por separado del cierre basculante. Para huevo fértil se usa [Relax 2, pág. 13](https://cdn.bigdutchman.com/fileadmin/content/poultry/products/en/Poultry-growing-Broiler-breeder-management-Big-Dutchman-en.pdf#page=13). En el ejemplo, 9/180 menos 4/200 son tres puntos porcentuales entre muestras diferentes. Queda por investigar el origen de la diferencia.
- La [D8 de Marel, págs. 5 y 8](https://marel.com/media/4qdfhhe3/p3_frommanualtoautomatedprocessing_es.pdf#page=8) es una máquina de línea para pollo. El [Gamebird PLUCKER-PG de Featherman](https://www.feathermanequipment.com/shop/pluckers/featherman-gamebird-plucker/) identifica expresamente la codorniz. Las Cylindra 9900 y 9920 de River Systems la excluyen. Piumina 148/1-2 y Plucker.eu DIT 80 se tratan como formatos distintos. En el ejemplo por lotes, 100 canales sin repaso en 90 minutos dan 66,7 por hora.

## Observaciones de tienda

Se consultaron las fichas visibles de AgriEuro España el 16/12/2026, contrastando código y moneda en la página del artículo. El precio visible de Cylindra difería de una copia antigua de búsqueda. Se usó el valor de la tienda.

| Referencia | Precio observado en EUR con IVA | Ficha del vendedor |
|---|---:|---|
| River Systems Cylindra 9900 | 1.876,78 € | [AgriEuro 42547](https://www.agrieuro.es/river-systems-cylindra-desplumadora-circular-p-42547.html) |
| River Systems Piumina Standard 24, 148/1-2 | 549,00 € | [AgriEuro 42386](https://www.agrieuro.es/river-systems-piumina-standard-24-desplumadora-de-rodillos-p-42386.html) |

Las [condiciones de AgriEuro](https://www.agrieuro.es/guia-de-compra.html) detallan la entrega en España peninsular. No se cuenta instalación o puesta en marcha, ni se afirma el precio para Canarias, Baleares u otros mercados. Revalidar ambos importes antes de publicar. Se excluyeron puntuaciones comerciales de servicio y repuestos y cualquier opinión sin autor, modelo y fecha verificables.

## Fotografías de contexto

Se contrastaron las páginas de procedencia y sus licencias. Ninguna foto se presenta como imagen comercial del modelo reseñado. Se conservan los ficheros del PR sin cambios.

- [Poultry House Fans](https://commons.wikimedia.org/wiki/File:Poultry_House_Fans.jpg), Janet Guynn / Alabama Extension, CC0 1.0, 900 × 646 WebP redimensionada.
- [20110421-RD-LSC-0515, Molnar Farm](https://www.flickr.com/photos/usdagov/5647673996/in/album-72157626560716666), Lance Cheung / USDA, [CC BY-ND 2.0](https://creativecommons.org/licenses/by-nd/2.0/). JPEG 1024 × 678 de la rama. Se conserva entero, sin recortes, filtros ni recodificación. La prueba protege los bytes del archivo de partida.
- [Cinta de recogida](https://www.farmtransparency.org/photos/5726569ccd5ca5edd006), Farm Transparency Project, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), 900 × 600 WebP redimensionada y convertida. Sistema de jaulas en Australia, 2013. No se ve el nido ni el motor.
- [Poultry plucking machine 01](https://commons.wikimedia.org/wiki/File:Poultry_plucking_machine_01.jpg), Anna Frodesiak, CC0 1.0, 900 × 888 WebP redimensionada.

## Pruebas

`node blog/pruebas/comprobar_maquinaria.cjs` comprueba el HTML, seis destinos, doce modelos y referencias, tres cálculos, créditos de las cuatro fotos, integridad del JPEG sin derivados, precios por código, canonical y directiva robots.

Con `PLAYWRIGHT_MODULE=/ruta/a/playwright` y `CHROMIUM=/ruta/a/chromium`, además de `pdfinfo` y `pdftotext`, el mismo comando prueba 320, 390, 768 y 1366 px, imágenes, teclado sin JavaScript y la impresión de una sola hoja A4. Para guardar la impresión de prueba, indicar `MACHINERY_PDF_PATH`. La prueba estática se ejecuta por separado del recorrido en navegador. Verificar de nuevo tras integrar la plantilla y antes de abrir la indexación.
