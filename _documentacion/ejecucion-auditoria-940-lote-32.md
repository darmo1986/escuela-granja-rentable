# Ejecución de la auditoría #940 — lote 32

**Hallazgo atendido:** fila 177 del inventario de contenido pobre, ruta `blog/vacio-sanitario-gallinero.html` (severidad media). El HTML publicado contenía plazos concretos para el vacío sanitario y pautas de limpieza/desinfección sin referencias identificables, mientras que el manuscrito actualizado ya presentaba una orientación prudente con fuentes oficiales.

## Cambios

- Se sincronizó `blog/vacio-sanitario-gallinero.html` con el manuscrito `_articulos/2026-11-28-vacio-sanitario-gallinero.md`, incluidos el título y la descripción social, la fecha de modificación del JSON-LD y el cuerpo del artículo.
- Se retiraron los intervalos de 7–14 y 15–21 días del HTML. Las fuentes consultadas no respaldan un plazo universal; el artículo ahora recomienda confirmar plazo, requisitos y autorización aplicables con el veterinario y el servicio sanitario local.
- Se añadieron referencias junto a las pautas pertinentes sobre limpieza, desinfección, secado, áreas compartidas, registros y respuesta ante sospecha sanitaria. No se añadieron dosis, protocolos clínicos ni diagnósticos.
- Se actualizó en el manuscrito `actualizado: 2026-12-24` y se marcó `sin_promociones: true`; la sincronización elimina del cuerpo del artículo los módulos y enlaces de tienda/promoción.
- Se conservaron la imagen, los enlaces generales de plantilla y las tarjetas relacionadas preexistentes. No se modificó el generador ni se persistieron otras salidas.

## Fuentes oficiales consultadas

1. **Canadian Food Inspection Agency (CFIA), National Avian Farm Biosecurity Standard**, apartados 2.1.2, 2.1.3 y 2.2.4: <https://inspection.canada.ca/en/animal-health/terrestrial-animals/biosecurity/standards-and-principles/national-avian-farm-biosecurity-standard>. Describe el período entre lotes, la reducción del riesgo mediante retiro de materia orgánica, limpieza y desinfección, la inclusión de áreas compartidas, medidas adicionales si no es posible vaciar una instalación y la respuesta ante morbilidad/mortalidad inusual o sospecha de enfermedad contagiosa. No fija un número universal de días.
2. **USDA APHIS, lista de control en español para limpieza y desinfección de recintos para aves**, páginas 1–2: <https://www.aphis.usda.gov/sites/default/files/2023-11/fsc-birds-checklist-cleaning-disinfect-sp.pdf>. Expone limpieza en seco y húmedo, aplicación del desinfectante conforme a su etiqueta y secado completo antes de volver a usar el recinto.
3. **OMSA/WOAH, Código Sanitario para los Animales Terrestres, capítulo 6.5**, apartados 6.5.5 y 6.5.6: <https://www.woah.org/fileadmin/Home/esp/Health_standards/tahc/current/chapitre_biosecu_poul_production.pdf>. Cubre registros de limpieza y desinfección, agua y equipos entre lotes, y controles previos a repoblar en circunstancias de riesgo.
4. **CFIA, guía de bioseguridad para pequeñas parvadas**, paso 4: <https://inspection.canada.ca/en/animal-health/terrestrial-animals/diseases/backyard-flocks-pet-birds>. Describe retiro de materia orgánica, limpieza previa a la desinfección y secado.
5. **SENASA Argentina, prevención de influenza aviar en aves de traspatio**: <https://www.argentina.gob.ar/node/503333>. Indica notificar ante sospecha y ofrece canales oficiales; el artículo limita la mención a consultar/notificar y no reproduce un protocolo clínico.

## Comprobaciones y alcance

- `blog.generar.planificar()` se ejecutó en memoria sin errores (499 salidas planificadas). Solo se persistió el HTML objetivo.
- La planificación para esta página ya no contiene los intervalos retirados ni secciones promocionales en el cuerpo.
- El diff se limita a este manuscrito, su HTML publicado y este informe del lote.
- No se incluye documento de cierre de #940: la auditoría no se declara agotada. La posible fusión editorial de los artículos de ácaros permanece diferida y no se modifica.
- Cambios entregados para revisión del jefe maestro; no se fusionan a `main` desde esta rama.
