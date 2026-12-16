# Segunda revisión de los diez artículos del blog

16 de diciembre de 2026. Estos diez textos son distintos de las diez guías de equipos y escalas. El acta anterior conserva la fotografía de una base diferente. Para la revisión actual se usó el generador de categorías integrado con las guías autónomas y el bloqueo de la sección clínica.

Las actas detallan las consultas a originales, los pasajes respaldados solo por resúmenes o copias indexadas, las cuentas y las limitaciones de acceso.

- [Aportes, energía y masa de huevo](fuentes-posts-aportes.md)
- [Pollos de engorde, agua y cierre](fuentes-posts-pollos.md)
- [Puesta, peso e incubación de codorniz japonesa](fuentes-posts-codorniz.md)
- [Cáscara y ventana de nacimiento](fuentes-posts-huevos.md)

Se cotejaron titulares y licencias declaradas en las nueve fichas de Wikimedia Commons y en la ficha del USDA en Flickr. Los archivos WebP ya estaban en el repositorio. La comprobación de créditos, medidas y carga no certifica por sí sola el historial de los recortes.

## Prueba de originales

El comando `python3 blog/pruebas/comprobar_originales.py` analiza los diez originales en memoria. Comprueba la especie, etiquetas, autoría, marcas de borrador, relación de fuentes, crédito y existencia de tres lecturas públicas por artículo. En esta pasada se contaron 14 tablas, 26 enlaces externos en los cuerpos y 30 relacionados. El control de enlaces de los contenidos no sustituye al cotejo documental.

En una copia local separada, se simuló la aprobación de estos diez artículos en memoria, manteniendo el resto en su estado original. El sitemap de la copia pasó de 605 a 615 con exactamente diez altas. No se necesitaron páginas adicionales de paginación. Cada título apareció una sola vez en su categoría y una sola vez en el buscador. Se comprobaron los datos estructurados de artículo y migas y las canónicas. Ninguna simulación se trasladó a las ramas.

Se abrieron diez previsualizaciones privadas en Qt WebEngine, con scripts locales y sin cargar servicios externos. La anchura del documento se mantuvo dentro de 320, 390, 768 y 1366 píxeles. En los diez casos se cargó la foto con anchura natural de 1200 píxeles y se mostraron tres tarjetas relacionadas. Falta la auditoría editorial antes de considerar cualquier alta real.
