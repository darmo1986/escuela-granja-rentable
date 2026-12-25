# Cierre de la ejecución escalonada de la auditoría #940 — lotes 1–38

**Fecha de corte:** 25 de diciembre de 2026<br>
**Inventario de referencia:** [`auditoria-contenido-pobre-huerfanas-pre-adsense-2026-12-22.md`](auditoria-contenido-pobre-huerfanas-pre-adsense-2026-12-22.md)<br>
**Base de esta entrega:** `main`, commit `2d17c313b8c26595336a3429781a904d63fe20a6`<br>
**Estado de la PR del lote 38:** esta misma PR, abierta para revisión y sin fusionar.

## Alcance y resultado

Con este lote queda completada la **entrega de los 38 tramos** de la ejecución escalonada solicitada. Esto significa que los lotes de trabajo se han presentado en ramas/PR para revisión; **no significa que todas las correcciones ya estén incorporadas en `main` ni que el sitio haya quedado aprobado por AdSense**. La revisión y cualquier fusión corresponden a jefe maestro.

El inventario #940 comprende 205 rutas canónicas elegibles: 111 quedaron sin hallazgo accionable; 46 se clasificaron con severidad media y 48 con severidad baja. Las acciones recomendadas sumaban 88 mejoras, 4 enlaces, 1 fusión editorial y 112 casos para dejar como estaban. La diferencia entre rutas con hallazgo y acciones también refleja que una fila puede recomendar conservar la página; entre ellas está `concurso.html`, retirada/noindex. El inventario excluye los aliases, páginas de razas y rutas utilitarias indicados en su método. Estos recuentos son los del documento de auditoría, no una nueva medición del sitio.

## Registro de lotes 1–38

Los estados de las PR 1–37 se comprobaron en GitHub para este cierre. «Fusionada» indica estado de la PR, no una nueva aprobación de cada afirmación de la web. «Abierta» significa pendiente de revisión/fusión. No se fusionó ni se modificó ninguna PR previa en esta entrega.

| Lote | PR | Tema resumido | Estado al corte |
|---:|---:|---|---|
| 1 | [#941](https://github.com/darmo1986/escuela-granja-rentable/pull/941) | Enlaces editoriales y metadatos priorizados | Fusionada |
| 2 | [#943](https://github.com/darmo1986/escuela-granja-rentable/pull/943) | Mejoras en ponedoras y engorde | Fusionada |
| 3 | [#947](https://github.com/darmo1986/escuela-granja-rentable/pull/947) | Cuidados de Ross 708 | Fusionada |
| 4 | [#948](https://github.com/darmo1986/escuela-granja-rentable/pull/948) | Manejo de Cobb 500 | Abierta, mergeable |
| 5 | [#951](https://github.com/darmo1986/escuela-granja-rentable/pull/951) | Contexto de resultados de Kuroiler | Fusionada |
| 6 | [#953](https://github.com/darmo1986/escuela-granja-rentable/pull/953) | Fuentes para la guía de cáscaras | Fusionada |
| 7 | [#962](https://github.com/darmo1986/escuela-granja-rentable/pull/962) | Guía sobre color de yema | Abierta, mergeable |
| 8 | [#964](https://github.com/darmo1986/escuela-granja-rentable/pull/964) | Contenido con fuentes verificadas, incluida reposición tras la muda | Abierta, con conflicto de merge |
| 9 | [#965](https://github.com/darmo1986/escuela-granja-rentable/pull/965) | Alimentación de aves de edades distintas | Abierta, mergeable |
| 10 | [#982](https://github.com/darmo1986/escuela-granja-rentable/pull/982) | Ajo y cebolla | Abierta, mergeable |
| 11 | [#984](https://github.com/darmo1986/escuela-granja-rentable/pull/984) | Tres artículos de alimentación | Abierta, mergeable |
| 12 | [#985](https://github.com/darmo1986/escuela-granja-rentable/pull/985) | Picaje en ponedoras | Abierta, mergeable |
| 13 | [#987](https://github.com/darmo1986/escuela-granja-rentable/pull/987) | Calor tropical y amoníaco | Abierta, mergeable |
| 14 | [#990](https://github.com/darmo1986/escuela-granja-rentable/pull/990) | Metadatos sociales de juegos | Abierta, mergeable |
| 15 | [#991](https://github.com/darmo1986/escuela-granja-rentable/pull/991) | Metadatos del artículo de Marek | Abierta, mergeable |
| 16 | [#994](https://github.com/darmo1986/escuela-granja-rentable/pull/994) | Fuentes de Azolla | Abierta, mergeable |
| 17 | [#995](https://github.com/darmo1986/escuela-granja-rentable/pull/995) | Fuente sobre muda de ponedoras | Abierta, mergeable |
| 18 | [#998](https://github.com/darmo1986/escuela-granja-rentable/pull/998) | Respaldo para grit en ponedoras | Abierta, mergeable |
| 19 | [#1000](https://github.com/darmo1986/escuela-granja-rentable/pull/1000) | Sincronización del HTML de cáscara con su manuscrito | Abierta, mergeable |
| 20 | [#1003](https://github.com/darmo1986/escuela-granja-rentable/pull/1003) | Cuarentena de gallinas nuevas | Abierta, mergeable |
| 21 | [#1004](https://github.com/darmo1986/escuela-granja-rentable/pull/1004) | Guía de pollitos al nacer | Abierta, mergeable |
| 22 | [#1007](https://github.com/darmo1986/escuela-granja-rentable/pull/1007) | Gallinas criollas | Abierta, mergeable |
| 23 | [#1008](https://github.com/darmo1986/escuela-granja-rentable/pull/1008) | Leer la etiqueta del pienso | Abierta, mergeable |
| 24 | [#1011](https://github.com/darmo1986/escuela-granja-rentable/pull/1011) | Enlace a la guía de ingresos por huevos | Abierta, mergeable |
| 25 | [#1012](https://github.com/darmo1986/escuela-granja-rentable/pull/1012) | Plano funcional de gallinero | Abierta, mergeable |
| 26 | [#1017](https://github.com/darmo1986/escuela-granja-rentable/pull/1017) | Corral anti-depredadores | Abierta, mergeable |
| 27 | [#1018](https://github.com/darmo1986/escuela-granja-rentable/pull/1018) | Coste de criar 100 pollos | Abierta, mergeable |
| 28 | [#1021](https://github.com/darmo1986/escuela-granja-rentable/pull/1021) | Coste de mantener diez gallinas | Abierta, mergeable |
| 29 | [#1023](https://github.com/darmo1986/escuela-granja-rentable/pull/1023) | Coccidiosis en pollitos | Abierta, mergeable |
| 30 | [#1029](https://github.com/darmo1986/escuela-granja-rentable/pull/1029) | Registro de vacunación de ponedoras | Abierta, mergeable |
| 31 | [#1031](https://github.com/darmo1986/escuela-granja-rentable/pull/1031) | Imagen de laringotraqueítis | Abierta, mergeable |
| 32 | [#1033](https://github.com/darmo1986/escuela-granja-rentable/pull/1033) | Vacío sanitario con fuentes | Abierta, mergeable |
| 33 | [#1050](https://github.com/darmo1986/escuela-granja-rentable/pull/1050) | Botiquín con fuentes | Abierta, mergeable |
| 34 | [#1051](https://github.com/darmo1986/escuela-granja-rentable/pull/1051) | Buche con fuentes verificables | Abierta, mergeable |
| 35 | [#1052](https://github.com/darmo1986/escuela-granja-rentable/pull/1052) | Cojera en gallinas con fuentes | Abierta, mergeable |
| 36 | [#1054](https://github.com/darmo1986/escuela-granja-rentable/pull/1054) | Coriza infecciosa con fuentes | Abierta, mergeable |
| 37 | [#1055](https://github.com/darmo1986/escuela-granja-rentable/pull/1055) | Humedad de eclosión con fuentes | Abierta, mergeable |
| 38 | Esta PR | Enlace editorial entrante a la categoría Salud | Abierta, sin fusionar |

**Balance de revisión al corte:** cinco PRs previas fusionadas (#941, #943, #947, #951 y #953); 32 PRs previas abiertas; se presenta el lote 38 en esta nueva PR. La #964 permanece abierta con conflicto y requiere revisión/resolución por su responsable. Las demás PRs previas abiertas aparecían mergeable y no draft. Este estado puede cambiar después del corte; consultar GitHub antes de cualquier actuación.

## Hallazgo final: filas 169–171

- **Fila 169 — `blog/reposicion-descarte-tras-muda.html`, mejorar:** el lote 8 entregó la revisión con fuentes y retiró cifras/recomendaciones sin respaldo suficiente en la PR #964. No se repite ni se modifica aquí. La PR #964 sigue abierta y con conflicto de merge, de modo que la corrección está entregada para revisión pero no puede darse por incorporada a `main`.
- **Fila 170 — `blog/sacrificio-pollos-engorde-casa.html`, dejar:** el inventario no encontró hallazgo accionable. No se cambia.
- **Fila 171 — `blog/salud.html`, enlazar:** el inventario distinguía cero enlaces editoriales y 50 enlaces de navegación. Se añadió en el cuerpo de `blog/gallo-revision-salud.html` un enlace contextual a la categoría Salud, con destino relativo `salud.html`; se sincronizó el manuscrito `_articulos/2026-11-13-gallo-revision-salud.md` y el HTML publicado. No se añadió consejo sanitario ni afirmación factual nueva. Se mantuvo intacta la página destino y no se regeneró el sitio completo.

## Pendientes agrupados por motivo

### Requieren fuentes específicas antes de ampliar o afirmar

- En `blog/muda-gallinas-otono.html` (fila 129; PR #995) se incorporó una referencia identificable sobre muda, pero el informe de ese lote dejó expresamente sin respaldo específico las recomendaciones sobre cambiar la proteína de la ración, reducir el estrés, intervenir ante picaje o usar luz artificial durante la muda. Esas afirmaciones no se ampliaron; requieren fuentes que las sostengan antes de reescribirlas.
- Las mejoras entregadas para `pollos/indian-river.html` y `pollos/hubbard-redbro-ja57.html` están documentadas con las fuentes disponibles en la PR #964. Esa PR permanece abierta con conflicto; ambas páginas también aparecen en la PR #1026, ajena a la secuencia #940 y abierta para revisión. No se duplican ni se editan desde el lote 38; jefe maestro debe revisar cómo integrar las ramas y sus fuentes.
- Las afirmaciones no verificadas que se hayan excluido de otros lotes permanecen acotadas por lo expuesto en los informes individuales; no se rellenaron huecos con cifras, protocolos ni recomendaciones sin fuente. Los cambios correspondientes a costes, alimentación, sanidad y manejo que sí se presentaron siguen sujetos a revisión y fusión de sus PR, según el registro de lotes anterior.

### Decisión editorial diferida

- **Fusión potencial** de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html`: continúa diferida expresamente para revisión de jefe maestro. En los 38 lotes no se fusionaron, redirigieron ni reescribieron con ese propósito. Una fusión requiere decisión editorial conjunta, cotejo del solapamiento y selección de la URL canónica; no se toma por la mera existencia de la recomendación del inventario.

### No aplicable o sin cambio recomendado

- La fila 170 se deja tal cual porque #940 la clasificó «sin hallazgo».
- Las 111 filas sin hallazgo y las filas cuyo inventario recomienda «dejar» no se convirtieron en tareas de reescritura. `concurso.html` conserva su tratamiento de ruta retirada/noindex documentado en el inventario; no se intenta reactivar ni enlazarla como contenido editorial.
- Las rutas excluidas mecánicamente del inventario —aliases/redirecciones, páginas de razas y rutas utilitarias/transaccionales indicadas en #940— no se incorporan retrospectivamente a esta ejecución.

### Entregas pendientes de revisión o integración

- Al corte, cinco PRs de la serie constan fusionadas; las otras 33 entregas (lotes 4 y 7–38) están abiertas y sin fusionar. Entre ellas, la #964 presenta conflicto. Por tanto, la ejecución queda **cerrada en cuanto a entregas de los lotes 1–38**, pero la integración del contenido en `main` queda condicionada a la revisión y decisión de jefe maestro.

## Estado pre-AdSense

No se envió solicitud de AdSense, no se inició sesión en Google ni se consultó Search Console. Este cierre no certifica que el sitio esté aprobado, listo para solicitar AdSense o que cumpla actualmente todos los criterios de Google. Las correcciones de esta ejecución necesitan revisión, resolución de conflictos donde corresponda y fusión por jefe maestro antes de considerarse publicadas en `main`.
