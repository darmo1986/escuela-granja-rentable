# Bloque 4 — sitemap, robots, canonicals y metadatos

**Corte de auditoría:** 27 de diciembre de 2026, 02:45–02:47 UTC
**Base de repositorio:** `origin/main` en `ee627ce8ec003963bdfaeb16fffbfaf6019edc0c`
**Alcance:** auditoría documental de solo lectura según el Bloque 4 del plan #1109. No se editaron páginas del sitio, `razas.html` ni `sitemap.xml`.

## Dictamen ejecutivo

**Estado del bloque: BLOQUEADO para dictamen final, con dos suspensos técnicos verificables y comprobaciones parciales aprobadas.** En el rastreo del sitemap público no se detectaron URLs de `origin/main` omitidas, respuestas distintas de 200, bloqueos robots, `noindex`, canonical múltiples/cruzadas ni duplicados exactos de los seis campos de texto medidos. Sin embargo, falta una canonical en `criaderos.html`, hay metadatos sociales ausentes y diferencias de texto por validar. Además, siguen abiertas PR técnicas que modifican sitemap, generador o páginas de canonicals. No se puede emitir aprobación global antes de que jefe maestro resuelva esas dependencias y se repita la comprobación sobre un `main` acordado.

## Checklist del Bloque 4

| Comprobación | Resultado | Evidencia y alcance |
|---|---|---|
| Cobertura de URLs de `origin/main` en el sitemap público | **APROBADO en esta comparación** | El sitemap de `origin/main` contiene 303 URLs; el sitemap público, 455. Las 303 están incluidas en público; hay 152 URLs públicas adicionales. No se observó ausencia de una URL perteneciente al sitemap local de `main`. Esto no demuestra que todas las URLs fuera del sitemap deban estar indexadas ni explica las 152 adicionales. [1–2] |
| GET, redirecciones y robots/noindex en las URLs públicas listadas | **APROBADO en la muestra auditada** | Las 455 URLs respondieron HTTP 200; no se observaron redirecciones ni cabeceras `X-Robots-Tag` con `noindex`. 450 declaraban `index,follow`; cinco no incluían meta robots y ninguna mostraba `noindex`. `robots.txt` permite `/` y solo excluye `/descargas/*.apk`; ninguna URL de las 455 coincide con esa regla. [2–3] |
| Consistencia de `lastmod` entre el sitemap del repositorio y el público | **SUSPENSO / pendiente de reconciliación** | Comparación por URL exacta: 109 de las 303 coincidencias tienen fechas distintas; 108 muestran una fecha pública posterior a la de `main` y una tiene una fecha vacía/no comparable. Ejemplos: `blog/gallinas-ponedoras.html` (main `2026-12-12`, público `2026-12-26`), `blog/pollos-de-engorde.html` (`2026-12-12` vs. `2026-12-21`), `blog/codornices-ponedoras-cuidados.html` (`2026-11-13` vs. `2026-12-21`) y `blog/alimentacion-pollos-engorde-fases.html` (`2026-11-07` vs. `2026-12-17`). Son discrepancias de estado entre fuentes, no prueba por sí sola de que una fecha sea incorrecta. El total se recalculó por `loc` exacta; no se usa el conteo posicional anterior. [1–2, 6–7] |
| Canonicals | **SUSPENSO parcial; final bloqueado** | De las 455 respuestas, 454 tenían canonical autorreferenciada, no hubo canonicals múltiples ni cruzadas dentro del conjunto auditado, y `criaderos.html` no tenía canonical. La PR #927, que modifica esa página y el generador, sigue abierta; el hallazgo debe retestearse tras resolverla. [2, 5] |
| Unicidad exacta de título y descripciones | **APROBADO en el conjunto extraído** | No se encontraron duplicados exactos en `<title>`, meta description, `og:title`, `og:description`, `twitter:title` ni `twitter:description`, contando cada campo por separado entre las 455 respuestas. Unicidad textual no demuestra por sí sola que cada texto sea fiel al contenido. [2] |
| Presencia de etiquetas sociales | **SUSPENSO parcial** | Faltaban `og:title`, `og:description` y `og:image` en seis URLs: `/app-gallinas/`, `/criaderos.html`, `/app-codornices/huevos/`, `/app-codornices/carne/`, `/datos-del-lote/` y `/zona-academica-avicola/`. Faltaban `twitter:title`, `twitter:description`, `twitter:card` y `twitter:image` en nueve: esas seis más `/ayudas/`, `/normativa-avicola/index.html` y `/material-profesional/alimentacion-automatica.html`. No son duplicados, pero sí omisiones que impiden aprobar cobertura social completa. [2] |
| Correspondencia entre título/meta description y OG/Twitter | **PENDIENTE de validación de fidelidad** | El cotejo textual actual encontró 4 diferencias `<title>`–`og:title`, 6 meta description–`og:description`, 1 `<title>`–`twitter:title` y 2 meta description–`twitter:description`. Por ejemplo, `curso.html` usa una variante de título social y `blog/cuantos-nidales-para-gallinas.html` resume la tabla en la descripción OG. Esas variaciones pueden ser resúmenes legítimos; no se clasifican como error semántico sin revisar contexto. Una extracción antigua mostraba concatenado el `<title>` de `material-profesional/alimentacion-automatica.html`, pero la reconsulta pública sin caché y el archivo de `origin/main` muestran el mismo título limpio: no se reporta ese defecto como vigente. [2] |
| Imágenes sociales y prioridad por especie | **PENDIENTE de revisión visual; no es fallo automático** | Se observaron 31 grupos de imágenes OG repetidas (144 páginas; 72 usan `img/og-default.jpg`) y 31 grupos Twitter (141 páginas; 69 usan ese recurso general). La portada genérica aparece también en los hubs de ponedoras y de pollos de engorde; el hub de codornices de postura usa imagen propia. La reutilización puede ser intencional, pero la fidelidad de cada imagen a la página requiere comprobación visual. [2] |

## Lectura prioritaria para enero

La cobertura técnica no mostró una omisión en el sitemap público de las URLs incluidas en el sitemap de `main`; sí dejó 152 URLs públicas que no existen en el archivo de `main`, por lo que debe identificarse si responden a contenido ya desplegado, ramas/PR en curso u otra diferencia de publicación. No se atribuye ese conjunto a una PR concreta sin una comparación posterior a las fusiones.

Para ponedoras, engorde y codornices, la discrepancia `lastmod` también aparece en guías prioritarias. Además de las cuatro URLs de ejemplo de la tabla, las fechas públicas difieren en `agua-gallinas-ponedoras-bebederos.html`, `agua-gallinas-ponedoras.html`, `alimentacion-gallinas-ponedoras.html`, `codornices-agua-bebederos.html`, `codornices-alimentacion-por-etapas.html`, `codornices-alojamiento-seguro.html`, `codornices-primeros-siete-dias.html`, `conversion-alimenticia-pollos-engorde.html`, `criar-codornices-desde-cero.html`, `cuidados-codornices.html`, `fotoperiodo-gallinas-ponedoras.html`, `mejores-razas-gallinas-ponedoras.html`, `nidos-gallinas-ponedoras.html`, `picaje-ponedoras.html` y `renovar-lotes-ponedoras-pollos-engorde.html`. La auditoría es global sobre las URLs públicas listadas; no usa Search Console ni permite inferir cuáles países —España, México, Perú, EE. UU., Argentina o Colombia— tienen más impresiones o clics.

## Dependencias y orden de revalidación

En la consulta a GitHub del 27 de diciembre, estas PR seguían abiertas y tocaban archivos relevantes; no se fusionó ni se modificó ninguna:

| PR abierta | Archivos/ámbito relevante | Qué revalidar después |
|---|---|---|
| [#927](https://github.com/darmo1986/escuela-granja-rentable/pull/927) | `criaderos.html`, `blog/generar.py`, pruebas y otras páginas con cambios de canonical/JSON-LD | Canonical de Criaderos y salida del generador; confirmar si el defecto observado se corrige. |
| [#929](https://github.com/darmo1986/escuela-granja-rentable/pull/929) | `blog/generar.py`, prueba de sitemap y `whatsapp/index.html` | Exclusiones y canonicals que dependen del generador; reconstruir y comparar el conjunto completo. |
| [#918](https://github.com/darmo1986/escuela-granja-rentable/pull/918) | `sitemap.xml` y páginas de legales/autoría | Reconciliar el sitemap después de la decisión de fusión; comprobar URLs añadidas y respuestas. |
| [#1020](https://github.com/darmo1986/escuela-granja-rentable/pull/1020) | Sitemap y generador/fuentes de fichas de engorde | Repetir comparación `lastmod`, con prioridad para fichas de pollos. |
| [#1118](https://github.com/darmo1986/escuela-granja-rentable/pull/1118) | `sitemap.xml`, fechas y fichas aviares | Repetir la comparación exacta de fechas y validar que los valores reflejen las ediciones verificadas. |
| [#1099](https://github.com/darmo1986/escuela-granja-rentable/pull/1099) | Tres artículos nuevos, índice del blog y `sitemap.xml` | Resolver la diferencia de URLs públicas adicionales y confirmar publicación/estados de cada URL. |
| [#1112](https://github.com/darmo1986/escuela-granja-rentable/pull/1112) | `blog/generar.py` y `noticias/index.html` | Revisar canonical y metadatos de Noticias tras incorporar sus cambios. |

El plan #1109 indica explícitamente que el dictamen queda bloqueado si #1020, #927 u otra PR técnica relevante continúa abierta. En consecuencia, aunque se adelantó la parte verificable, no se aprueba globalmente el Bloque 4 en este corte. Las PR documentales #1109, #1110, #1117 y #1119 también continúan abiertas; el nuevo informe usa una ruta distinta y la comprobación de archivos de las PR consultadas no encontró solape con `_documentacion/bloque4-sitemap-robots-canonical-metadatos-20261227.md`.

Orden práctico de comprobación —no de fusión—: resolver las PR de canonical y reglas del sitemap (#927, #929); después consolidar las modificaciones del sitemap y fechas (#918, #1020, #1118, #1099); revalidar Noticias tras #1112; y finalmente correr una única auditoría sobre el `main` resultante y el sitio público. Jefe maestro conserva exclusivamente la decisión de fusión.

## Qué queda para los bloques siguientes de enero

1. **Tras las fusiones:** repetir sitemap/GET/robots/canonicals sobre el nuevo `main`, sin comparar ramas mezcladas; registrar base SHA, fecha/hora y set de URLs.
2. **URLs:** explicar cada diferencia entre sitemap de `main` y público; revisar candidatos principales fuera del sitemap y confirmar si son alias, rutas retiradas o páginas publicables, sin asumir indexabilidad.
3. **Fechas:** recalcular `lastmod` por URL exacta después de #1020/#1118 y verificar las fechas de ponedoras, engorde y codornices contra cambios reales.
4. **Metadatos:** volver a medir duplicados, campos vacíos y diferencias OG/Twitter; revisar fidelidad manualmente en páginas principales y con prioridad por especie y países objetivo, sin convertir meras variantes de texto en fallos automáticos.
5. **Imágenes sociales:** comprobar visualmente que las imágenes propias o compartidas representen el tema de cada página prioritaria; distinguir imagen general de OG de una imagen temática incorrecta.
6. **Cierre:** emitir aprobado/suspenso/bloqueado por subcriterio solo después de la revalidación. Esta auditoría no cubrió exhaustivamente páginas fuera del sitemap ni indexación real en Google.

No se inició sesión en Google ni se consultó Search Console. **No se envió solicitud de AdSense**; esa decisión corresponde a Juan después de la re-auditoría final.

## Fuentes

1. [Sitemap de `origin/main` en el commit base `ee627ce8`](https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/sitemap.xml).
2. [Sitemap público](https://granjarentable.com/sitemap.xml) y páginas devueltas por HTTP durante el rastreo del 26–27 de diciembre de 2026.
3. [`robots.txt` versionado en el commit base](https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/robots.txt) y [versión servida](https://granjarentable.com/robots.txt).
4. [PR #1109 — plan y criterio del Bloque 4](https://github.com/darmo1986/escuela-granja-rentable/pull/1109).
5. [PR #927 — canonical de Criaderos y generador](https://github.com/darmo1986/escuela-granja-rentable/pull/927).
6. [PR #1020 — fechas del sitemap y fichas de engorde](https://github.com/darmo1986/escuela-granja-rentable/pull/1020).
7. [PR #1118 — fechas de sitemap y fichas aviares](https://github.com/darmo1986/escuela-granja-rentable/pull/1118).
8. [PR #918](https://github.com/darmo1986/escuela-granja-rentable/pull/918), [#929](https://github.com/darmo1986/escuela-granja-rentable/pull/929), [#1099](https://github.com/darmo1986/escuela-granja-rentable/pull/1099) y [#1112](https://github.com/darmo1986/escuela-granja-rentable/pull/1112), abiertas al momento de la consulta y pertinentes al sitemap, generador o metadatos de Noticias.
