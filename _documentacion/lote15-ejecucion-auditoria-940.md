# Lote 15 — ejecución de la auditoría #940

## Hallazgo atendido

Se atendió la fila 78 del inventario #940: los metadatos del artículo de Marek daban prioridad a «signos y prevención», mientras el H1 y el `Article.headline` identifican el tema como «parálisis y tumores en gallinas». La página afectada es [Enfermedad de Marek en gallinas](https://granjarentable.com/blog/enfermedad-marek-gallinas.html).

Se alineó únicamente `titulo_seo` en `_articulos/2026-11-01-enfermedad-marek-gallinas.md` y sus salidas visibles de título en `blog/enfermedad-marek-gallinas.html`: `<title>`, `og:title` y `twitter:title` ahora coinciden con el H1 y el `Article.headline` existentes: «Enfermedad de Marek: parálisis y tumores en gallinas». No se modificaron el texto clínico, las fuentes, el H1, el JSON-LD, la descripción, el canonical, `robots`, las imágenes ni los enlaces.

## Comprobaciones

La respuesta pública consultada el 23-12-2026 confirmaba el desajuste original: título HTML, Open Graph y Twitter mostraban «Enfermedad de Marek en gallinas: signos y prevención»; el H1 y el titular del artículo estructurado mostraban «Enfermedad de Marek: parálisis y tumores en gallinas». El canonical apuntaba al mismo artículo y la directiva era `index,follow`.

La comprobación local confirma que los tres títulos de metadatos ahora coinciden con el H1 y el titular estructurado. Se conservan el canonical `https://granjarentable.com/blog/enfermedad-marek-gallinas.html` y `robots=index,follow`.

El planificador completo del generador no llegó a producir una salida porque detectó cuatro imágenes ausentes referenciadas por noticias ajenas a este lote:

- `_noticias/2026-12-19-ayudas-salmonela-andalucia.md` → `img/blog/noticia-ayudas-salmonela-andalucia.webp`.
- `_noticias/2026-12-20-huevo-mexico-navidad.md` → `img/blog/noticia-huevo-mexico-navidad.webp`.
- `_noticias/2026-12-21-gripe-aviar-nuevas-zonas.md` → `img/blog/noticia-gripe-aviar-zonas-riesgo.webp`.
- `_noticias/2026-12-22-huevo-colombia-carton-barato.md` → `img/blog/noticia-huevo-colombia-carton.webp`.

El intento no escribió archivos. La salida HTML de Marek se mantuvo sincronizada de forma aislada, sin regenerar ni modificar otras páginas. Estos avisos no se corrigieron porque quedan fuera del hallazgo del lote y requerirían verificar cada recurso.

## Candidatos no duplicados y asuntos diferidos

- El artículo sobre alimentación de aves de edades mezcladas sigue en las PR #965 y #899; no se volvió a modificar.
- El artículo de errores al nacer pollitos sigue en las PR #925 y #899; no se volvió a modificar.
- Las PR #923 y #980 afectan a `enfermedades/marek.html`, una ficha distinta; no cubren el artículo de blog de esta entrega. La PR #990 solo afecta a `juegos.html` y su informe del lote 14. Ninguna de estas PR modifica los dos archivos de Marek de este lote.
- La posible fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida. No se ejecutó.

## Estado de la ejecución

El lote 15 atiende un hallazgo verificable y no duplicado. La auditoría #940 permanece abierta: este PR no declara cierre y no altera otros artículos ni páginas del sitio.
