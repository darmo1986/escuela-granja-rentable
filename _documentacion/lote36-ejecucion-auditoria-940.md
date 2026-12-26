# Auditoría #940 — lote 36: coriza infecciosa con fuentes

**Fecha:** 25 de diciembre de 2026
**Rama:** `audit/lote36-coriza-con-fuentes-20261225`
**Base revisada:** `origin/main` (`2d17c313`)

## Hallazgo elegido

Se atendió la fila 62 del inventario #940: `blog/coriza-infecciosa-moquillo-ojos.html`, severidad media, acción «mejorar». El hallazgo señalaba afirmaciones veterinarias sin referencias identificables. Se confirmó que la URL existe en `origin/main` y no figuraba en los cambios de las PRs de los lotes 1–35 revisadas para evitar duplicar una corrección.

Se priorizó porque trata una enfermedad respiratoria de pollos y el Manual MSD describe posibles efectos en consumo y producción de huevos; además, la fuente delimita qué puede afirmarse sobre codornices. La fila 62 es una intervención individual, no un cierre de la auditoría.

## Archivos y cambios

- `_articulos/2026-12-08-coriza-infecciosa-moquillo-ojos.md`: reescritura orientativa, referencias enlazadas, distinción entre signos y diagnóstico, observación a distancia y derivación veterinaria. Incluye que la coriza descrita afecta a pollos y que los reportes en codornices podrían corresponder a cuadros similares causados por otra bacteria.
- `blog/coriza-infecciosa-moquillo-ojos.html`: salida regenerada únicamente para la URL objetivo.
- Se añadió `sin_promociones: true`; no se incorporaron elementos comerciales.
- Se retiraron el diagnóstico sugerido por el olor, plazos fijos y otras afirmaciones no respaldadas, así como indicaciones de separación, limpieza, cambios de agua/calzado, tratamientos y vacunación. No se trasladaron protocolos de las fuentes ni se añadieron dosis, periodos de aislamiento o calendarios.
- Se reemplazó la referencia a la fotografía de codorniz que no correspondía con el texto por una imagen local ya existente de gallinas. El alt y la nota la identifican como fotografía contextual, no como un caso diagnosticado. El WebP principal mide 1200×675 y la variante Open Graph 1200×630; no se añadieron imágenes externas ni nuevos archivos de imagen.
- Se enlazaron las páginas internas de micoplasmosis, bronquitis infecciosa y el hub de enfermedades.

## Fuentes verificables

1. [Manual de veterinaria de MSD — Coriza infecciosa](https://www.merckvetmanual.com/es-us/aves-de-corral/coriza-infecciosa/coriza-infecciosa), revisión completa y actualización de septiembre de 2024. Se usó para agente causal, signos descritos, transmisión, diagnóstico diferencial, confirmación por PCR o cultivo y alcance respecto de codornices.
2. [Manual de veterinaria de MSD — Exploración física de las aves de traspatio](https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/exploraci%C3%B3n-f%C3%ADsica-de-las-aves-de-traspatio). Se usó únicamente para justificar la observación inicial a distancia y la derivación ante señales de urgencia.
3. [Texas A&M Veterinary Medical Diagnostic Laboratory — Infectious coryza in chickens](https://tvmdl.tamu.edu/case-studies/infectious-coryza-in-chickens/), 12 de agosto de 2024. Corrobora etiología y diagnósticos diferenciales, y describe portadores tras la recuperación.

## Validaciones

- `blog.generar.planificar(root)`: **0 errores y 0 avisos**; se guardó solo el HTML objetivo.
- `git diff --check`: correcto.
- Se validaron los dos bloques JSON-LD (Article y BreadcrumbList), canonical, Open Graph y presencia de la imagen OG local.
- Los enlaces internos del cuerpo y de las tarjetas relacionadas resuelven a archivos existentes; el WebP principal y el OG están presentes y sus dimensiones/formato se verificaron.
- No se encontraron en la página los plazos, afirmaciones o instrucciones de manejo que se retiraron.
- No se ejecutó una compilación integral del sitio; el generador de artículos sí planificó sin errores ni avisos.

## Estado de la ejecución #940

No se declara agotada la auditoría ni se incluye documento de cierre: el inventario aún contiene otros hallazgos accionables y requieren su propio cotejo de fuentes. La fusión editorial de los dos artículos de ácaros sigue diferida y no se ejecutó. La revisión y eventual fusión de este lote corresponden a jefe maestro; esta rama se entrega como PR nueva contra `main`, abierta y sin fusionar.
