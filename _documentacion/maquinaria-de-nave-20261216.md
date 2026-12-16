# Maquinaria de nave: alcance de revisión

Guía hermana de «Alimentación automática» (#653); no depende de esa rama y reutiliza la hoja de estilo y el logo del sitio. El HTML se deja en `noindex,follow`. No se añade al sitemap ni a Guías, ni se cambian navegación, generadores, catálogo o páginas ya publicadas. El código de prueba y esta nota quedan fuera del sitio construido por Pages.

## Qué revisar
- **Ventilación:** comparar caudal a presión equivalente, con accesorios y punto de trabajo documentados por el instalador. Se enlaza la guía existente de ventilación y amoniaco en vez de copiar su dimensionamiento.
- **Calefacción:** distinguir calor entregado de potencia de entrada, pedir consumo y uniformidad en la nave real y documentar las condiciones de seguridad.
- **Nidos para ponedoras:** cinta motorizada, no lavadora; distinguir huevos observados, sucios, fisurados y de suelo. Los porcentajes de muestras independientes no prueban causalidad.
- **Desplumadora:** área de procesado separada, rendimiento neto con paradas, repaso e higiene. No sustituye una autorización local ni la ingeniería de seguridad. Las capacidades no se extrapolan entre especies.

Las fichas de fabricante se enlazan para corroborar la existencia del diseño y del manual, sin recomendar marcas, citar precios o adjudicar eficacia. La referencia de OSHA se identifica como estadounidense. El esquema es HTML original, sin recursos de terceros.

## QA reproducible
`node blog/pruebas/comprobar_maquinaria.cjs` comprueba canonical, noindex y anclas. Con `PLAYWRIGHT_MODULE=/ruta/a/playwright CHROMIUM=/ruta/a/chromium`, y `pdfinfo` y `pdftotext` disponibles, el mismo comando comprueba anchos 320/390/768/1366, activos, navegación teclado sin JavaScript y la impresión A4. Para inspección visual se puede conservar el PDF indicando `MACHINERY_PDF_PATH` en la prueba. Antes de activar la ruta, auditar enlaces, revisión editorial y seguridad local, y verificar la salida de Pages.

## Modelos y evidencias añadidos

Cotejo documental de 16/12/2026. Se distinguen capacidades de catálogo, versiones, condiciones y límites de extrapolación. Diez fichas: Exafan EX50-1 y Munters Euroemme EM50 de 1,5 hp; ERMAF GP70 ACU y Roxell Siroc Pure 80; Big Dutchman Colony 2+ Standard y Relax 2; River Cylindra 9900 y 9920, River Piumina Standard 24 (148/1-2) y Plucker.eu DIT 80. Las fichas primarias, manuales y fuentes de apoyo están enlazados en el HTML; no se atribuye al fabricante el distribuidor del PDF de Exafan. En EM50 no se usa la tabla de la variante ErP. En GP70 se omiten los consumos discrepantes de dos documentos del fabricante. En Relax 2 no se traslada la velocidad del Relax original. En DIT 80 no se publican aves/h de ficha ni del distribuidor.

### Precios y reseñas

Solo dos observaciones directas de AgriEuro España para el 16/12/2026: 1.876,78 EUR, Cylindra 9900; 549,00 EUR, Piumina 148/1-2. IVA incluido y envío incluido según las condiciones del vendedor para destino peninsular; no aplicable por inferencia a Canarias ni cotización, stock o precio futuros. Se comparan formatos, no rendimiento equivalente. No se publica un precio cuando faltan territorio, impuestos, portes o variante exacta. Las comprobaciones documentales incluyen distribuidores con precios de ventilación, calefacción y desplumadoras que no garantizan coste total comparable para el destino. No se incluyen testimonios ni puntuaciones sin reseñas verificables.

### Derechos de imágenes

- [Poultry House Fans](https://commons.wikimedia.org/wiki/File:Poultry_House_Fans.jpg), Janet Guynn / Alabama Extension, CC0 1.0; 900 × 646 WebP, redimensionada sin recorte.
- [Calefactor en nave](https://www.flickr.com/photos/usdagov/5647673996/), Lance Cheung / USDA, CC BY-ND 2.0; JPEG íntegro 1024 × 678 tal como se sirve en origen, sin filtros, recorte, recodificación ni edición.
- [Cinta de recogida](https://www.farmtransparency.org/photos/5726569ccd5ca5edd006), Farm Transparency Project, CC BY 4.0; 900 × 600 WebP, recodificada sin recorte. Contexto: sistema de jaulas en Australia, 2013, no se ve el nido ni el motor.
- [Poultry plucking machine 01](https://commons.wikimedia.org/wiki/File:Poultry_plucking_machine_01.jpg), Anna Frodesiak, CC0 1.0; 900 × 888 WebP, redimensionada sin recorte.

Las fotografías muestran contextos reales, no los modelos analizados ni acreditan la seguridad de la instalación. No se copiaron fotos comerciales; la ficha del fabricante puede mostrar imágenes del modelo bajo sus condiciones.

La prueba opcional de Chromium comprueba la carga y dimensiones de las cuatro imágenes locales, además de teclado, anchura e impresión. Un técnico competente debe validar la selección, seguridad y pruebas de aceptación antes de uso en una nave concreta; comprobar cuerpos de precio y disponibilidad justo antes de publicar.
