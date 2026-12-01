# Recorrido de nidales — 30 de noviembre de 2026

## Estado previo

El piloto de bebederos (#87) fue fusionado y publicado el 12 de noviembre de
2026. El PR #119 se fusionó el 14 de noviembre. El borrador #214 seguía abierto
sobre una base antigua.

El 30 de noviembre se revisaron `main` en
`784366666ae41aaf1d85c4c99cef3d13f83e128b`, los PR abiertos y las páginas
publicadas. El 1 de diciembre se volvió a validar la rama sobre main\n`d2a9bb0e936e52a4351e8af65c7a20d941531e4b`, sin conflictos. Los enlaces entre\nlas dos guías y la comparativa ya se incorporaron
por otra vía en #269 y #273. Se eliminan del borrador esas partes superadas.

## Carencia conservada

La comparativa enlaza la ficha del nidal Hen’s Choice. Esa ficha todavía solo
permitía volver a la categoría de tienda y no ofrecía el regreso a las guías ni
a la comparación que contextualizan la elección.

El lote queda limitado a añadir, antes del bloque de compra y desde el
generador, enlaces a la guía de cantidad y colocación, la comparativa y el
apartado de huevos rotos. El bloque se restringe al ASIN `B0DLTMQJ77`.

No se cambian catálogo, descripción comercial, precio, disponibilidad,
valoraciones, imagen, crédito, vídeo, ebook, URL ni enlace comercial. Tampoco se
toca ni restaura el concurso retirado, sus páginas, clasificación, banners o
enlaces.

## Medición y fuentes

Las afirmaciones del bloque resumen contenidos ya publicados en las dos guías y
la comparativa. No se añade una afirmación comercial ni una prueba física.

Este checkout no ofrece acceso a Search Console, analítica de conversiones ni
informes de Amazon. No se atribuyen clics a ventas. Tampoco hay acceso verificable
a una cuenta y licencia de Envato desde este entorno, por lo que no se incorpora
una foto nueva.

## Validación

El comprobador de nidales exige los ocho enlaces del recorrido, el ancla de
huevos rotos, los metadatos básicos, los destinos locales, el bloque antes de la
compra y Amazon.com con `granjarentabl-20`. La regeneración de la tienda debe
conservar exactamente el bloque.

La revisión visual de la rama queda limitada por la imposibilidad de abrir una
vista previa local en el navegador disponible. El bloque usa la estructura
`t-bloque` ya publicada en las fichas y se valida su posición y estructura
HTML.

Borrador pendiente de aprobación de Pablo. Para revertirlo tras una eventual
fusión, revertir el commit del lote y regenerar la tienda.
