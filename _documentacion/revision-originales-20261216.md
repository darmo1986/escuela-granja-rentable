# Diez originales de avicultura · revisión del 16 de diciembre de 2026

Base de lectura de #652 en `2ffd333eb7dc`. Se conservan la clasificación y sus pruebas. Los diez originales tienen `borrador: true` y `noindex: true`. El generador normal los omite. La vista previa local también prescinde de publicidad y enlaces comerciales en el artículo.

## Fuentes y cálculos revisados

El [inventario de los diez casos](diez-articulos-avicultura-20261216.md) identifica sus imágenes. Cada control incluye el enlace del cuerpo, el apartado o resumen consultado y los límites de la interpretación.

- [Energía, aminoácidos y conversión por masa y docena](fuentes-posts-aportes.md) · 7 referencias.
- [Cierre del lote, consumo de agua y ventana de nacimiento](fuentes-posts-pollos.md) · 7 referencias.
- [Puesta, peso e incubación de codorniz japonesa](fuentes-posts-codorniz.md) · 9 referencias.
- [Resistencia y roturas de la cáscara](fuentes-posts-huevos.md) · 3 referencias.

Se cotejaron 26 enlaces técnicos en los cuerpos. Para Song, Adedokun, Kang, Mertens e Hyánková y Starosta se usó el resumen, sin atribuirles conclusiones sobre datos no disponibles. Las actas distinguen los ejemplos de Granja Rentable de las mediciones de terceros. La validación de fuentes e imágenes no implica revisión académica externa.

## Comprobaciones reproducibles

Ejecutar `python3 -B blog/pruebas/comprobar_originales.py` en la copia del borrador. Comprueba los diez originales, las tablas, la presencia en actas de los destinos externos de cada texto, los relacionados y la exclusión de la salida pública. Las pruebas de vista previa se ejecutan en memoria.

Las cinco guías de equipos ya presentes en esta propuesta son material separado. Se conservan con `noindex`, sin tarjetas nuevas ni altas en el XML, y sin saltos a rutas de #655 o #660 que aún no existen en su base. Para comprobar los destinos internos, ejecutar `python3 -B blog/generar.py` y después `python3 -B blog/pruebas/comprobar_serie_profesional.py --integrada`. Las notas históricas sobre esas guías no constituyen una nueva revisión de sus referencias.

Quedan pendientes la auditoría editorial de los originales y la aprobación independiente de las guías. Cualquier cambio de la base requiere repetir las pruebas. No se ha habilitado publicación ni solicitado indexación.
