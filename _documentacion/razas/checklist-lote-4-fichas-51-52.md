# Checklist de integración — lote 4 (fichas 51–52)

**Rama:** `razas/lote-4-fichas-51-52-20261220`
**Revisión de fuentes y licencias:** 2026-12-20
**Base:** `origin/main` (`888ff60f`)
**Matriz:** PR #843, filas 51–52.
**Origen textual:** borradores localizados en `/tmp/granja-fichas-audit/zip/granja-rentable-fichas/` dentro de `fichas-06-52.zip`.

## Controles por ficha

| N.º | Página | Verificación y decisiones |
|---:|---|---|
| 51 | `razas/codorniz-china-pintada.html` | Borrador `51-codorniz-china-pintada.md` disponible. ITIS confirma `Synoicus chinensis` como nombre válido y marca la combinación anterior `Coturnix chinensis` como inválida por combinación posterior; se conserva el nombre usado por fuentes que todavía emplean esa combinación. Datos biológicos citados desde Animal Diversity Web; las condiciones de incubación del estudio se identifican como experimentales, no como protocolo universal. Fotografía de Quartl en Commons; CC BY-SA 3.0 confirmada en la página original; sin modificación local. Enlace a la guía de codornices ponedoras acompañado de una nota explícita: la guía corresponde a codorniz japonesa y sus datos no se extrapolan a esta especie. |
| 52 | `razas/colin-de-virginia.html` | Borrador `52-colin-virginia.md` disponible. Se cotejaron los datos biológicos con USDA Forest Service y Cornell Lab; BOE consultado con actualización publicada el 2026-10-19; MITECO consultado como inventario técnico. **Corrección de precisión:** el borrador describía la clasificación MITECO como “reproducción ocasional”; el documento sitúa a `Colinus virginianus` en su tabla 5 de especies de categoría E que podrían llegar a establecerse, no en la tabla 4 de reproducción ocasional. La página refleja la tabla y limita expresamente el alcance histórico del inventario. La ausencia en el catálogo del RD 630/2013 se presenta con la cautela de que no concede autorización para tenencia/cría/transporte. Fotografía de Matt Tillett en Commons; CC BY 2.0 confirmada. Commons muestra un ajuste de niveles de luz/color por MPF en el historial; la página lo declara y no modifica la imagen. |

## Verificación de imágenes

- Ficha 51: [archivo original de Commons](https://commons.wikimedia.org/wiki/File:Coturnix_chinensis_qtl1.jpg), Quartl, CC BY-SA 3.0. Se incluye atribución, enlace a la ficha y a la licencia, e indicación de que no se modificó.
- Ficha 52: [archivo original de Commons](https://commons.wikimedia.org/wiki/File:Colinus_virginianus_Chincoteague.jpg), fotografía de Matt Tillett, CC BY 2.0. La ficha menciona el ajuste de niveles de luz/color registrado en Commons por MPF; no se modificó localmente.
- Ambas licencias permiten reutilización con atribución y, para la 51, condición ShareAlike. No se incorporan imágenes sin licencia comprobable.

## Integración y revisión

- [x] Rutas, títulos y metadescripciones según matriz del PR #843.
- [x] Canonical, `robots`, JSON-LD, encabezado principal y fuentes visibles en ambas páginas.
- [x] Enlaces desde `razas.html`; sitemap con una entrada única por ficha y `lastmod` 2026-12-20.
- [x] Enlazado interno de ficha 51 a guía de codornices japonesas con distinción taxonómica; ficha 52 no se presenta como equivalente de codorniz de producción.
- [x] Sin llamadas comerciales, tienda, afiliados ni ebooks; sin afirmaciones de permiso legal ni pautas de producción derivadas de poblaciones silvestres.
- [ ] Revisión y fusión por jefe maestro. No fusionar desde esta tarea.
