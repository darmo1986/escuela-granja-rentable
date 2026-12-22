# Ejecución de la auditoría #940 — Lote 2

**Base:** `origin/main` en `407667b00eb2300e0067fce442d39aedf532f88a`
**Alcance:** solo páginas publicadas en `main`; rama nueva `audit/lote2-contenido-pobre-20261222`. El PR #941 y otros PR abiertos no se modifican. No se tocan los componentes comunes, el sitemap ni páginas de razas.

La auditoría #940 no clasificó ninguna página como severidad alta. Para este lote se eligieron dos mejoras de severidad media dentro de los grupos priorizados: una de alimentación de ponedoras y una ficha de pollo de engorde. Las dos se limitaron a puntos respaldados por fuentes técnicas verificadas.

## Acciones aplicadas

| Hallazgo de #940 | Cambio aplicado | Fuente y alcance |
|---|---|---|
| `blog/calcio-grit-gallinas-diferencias.html` — contenido pobre, severidad media: la orientación sobre cuándo ofrecer grit era genérica y sin respaldo específico. | En la fuente `_articulos/2026-11-07-calcio-grit-gallinas-diferencias.md`, sustituida esa orientación por la recomendación concreta de Oregon State: ofrecer grit insoluble al suministrar granos tipo *scratch*; si hay acceso al suelo, las aves suelen encontrar pequeñas piedras; la conchilla no sustituye al grit insoluble. No se añadieron cantidades ni dosis. | [Oregon State University Extension, PNW-477](https://extension.oregonstate.edu/catalog/pub/pnw477), consultada para confirmar el alcance exacto de la guía. |
| `pollos/arbor-acres-plus.html` — contenido pobre, severidad media: la orientación de manejo específica era escasa y podía confundirse el objetivo de rendimiento con una garantía. | Reemplazada la frase general de cuidados por una síntesis del manual de manejo Arbor Acres 2025: temas cubiertos, frecuencia de seguimiento ambiental durante los primeros días y advertencia del fabricante sobre las variaciones entre lotes. Añadida la referencia [4] al manual y actualizado `dateModified` del JSON-LD. | [Aviagen, Arbor Acres Broiler Management Handbook 2025](https://aviagen.com/assets/Tech_Center/AA_Broiler/Aviagen-AA-Broiler-Handbook-EN.pdf), consultado en el PDF oficial. Las frecuencias de comprobación citadas reproducen la guía; no se presentan como norma legal ni como promesa de resultado. |

## Diferidos y fuera de este lote

- **Ponedoras:** `blog/ajo-cebolla-gallinas-limites.html`, `blog/cascara-huevos-blandos-rotos.html`, `blog/picaje-ponedoras.html`, `blog/sobras-cocina-gallinas.html` y otras páginas de severidad media quedan para revisión con fuentes específicas. Aunque algunas ya muestran referencias, sus cifras o recomendaciones concretas requieren comprobar qué afirmación respalda cada fuente. No se retiraron ni ampliaron afirmaciones sin resolver esa trazabilidad.
- **Pollos de engorde:** `blog/cuanto-cuesta-criar-100-pollos-engorde.html` requiere supuestos de costes y precios verificables; no se inventaron importes. `pollos/ross-708.html` y las otras fichas de línea quedan para un lote posterior si se localizan referencias de manejo específicas. Arbor Acres es la única ficha de línea editada aquí.
- **Codornices:** `blog/criar-codornices-desde-cero.html` y `blog/cuidados-codornices.html` figuran en #940 como «sin hallazgo» y acción «dejar». No se añadieron cambios sin una justificación concreta.
- **Fusión editorial:** la posible fusión de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida a la decisión del responsable. No se fusionaron, redirigieron ni enlazaron con ese propósito.
- No se modificaron las oportunidades de enlazado del lote 1 ni archivos del PR #941. No se añadió contenido comercial, de tienda o de afiliación.

## Comprobaciones

- [x] Rama creada desde el `origin/main` actualizado.
- [x] Los dos cambios corresponden a filas de mejora de severidad media en #940.
- [x] El cargador reconoció `calcio-grit-gallinas-diferencias` como artículo fuente.
- [x] `pollos/arbor-acres-plus.html` parsea correctamente; el JSON-LD es JSON válido, la fecha de modificación coincide y el enlace al manual oficial está presente.
- [x] `git diff --check` pasó.
- [ ] **Compilación integral:** no se ejecutó. La carga global del generador sigue notificando un error ajeno a este lote en `_articulos/2026-12-21-incubadora-casera-como-hacerla-y-que-funcione.md`: «cada imagen inline necesita un texto alt descriptivo». No se modificó ese archivo.
- [x] No se inició sesión en Google, no se consultó Search Console y no se envió solicitud de AdSense.

La fusión editorial se mantiene aplazada. Los hallazgos que dependen de nuevas fuentes, cifras locales o decisión editorial quedan fuera hasta el siguiente lote.
