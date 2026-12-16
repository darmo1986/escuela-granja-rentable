> Histórico del borrador anterior. Para el estado actual consulta el [acta de los diez originales](revision-originales-20261216.md).

# Equipos y saltos de escala · serie del 16 de diciembre de 2026

Las diez lecturas del listado de Juan se reparten entre tres borradores. Los otros diez originales Markdown de esta rama corresponden a otra propuesta. Conservan su estado de borrador, fuera del HTML y del sitemap, y quedan fuera de este recuento.

| Orden | Lectura | Ruta | PR |
|---|---|---|---|
| 1 | Silo y alimentación automática | `/material-profesional/alimentacion-automatica.html` | #653 |
| 2 | Clima y alarmas | `/material-profesional/clima-de-nave.html` | #657 |
| 3 | Líneas de bebederos | `/material-profesional/lineas-de-bebederos.html` | #657 |
| 4 | Recogida y clasificación de huevos | `/material-profesional/recogida-clasificacion-huevos.html` | #657 |
| 5 | Incubación por tandas | `/material-profesional/incubacion-por-tandas.html` | #657 |
| 6 | Equipos para codornices | `/material-profesional/equipo-codornices.html` | #657 |
| 7 | Decidir cuándo ampliar | `/granja-avicola-escalas/index.html` | #655 |
| 8 | Escalas de ponedoras | `/granja-avicola-escalas/gallinas-ponedoras.html` | #655 |
| 9 | Escalas de engorde | `/granja-avicola-escalas/pollos-engorde.html` | #655 |
| 10 | Escalas de codornices | `/granja-avicola-escalas/codornices.html` | #655 |

## Qué se comprobó y qué falta

- Las cinco páginas nuevas adaptan el original de clima y desarrollan bebederos, clasificación, incubación y equipamiento para codornices. Cada cálculo indica el supuesto y cada dato de catálogo enlaza a su fuente. El esquema de clima es original. No se asignan derechos sobre fotografías comerciales.
- La guía 2 remite al acta de maquinaria de #660. La 3 distingue el ámbito español de ponedoras y pollos. La 4 se limita al huevo de gallina. Las guías 5 y 6 distinguen plazas de catálogo, disponibilidad simultánea y rendimientos de ejemplo.
- Para probar juntas las diez lecturas se necesitan #653, #655 y #660. Ejecutar `python3 blog/pruebas/comprobar_serie_profesional.py --integrada` después del generador. El selector de #652 solo añade las lecturas con canonical válida y sin noindex, incluidas las bajas al cambiar el estado.
- Revisar con jefe maestro antes de publicar, probar los destinos reales de los enlaces en el país previsto, comprobar las vigencias jurídicas y los supuestos técnicos y decidir el enlace de entrada desde Guías. Mantener el bloqueo clínico separado. No se solicita rastreo ni se publica nada con esta entrega.
