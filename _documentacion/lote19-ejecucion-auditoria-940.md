# Auditoría #940 — lote 19: sincronización del HTML de cáscaras

**Fecha:** 23 de diciembre de 2026 · **Rama:** `audit/lote19-cascara-huevos-20261223`

El lote 19 sincroniza el HTML publicado de `blog/cascara-huevos-blandos-rotos.html` con el manuscrito ya revisado en la PR #953. La acción corresponde al hallazgo de severidad media de la fila 53 del [inventario #940](auditoria-contenido-pobre-huerfanas-pre-adsense-2026-12-22.md). El [informe del lote 6](lote6-ejecucion-auditoria-940.md) ya registra la mejora del manuscrito; esta entrega no repite ese trabajo.

## Cambio aplicado

Se actualizó solo el HTML de la página. La descripción, los metadatos Open Graph y Twitter, el dato `dateModified` del esquema Article y el esquema FAQ ahora reflejan la versión del manuscrito revisada el 22 de diciembre de 2026. El índice de contenidos apunta a las secciones vigentes y el cuerpo contiene el texto, las citas y la sección Fuentes del manuscrito. Se conservaron el menú, la navegación, los banners compartidos, las tarjetas relacionadas, el pie y los demás archivos del sitio.

El HTML anterior mantenía un plan afirmativo de recuperación en 14 días, cifras y recomendaciones de calcio y partículas no respaldadas allí con referencias identificables, y una sección de productos con enlaces a la tienda. Esos elementos fueron retirados del cuerpo. La página actual distingue huevo sin cáscara, cáscara blanda, cáscara fina y roturas; presenta posibles asociaciones sin usarlas para diagnosticar un ave; y recomienda registrar el patrón y consultar al veterinario cuando corresponda. No se añadieron dosis, tratamientos, protocolos clínicos ni nuevas cifras.

La Circular 1255 de University of Georgia Cooperative Extension describe defectos de cáscara y factores posibles, incluidos edad, exceso de fósforo, alimento con moho o micotoxinas y agua salina; no permite atribuir la causa de un huevo individual a partir de su aspecto [1]. Mississippi State University Extension relaciona las cáscaras finas con factores de dieta, enfermedad o herencia [2]. El Manual MSD explica el papel de la vitamina D3 y ofrece contexto nutricional, además de describir alteraciones de la cáscara asociadas a bronquitis infecciosa [3] [4] [5]. Oregon State Extension describe alimento formulado para ponedoras y conchilla molida aparte para ciertos lotes, sin convertirla en pauta universal [6]. Utah State Extension aporta contexto sobre calidad del huevo y roturas por manipulación [7].

También se revisó una guía del gobierno de Manitoba sobre huevos de cáscara débil. Sus recomendaciones se limitan a ese contexto local y no se trasladaron al artículo [8].

## Orden y alcance de la ejecución

Este es el **siguiente bloque priorizado por impacto** dentro de los hallazgos aplicables: el HTML de la fila 53 seguía obsoleto aunque su manuscrito ya se había actualizado en la PR #953. No se modificaron sus ramas ni archivos; se tomó la versión ya fusionada del manuscrito como fuente.

La **fusión editorial de ácaros sigue diferida y documentada**. No se fusionaron ni modificaron `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html`. La ejecución de #940 no se cierra: quedan otros hallazgos por revisar y no se afirma que se hayan agotado las acciones aplicables.

## Verificación

- El índice contiene 11 anclas y todas apuntan a identificadores presentes en el HTML.
- La descripción estándar, Open Graph, Twitter y el esquema Article coinciden; el `dateModified` es `2026-12-22`.
- El esquema FAQ contiene cuatro preguntas y la sección Fuentes conserva las siete referencias del manuscrito.
- La sección editorial ya no contiene el plan de 14 días, las recomendaciones de productos ni enlaces a productos o tienda.
- Se preservaron sin cambios la navegación, las tarjetas relacionadas y el pie de la página.
- El análisis estructural con `HTMLParser` y `git diff --check` pasaron.
- La opción `--help` de `blog/generar.py` no muestra ayuda: ejecuta la generación integral. Sus salidas ajenas se restauraron o eliminaron después de revisar sus rutas. El cambio final se limita a esta página HTML y este informe; no se repitió una generación integral.
- No se consultó Search Console, no se inició sesión en Google y no se envió una solicitud de AdSense.

## References

[1]: https://fieldreport.caes.uga.edu/publications/C1255/a-dozen-egg-abnormalities-how-they-affect-egg-quality/ "University of Georgia Cooperative Extension, Circular 1255, A Dozen Egg Abnormalities"
[2]: https://extension.msstate.edu/publications/4-h-poultry-judging "Mississippi State University Extension, 4-H Poultry Judging"
[3]: https://www.msdvetmanual.com/es/aves-de-corral/nutrici%C3%B3n-y-manejo-ave-de-corral/necesidades-nutricionales-en-aves-de-producci%C3%B3n "Manual MSD, necesidades nutricionales en aves de producción"
[4]: https://www.msdvetmanual.com/es/aves-de-corral/nutrici%C3%B3n-y-manejo-ave-de-corral/deficiencias-de-vitaminas-en-aves-de-producci%C3%B3n "Manual MSD, deficiencias de vitaminas en aves de producción"
[5]: https://www.msdvetmanual.com/es/aves-de-corral/bronquitis-infecciosa/bronquitis-infecciosa-en-pollos "Manual MSD, bronquitis infecciosa en pollos"
[6]: https://extension.oregonstate.edu/catalog/pub/pnw477 "Oregon State University Extension, PNW-477, Feeding the Laying Hen"
[7]: https://extension.usu.edu/small-acreage-livestock/research/a-farmers-guide-to-egg-quality-safety-and-flock-health "Utah State University Extension, A Farmer’s Guide to Egg Quality, Safety, and Flock Health"
[8]: https://www.gov.mb.ca/agriculture/livestock/poultry/weak-shelled-eggs-and-your-small-flock-of-laying-hens.html "Manitoba Agriculture, Weak-Shelled Eggs and Your Small Flock of Laying Hens"
