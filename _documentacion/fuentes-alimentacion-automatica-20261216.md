# Alimentación automática · revisión de la guía 1

16 de diciembre de 2026. Revisión documental de los 21 destinos externos distintos, agrupando las páginas de un mismo PDF. Las condiciones de catálogo dependen de la versión y del mercado. No se han probado equipos. No se certifica disponibilidad permanente de los enlaces. Las tres consultas recuperadas por búsqueda se indican en la tabla.

| Documento | Aplicación y límites |
| --- | --- |
| [1](<https://www.flickr.com/photos/usdagov/9682284804/>) | USDA, Bob Nichols. Luling, Texas, 23 de agosto de 2013. Foto de contexto. El pie no le atribuye un modelo concreto. |
| [2](<https://creativecommons.org/licenses/by/2.0/>) | Creative Commons BY 2.0. Reconocimiento y enlace a la licencia de la fotografía. |
| [3](<https://www.choretime.com/product/transparent-bin-transitions-for-broilers/>) | Chore-Time. La salida transparente permite observar el flujo desde el exterior. |
| [4](<https://cdn.bigdutchman.com/fileadmin/content/poultry/products/es/engorde-de-aves-AugerMatic-Big-Dutchman-es.pdf>) | Big Dutchman, AugerMatic, p. 2. Componentes de la línea para engorde. |
| [5](<https://ross-na.aviagen.com/assets/Tech_Center/BB_Foreign_Language_Docs/Spanish_TechDocs/Aviagen-ROSS-Broiler-Handbook-ES.pdf>) | Aviagen, Ross 2025, pp. 61–62. Manejo en engorde, sin trasladar pautas a otras aves. Texto contrastado en la edición de Aviagen localizada mediante búsqueda. Acceso directo al PDF regional no confirmado. |
| [6](<https://seguridadycalidadalimentaria.fundacionusal.es/wp-content/uploads/guias/gobierno/Guia_BP_bA_Bienestar_animal_GRANJAS_AVICOLAS_ASEPRHU.pdf>) | ASEPRHU, § 1.6.4, p. 30. Cadenas, tolvas y espirales en ponedoras. |
| [7](<https://www.fdipoultryequipment.com/wp-content/uploads/2018/10/Quail-information-pamphlet.pdf>) | FDI, p. 4. Equipamiento de jaulas de puesta y reproducción de codorniz. Ficha localizada mediante búsqueda en el sitio del fabricante, sin confirmar descarga directa. |
| [8](<https://www.efsa.europa.eu/en/plain-language-summary/welfare-quail-farm>) | EFSA. Bienestar de codorniz japonesa. El catálogo anterior no acredita bienestar. |
| [9](<https://cdn.bigdutchman.com/fileadmin/content/egg-poultry-pig/products/es/Manejo-de-aves-Manejo-de-cerdos-Almacenamiento-y-transporte-de-pienso-Big-Dutchman-es.pdf>) | Big Dutchman, pp. 2–4. Materiales, radar y pesaje. Tabla FlexVey 75 a 0,65 t/m³, 1.900 y 1.500 kg/h según ángulo. |
| [10](<https://www.choretime.com/product/flex-auger-fill-systems-for-broilers/>) | Chore-Time. Variantes de FLEX-AUGER 90, según configuración. |
| [11](<https://www.bigdutchman.com/es/productos/engorde-de-aves/engorde-de-pollos/fluxx-330-360/>) | Big Dutchman. FLUXX 330 con 5 o 14 brazos y 360 con 8 o 16. |
| [12](<https://www.roxell.com/sites/default/files/roxell/TD_MiniMax_EN_USA.pdf>) | Roxell. MiniMax, ficha estadounidense localizada mediante búsqueda en el sitio del fabricante. 14 brazos en el plato poco profundo y 10 en el profundo. Descarga directa no confirmada. |
| [13](<https://www.choretime.com/wp-content/uploads/2026/07/chore-time-broiler-feeding-systems-ct-2613-202606-hr.pdf>) | Chore-Time, p. 4. Variantes de REVOLUTION y opciones de rejilla. |
| [14](<https://www.val-co.com/fuze-proline-pan-feeders/>) | VAL-CO. FUZE ProLine. Combinaciones y ventanas de descarga. |
| [15](<https://exafan.com/sites/default/files/2023-04/Manual_LEO_(V02)_ESP.pdf>) | Exafan, LEO, pp. 5 y 7. Tipos de pienso y peso del equipo. |
| [16](<https://bigdutchman.co.za/products/automatic-chain-feeding>) | Big Dutchman Sudáfrica. Componentes de la cadena CHAMPION de ponedoras. |
| [17](<https://www.facco.net/download/ab6f1b4_layerliberaspalow.pdf>) | Facco, p. 2. Cadena plana con selección de velocidad. |
| [18](<https://exafan.com/sites/default/files/2023-04/Manual_Comedero_SUPERPITO%202000_V%2802%29_ESP_A4_10112016.pdf>) | Exafan, Superpito 2000. El nombre del archivo y la versión interior difieren. Solo identifica el equipo, sin atribuir especificaciones a una revisión incierta. |
| [19](<https://www.gov.uk/government/publications/poultry-on-farm-welfare/broiler-meat-chickens-welfare-recommendations>) | GOV.UK, apartados 18 y 19 sobre equipos. Referencia inglesa, sin alcance jurídico general. |
| [20](<https://www.insst.es/stp/binvac/atrapamiento-en-un-sinfin>) | INSST. Caso de atrapamiento en sinfín. Riesgo mecánico. |
| [21](<https://www.osha.gov/sites/default/files/publications/GRAINSTORAGEFACTSHEET.pdf>) | OSHA. Riesgos en almacenamiento de grano. Contexto de seguridad laboral, sin instrucciones de intervención en el silo. |

La navegación completa requiere también las guías 2–6 y 7–10. La calculadora utiliza las unidades declaradas en la página, sin consumos recomendados por especie.

## Integración en la página de Guías

La ruta `/material-profesional/alimentacion-automatica.html` conserva su canónica y declara `index,follow` en la rama de trabajo. Esto prepara la sección para su futura integración. La publicación requiere el visto bueno de jefe maestro.

Se ejecutó `node blog/pruebas/comprobar_alimentacion_automatica.cjs` antes y después de generar en una copia local. Se cotejaron el menú y el pie con las plantillas y se verificó la carga de boot.js, config.js, app.js y site.js. En Qt WebEngine, con y sin los scripts locales, el ancho de la página quedó dentro de 320, 390, 768 y 1366 píxeles. En móvil se comprobó la apertura y el cierre del menú con JavaScript. No se modificaron los programas globales.

Dos pasadas del generador en la copia conjunta conservaron el HTML y dejaron una única entrada de esta dirección en el XML. El control de integración debe comprobar también el acceso desde Guías, el sitemap y el HTML que entrega Jekyll con las ramas vigentes. La prueba local no acredita la indexación en buscadores.
