# Fase 7 — Auditoría SEO técnica de la versión pública

**Corte: 20 de diciembre de 2026.** Las 306 URLs del sitemap público respondieron con HTTP 200 y contenido HTML. No hubo redirecciones. Las 306 tenían un H1; no se repitieron exactamente títulos ni metadescripciones. Una página carecía de canonical. [1] [2]

## Resultados del rastreo público

| Comprobación | Resultado | Lectura |
|---|---:|---|
| `robots.txt` y `sitemap.xml` | Ambos HTTP 200 | `robots.txt` permite el sitio, excluye `*.apk` bajo `/descargas/` y declara el sitemap. [2] |
| URLs del sitemap | 306 de 306 HTTP 200, HTML, sin redirección | No apareció un error HTTP entre las URLs listadas. |
| Metadatos | 306 títulos y descripciones presentes; cero duplicados exactos | No se cambiaron títulos por una regla mecánica de longitud. |
| Canonical | 305 coinciden con la URL del sitemap; uno ausente | `criaderos.html` no muestra canonical. El PR #810, aún abierto, propone añadirlo. [4] |
| H1 | 306 páginas con exactamente un H1 | No se detectaron páginas sin H1 o con H1 múltiples dentro del sitemap. |
| Directiva `noindex` | Ninguna | Ninguna URL listada contenía `noindex` en las cabeceras o metadatos revisados. |
| Enlaces contextuales desde páginas del sitemap | Tres páginas con cero enlaces entrantes fuera de navegación/pie | Son `/blog/alimentacion.html`, `/blog/salud.html` y `/cookies.html`. Las tres reciben enlaces comunes; no se clasifican como huérfanas. La página de cookies no necesita un enlace editorial. |

El CSV incluye una fila por URL, fecha de corte, `lastmod`, respuesta, canonical, H1, duplicados e inlinks desde páginas del propio sitemap. El rastreador es de solo lectura y no solicita imágenes, scripts ni hojas de estilo: [control completo por URL](./auditoria-seo-publicado-2026-12-20.csv) y [script reproducible](./auditar_seo_publicado.py).

## Diferencias entre el sitemap público y `main`

El sitemap público contiene 306 URLs. El `sitemap.xml` de `origin/main` contiene 302. Las cuatro URLs adicionales de producción existen y respondieron HTTP 200 durante el rastreo:

- `https://granjarentable.com/blog/gallina-clueca-quitar-cluequez.html`
- `https://granjarentable.com/blog/ventilacion-amoniaco-gallinero.html`
- `https://granjarentable.com/noticias/ayudas-salmonela-andalucia.html`
- `https://granjarentable.com/noticias/huevo-mexico-navidad.html`

La diferencia confirma que la versión pública y el snapshot actual de `main` no son idénticos. El PR #834, que añade generación post-build del sitemap global, sigue abierto; no se modificó. La revisión de fusión debe comprobar que el generador conserva todas las URLs publicadas que correspondan y recoge las páginas nuevas desde el artefacto del build. [3] [7]

Seis URLs del sitemap público no tienen `<lastmod>`: `blog/comprar-huevos-fertiles-envio.html`, `blog/cuantos-nidales-para-gallinas.html`, `datos-del-lote/`, `material-profesional/alimentacion-automatica.html`, `normativa-avicola/index.html` y `zona-academica-avicola/`. No se inventaron fechas. Añadirlas solo si el sistema de publicación conoce una fecha fiable.

## Metadatos que requieren una revisión editorial

Ocho títulos superan 60 caracteres y tres descripciones superan 160. Son señales de revisión, no errores automáticos ni límites de Google. El CSV conserva los textos y las longitudes pueden recalcularse sin reescribir todas las páginas.

Las descripciones públicas de la portada y de `/ebooks/` todavía contienen lenguaje de oferta comercial. Esta auditoría no modifica esos textos ni declara limpia la versión pública. La portada deberá revisarse en un PR específico de contenido, separado de los cambios de navegación ya abiertos. La coherencia legal y las páginas TSR permanecen fuera de alcance.

## PRs existentes que no se duplican

- El PR #805 cubre metadatos y enlazado interno en artículos prioritarios. [5]
- El PR #810 propone el canonical de `criaderos.html`. [4]
- Los PR #811–#820 cubren metadatos sociales y canonical/OG en páginas concretas.
- El PR #821 añade una página de comedero al sitemap. [6]
- El PR #834 incorpora generación automática post-build y pruebas del sitemap. [7]

Todos siguen pendientes de revisión; este informe no modifica sus ramas. Para avanzar el enlazado sin solapamiento, la siguiente entrega separada añadirá un enlace contextual desde la hoja de registro de puesta hacia la categoría de alimentación. La categoría de salud se deja para revisar después del PR #802 sobre enfermedades. [8]

## Alcance de esta revisión

Se inspeccionaron únicamente las URLs del sitemap público y los enlaces entre esas páginas. No se comprobaron destinos internos fuera del sitemap ni enlaces externos. No se rastrearon las 774 fuentes HTML de `origin/main`, no se generó un build Jekyll y no se inició sesión en Google. Los datos agregados de Search Console no se atribuyeron a URLs. No se solicitaron bytes de logos ni otros recursos binarios.

La auditoría no mide indexación de Google, calidad clínica/editorial ni preparación final para AdSense. No emite el veredicto de AdSense, que queda pendiente hasta terminar los trabajos en curso y la revisión de jefe maestro.

## Referencias

[1]: https://granjarentable.com/sitemap.xml "Sitemap público de Granja Rentable"
[2]: https://granjarentable.com/robots.txt "Robots público de Granja Rentable"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/main/sitemap.xml "Sitemap de origin main"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/810 "PR #810: canonical de criaderos"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/805 "PR #805: enlazado interno y metadatos"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/821 "PR #821: sitemap de comedero"
[7]: https://github.com/darmo1986/escuela-granja-rentable/pull/834 "PR #834: sitemap post-build"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/802 "PR #802: guía educativa de enfermedades"
