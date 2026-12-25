# Ejecución de la auditoría #940 — Lote 11

**Base:** `origin/main` en `f058f4e6`
**Rama:** `audit/lote11-contenido-pobre-20261223`
**Alcance:** atender tres páginas de la primera ola de ponedoras señaladas como pendientes en el informe del lote 10. Solo se modifican sus fuentes Markdown, los HTML regenerados individualmente y este informe.

## Cambios aplicados

| Fila de #940 | Página | Resolución |
| --- | --- | --- |
| 43 | `blog/alimento-casero-vs-balanceado.html` | Se precisaron las referencias a Alabama Extension y Oregon State y se añadió University of Maryland sobre la complejidad de formular y mezclar raciones para aves de distintas edades y funciones. El artículo no propone una receta ni porcentajes. [1] [2] [3] |
| 90 | `blog/gallinas-solo-maiz.html` | Se retiró el ejemplo hipotético con 18 %, 8 % y 13 %, que podía confundirse con datos de composición. Se explica la dilución sin cifras inventadas y se citan Mississippi State, Minnesota, Oregon State y la ficha de composición de maíz de University of Kentucky. La fuente de maíz presenta 7,5 % de proteína cruda como promedio y advierte variación por variedad, lugar y año; el texto lo identifica como promedio, no como análisis del grano local. [4] [5] [6] [7] |
| 125 | `blog/mezclar-pienso-maiz-proporciones.html` | Se eliminó el ejemplo de cantidades 8 kg/3 kg y el resultado de 13,7 %, pues esos pesos no eran una proporción respaldada para una ración. Se explica la fórmula general de concentración de proteína para interpretar datos reales, se aclara que ese cálculo no evalúa el equilibrio completo y se remite a la etiqueta, análisis del ingrediente y revisión de un especialista. Alabama Extension desaconseja mezclar granos con alimento completo. [1] [3] [6] [8] |

No se añadió una pauta de alimentación ni una proporción de mezcla. En las tres fuentes se marcó `sin_promociones: true` para que la salida generada no incorpore banners o llamadas a ebooks de pago. No se modificaron plantillas ni componentes globales.

## Fuentes técnicas revisadas

Las guías de Alabama Extension y Oregon State Extension describen cómo los granos añadidos pueden desplazar o diluir nutrientes de una ración preparada. Alabama recomienda que el alimento completo para ponedoras sea la fuente principal y advierte de la complejidad de formular una mezcla casera. [1] [3] Oregon State también explica los límites de los suplementos de grano. [7]

University of Maryland Extension indica que formular y mezclar alimento exige cubrir los nutrientes de aves de distintas edades y funciones. [2] Mississippi State Extension desaconseja alimentar a las ponedoras con maíz como único alimento y describe el propósito de las raciones completas. [4] Minnesota Extension dice que maíz y avena como premio no aportan por sí solos todas las necesidades nutricionales. [5]

La ficha de University of Kentucky Extension caracteriza la composición del maíz como variable y publica valores promedio; no equivale al análisis de un lote concreto. [6] La guía de Kentucky sobre análisis garantizado explica que los valores mínimos de una etiqueta no son el contenido exacto de cada lote. [8]

## Pendientes y alcance de cierre

La ejecución de #940 **no está agotada** y este PR no es un documento de cierre. Quedan otras páginas de la primera ola de ponedoras y los bloques de engorde, codornices y restantes prioridades del plan #940 por revisar sin duplicar los PR ya presentados. La siguiente revisión de esa primera ola debe incluir `blog/calcio-grit-gallinas-diferencias.html` y `blog/cascara-huevos-blandos-rotos.html`, tras comprobar que siguen elegibles en `main`.

La posible fusión editorial entre `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue **DIFERIDA**. No se fusionaron, editaron ni redirigieron esos artículos.

## Generación y validación

- Las tres fuentes pasaron la carga del generador. Se regeneraron únicamente sus salidas HTML; no se escribió `sitemap.xml` ni otros HTML.
- En cada página se verificó un H1, canonical, `og:image`, fecha modificada, rutas de imágenes y textos alternativos no vacíos.
- Se comprobó que el HTML objetivo no contenga banners de ebooks, enlaces a `/ebooks/` ni precios o llamadas de compra.
- Se comprobó que el artículo de solo maíz ya no contenga el ejemplo hipotético y que el artículo de mezclas no presente cantidades o proporciones como receta.
- `git diff --check` pasó.
- La compilación integral sigue bloqueada antes de renderizar porque faltan imágenes de cuatro noticias y sus variantes OG en `main`: `img/blog/noticia-ayudas-salmonela-andalucia.webp`, `img/blog/noticia-ayudas-salmonela-andalucia-og.webp`, `img/blog/noticia-huevo-mexico-navidad.webp`, `img/blog/noticia-huevo-mexico-navidad-og.webp`, `img/blog/noticia-gripe-aviar-zonas-riesgo.webp`, `img/blog/noticia-gripe-aviar-zonas-riesgo-og.webp`, `img/blog/noticia-huevo-colombia-carton.webp` e `img/blog/noticia-huevo-colombia-carton-og.webp`. Para planificar las tres salidas aisladas se usaron archivos auxiliares temporales en el worktree; se retiraron inmediatamente y ninguno forma parte del diff.
- No se consultó Search Console, no se inició sesión en Google y no se envió una solicitud de AdSense.

## Referencias

[1]: https://www.aces.edu/blog/topics/farming/backyard-small-poultry-flock-management-series-feeding-the-laying-hen/ "Alabama Extension, Feeding the Laying Hen"
[2]: https://extension.umd.edu/resource/feeding-flock "University of Maryland Extension, Feeding the Flock"
[3]: https://extension.oregonstate.edu/catalog/pnw-477-how-feed-your-laying-hens "Oregon State University Extension, How to Feed Your Laying Hens"
[4]: https://extension.msstate.edu/agriculture/livestock/poultry/feeds-and-nutrition "Mississippi State University Extension, Feeds and Nutrition"
[5]: https://extension.umn.edu/agriculture/animals-and-livestock/poultry/raising-chickens-for-eggs "University of Minnesota Extension, Raising Chickens for Eggs"
[6]: https://poultry.extension.org/articles/feeds-and-feeding-of-poultry/feed-ingredients-for-poultry/cereals-in-poultry-diets/corn-in-poultry-diets/ "Poultry Extension, Corn in Poultry Diets"
[7]: https://smallfarms.oregonstate.edu/supplemental-feed-poultry "Oregon State University Extension, Supplemental Feed for Poultry"
[8]: https://publications.mgcafe.uky.edu/sites/publications.ca.uky.edu/files/ASC216.pdf "University of Kentucky Extension, Interpreting Poultry Feed Labels"
