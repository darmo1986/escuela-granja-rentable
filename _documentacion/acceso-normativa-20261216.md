> Histórico de trabajo. Para la revisión actual usa el [cotejo de fuentes directas](rebase-fuentes-normativa-20261216.md).

# Acceso a los documentos de normativa · 16 de diciembre de 2026

## Comprobación en navegador de las 26 fuentes iniciales

Abrieron 21 de 26 URL distintas en la sesión de revisión. Catorce de las diecisiete de las fichas iniciales y siete de las nueve incorporadas en las parciales. Se leyeron también los destinos de EUR-Lex, SENASA Perú y ChileAtiende que no se pudieron abrir en la primera herramienta. Su resultado anterior se conserva abajo para distinguir ambas comprobaciones. Ninguna comprobación de acceso demuestra por sí sola la vigencia legal, el cumplimiento de los requisitos ni la admisión de una solicitud.

| Ficha | Resultado en el navegador público | Alcance que queda por confirmar |
|---|---|---|
| Colombia · INVIMA | No se pudo establecer conexión. Sin código HTTP confirmado. | Añadida y abierta la [ficha oficial del ICA](https://www.ica.gov.co/normatividad/normas-ica/resoluciones-oficinas-nacionales/2014/2014r3651) para localizar la Resolución 3651. Volver a probar el enlace del texto completo. |
| Ecuador · Agrocalidad | HTTP 403. El buscador sí permitió leer el PDF de 38 páginas. | Añadida y abierta la [referencia del Registro Oficial](https://www.registroficial.gob.ec/tercer-suplemento-al-registro-oficial-no-698/). Identifica la resolución. Para los tramos se necesita el anexo de Agrocalidad. |
| El Salvador · MAG | HTTP 403 en esta sesión. El texto se recuperó en la consulta documental. | Volver a probar la ficha del servicio desde el país destinatario. |
| Costa Rica · SENASA | HTTP 403 en la página del CVO. | Reconfirmar la versión de F 01 y F 02 y los requisitos de la actividad concreta. |
| Guatemala · MAGA | El visor bloqueó la descarga 210 del Acuerdo Ministerial 131-2005, sin código HTTP confirmado. | Los tres formularios del mismo organismo abrieron. Reconfirmar también la versión de la norma. |

Las dos referencias alternativas son adicionales a las 26 comprobadas originalmente. No implican que el destinatario deba evitar los controles del portal. En Nicaragua se precisa que el documento del IPSA trata de la autorización de construcción y de la inspección del terreno.

## Expedientes pendientes fuera del HTML

- [Honduras, Panamá y República Dominicana](paises-centro.md)
- [Bolivia, Paraguay y Venezuela](paises-sur.md)
- [Cuba, Puerto Rico y Guinea Ecuatorial](paises-resto.md)

Se conservan para examen. Faltan, según el caso, el texto vigente, el ámbito por especie, el producto, la escala o la ventanilla de venta. Para Venezuela no se ha podido documentar una fuente oficial avícola suficiente. En ningún caso se debe convertir la ausencia de umbral en una exención.

## Primera lectura de los diez países antes de probar los enlaces en navegador

**16 de diciembre de 2026.** De 17 URL externas únicas en las diez fichas iniciales, se pudo leer contenido de 14. Dos de ellas tuvieron resultados intermitentes. En tres enlaces queda pendiente acceder al contenido de la página original. Ningún fallo permite afirmar por sí solo que el enlace esté roto.

Se extrajeron los destinos de los diez elementos `article` de `normativa-avicola/index.html` del borrador de #654. El informe excluye las tres fichas parciales y el resto de secciones. La huella SHA-256 del HTML revisado es `c27451199b514e2de3a4938742b4e002b2fd9407c59756e01dc347a9bae5bc22`.

La búsqueda web permitió abrir páginas o copias recuperadas por el buscador y consultar fragmentos pertinentes. «Leído» indica que se identificó el contenido que figura en la última columna. No se midieron códigos HTTP en origen ni se certifican disponibilidad actual, vigencia jurídica, aplicación por especie o integridad de los trámites.

| N.º | País | Fuente y URL que figura en el borrador | Fecha de consulta | Resultado | Alcance de la lectura |
| --- | --- | --- | --- | --- | --- |
| 1 | España | [BOE · RD 637/2021](https://www.boe.es/eli/es/rd/2021/07/27/637/con) | 2026-12-16 | Leído | Texto consolidado sobre granjas avícolas. Se localizó la definición de explotación reducida. |
| 2 | España | [BOE · RD 1086/2020](https://www.boe.es/eli/es/rd/2020/12/09/1086/con) | 2026-12-16 | Leído | Texto consolidado de higiene alimentaria. Se localizó el artículo 20 sobre suministro directo de productos primarios. |
| 3 | España | [BOE · RD 1027/2024](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-20403) | 2026-12-16 | Leído | Publicación del decreto español sobre comercialización de huevos. La URL remite al documento original. |
| 4 | España | [EUR-Lex · Reglamento Delegado (UE) 2023/2465](https://eur-lex.europa.eu/eli/reg_del/2023/2465/spa) | 2026-12-16 | Pendiente | La URL mostró una comprobación que requiere JavaScript. No se pudo leer aquí el reglamento. |
| 5 | España | [Gobierno de Canarias · Registro de Explotaciones Ganaderas](https://sede.gobiernodecanarias.org/sede/tramites/1111) | 2026-12-16 | Leído | Ficha de inscripción 1111. Contiene una referencia a la declaración para explotaciones avícolas de autoconsumo. |
| 6 | España | [Comunidad de Madrid · REGA](https://sede.comunidad.madrid/inscripciones-registro/registro-explotaciones-ganaderas) | 2026-12-16 | Intermitente | Se leyó la ficha de inscripción y la relación de especies, que incluye codornices. Los siguientes intentos fallaron en la herramienta. |
| 7 | Colombia | [INVIMA · Resolución ICA 3651 de 2014](https://normograma.invima.gov.co/normograma/compilacion/docs/resolucion_ica_3651_2014.htm) | 2026-12-16 | Leído | La compilación jurídica identifica la certificación de granjas avícolas de postura o levante. Queda fuera de esta comprobación el engorde. |
| 8 | Ecuador | [Agrocalidad · Resolución 0286](https://www.agrocalidad.gob.ec/wp-content/uploads/2024/11/Resolucion-0286_Instructivo-para-el-Registro-y-Certificacion-Zoosanitaria-de-Predios-Avicolas.pdf) | 2026-12-16 | Leído | PDF de 38 páginas. Se identificaron el número de la resolución y el encabezado del instructivo de registro y certificación zoosanitaria. |
| 9 | Perú | [SENASA · Reglamento del Sistema Sanitario Avícola](https://www.gob.pe/institucion/senasa/normas-legales/1050290-029-2007-ag-020-2009-ag) | 2026-12-16 | Pendiente | La página aparece en los resultados oficiales con ambos decretos, pero la herramienta no la abrió en los reintentos. |
| 10 | Perú | [SENASA · PRO-SCEE-05](https://www.senasa.gob.pe/senasa/wp-content/uploads/jer/SAN_AVI/PRO-SCEE-05_Autorizaci%C3%B3n%20de%20granjas%20av%C3%ADcolas%20y%20plantas%20de%20incubaci%C3%B3n_Rev01.pdf) | 2026-12-16 | Leído | PDF de 76 páginas. Se leyeron la portada y el objetivo de autorización de apertura y funcionamiento de establecimientos avícolas. |
| 11 | Argentina | [SENASA · Habilitación de granjas](https://www.argentina.gob.ar/servicio/habilitar-granjas-de-produccion-avicola-0) | 2026-12-16 | Leído | Ficha del trámite comercial. Menciona incubación, reproducción, carne y huevos de consumo. |
| 12 | Argentina | [Ministerio de Salud · Código Alimentario Argentino](https://www.argentina.gob.ar/salud/codigoalimentario) | 2026-12-16 | Leído | Se abrió el índice por capítulos. Para documentar una exigencia concreta falta identificar y leer su artículo. |
| 13 | Uruguay | [MGAP · Establecimientos avícolas](https://www.gub.uy/tramites/habilitacion-establecimientos-avicolas) | 2026-12-16 | Leído | Ficha de habilitación con una descripción del alcance del registro y de la solicitud ante la autoridad sanitaria. |
| 14 | Chile | [ChileAtiende · Ficha 172](https://www.chileatiende.gob.cl/fichas/172-autorizacion-sanitaria-de-alimentos) | 2026-12-16 | Pendiente | La herramienta no abrió la página HTML tras varios intentos. El PDF localizado por búsqueda se documenta por separado. |
| 15 | El Salvador | [MAG · Certificación sanitaria avícola](https://www.mag.gob.sv/certificacion-sanitaria-para-el-funcionamiento-de-granjas-avicolas/) | 2026-12-16 | Intermitente | El primer intento falló. Tras localizar la misma URL por búsqueda se leyeron la descripción y los requisitos generales. También abrió en el reintento directo. |
| 16 | México | [Secretaría de Economía · PLATIICA](https://platiica.economia.gob.mx/normalizacion/nom-159-ssa1-2016/) | 2026-12-16 | Leído | Ficha de catálogo de la NOM-159-SSA1-2016 sobre huevo y derivados. La página enlaza al DOF. No se cotejó el texto completo. |
| 17 | Estados Unidos | [FDA · Guía para pequeñas entidades](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/small-entity-compliance-guide-prevention-salmonella-enteritidis-shell-eggs-during-production) | 2026-12-16 | Leído | La guía en inglés remite a 21 CFR parte 118 sobre prevención de Salmonella Enteritidis en huevos con cáscara. No se revisó normativa estatal. |

## Propuestas para comprobar antes de cualquier sustitución

Las siguientes referencias se consultaron el 16 de diciembre de 2026. No se cambió ninguna URL de la web.

- **4. Unión Europea.** El [BOE reproduce el documento del DOUE correspondiente al Reglamento Delegado (UE) 2023/2465](https://www.boe.es/buscar/doc.php?id=DOUE-L-2023-81561). Se pudo leer el documento. Para una decisión sobre el texto aplicable habría que revisar también las modificaciones y correcciones.
- **9. Perú.** En los resultados oficiales se abrieron extractos del [DS 029-2007-AG en gob.pe](https://cdn.www.gob.pe/uploads/document/file/1182673/D.S.N_029-2007-AG20200802-1197146-4ao7e1.pdf?v=1596385079#page=1) y del [DS 020-2009-AG en SENASA](https://www.senasa.gob.pe/senasa/descargasarchivos/jer/SAN_AVI/DS%2520020-2009-AG.pdf#page=4). Se identificaron el reglamento y una modificación. Al repetir la apertura directa, el primer archivo no se recuperó y el segundo devolvió un PDF sin texto extraíble. Conservar como referencias para contraste manual.
- **14. Chile.** El buscador permitió leer el [PDF oficial de ChileAtiende de la ficha 172](https://www.chileatiende.gob.cl/fichas/172/1/pdf#page=1), fechado el 19 de febrero de 2026. Describe la autorización de instalaciones alimentarias. La apertura directa del PDF también falló al repetirla. Debe comprobarse en navegador antes de usarlo como alternativa.
