# Integración de los lotes de fichas #844, #846, #847 y #848

La secuencia recomendada entre estos cuatro PR es **#844 → #846 → #847 → #848**. Los cuatro siguen abiertos y GitHub los muestra individualmente como `MERGEABLE` frente a `main`; eso no garantiza que sus diffs se combinen sin conflicto entre sí. Los cambios concurrentes de cada lote en `razas.html` y `sitemap.xml` requieren revisión al integrar cada uno. [1] [2] [3] [4]

## Alcance de cada lote

| PR | Contenido añadido | Cambio en `razas.html` | URLs nuevas en sitemap |
|---|---|---|---:|
| #844 | 14 páginas para fichas 6–7 y 9–20 | Sección `fichas-lote-6-7-9-20`, después del bloque «Elige según tu objetivo» | 14 |
| #846 | 15 páginas para fichas 21–35 | Sección `fichas-lote-21-35`, insertada en el mismo punto que la sección de #844 | 15 |
| #847 | 15 páginas para fichas 36–50 | Sección `fichas-editoriales-otras-especies`, cerca del final, después del bloque de publicidad del Cobb 500 | 15 |
| #848 | 2 páginas para fichas 51–52 | Sección `fichas-editoriales-especies-silvestres`, en el mismo punto de inserción que la sección de #847 | 2 |

Los PR cambian 46 URL nuevas en total. La comparación de las líneas añadidas con `origin/main` no encontró URL repetidas entre esos cuatro lotes ni colisiones con el sitemap base. Los identificadores de las cuatro secciones también son únicos frente a `razas.html` en `main` y entre los cuatro PR. [1] [2] [3] [4]

## Conflictos previsibles

**`razas.html`:** #844 y #846 insertan sus secciones tras el mismo bloque, antes del mismo anuncio. Al integrar el segundo, Git puede marcar conflicto en ese punto. Conserva las dos secciones completas, una por lote, con sus IDs y enlaces distintos. #847 y #848 comparten el punto de inserción junto al bloque del Cobb 500. Al integrar el segundo, conserva ambos directorios editoriales, cada uno con su encabezado e ID. [1] [2] [3] [4]

**`sitemap.xml`:** #844 y #846 añaden sus URLs al final, después de la entrada de noticias y antes de `</urlset>`. #847 y #848 insertan sus URL cerca de la entrada `welsummer.html`, antes de `/pollos-engorde.html`. Cada pareja puede requerir resolución manual por inserciones en el mismo ancla. Mantén las 14, 15, 15 y 2 entradas nuevas respectivamente. No copies como si fueran nuevas las entradas de `valenciana-chulilla.html`, `welsummer.html` y `wyandotte.html`: en el diff de #847 y #848 son contexto existente, no líneas añadidas. [1] [2] [3] [4]

**Estado de GitHub:** `MERGEABLE` describe cada PR frente a la base actual de manera individual. No sustituye la comprobación de conflictos después de integrar otro lote. Vuelve a revisar la pestaña de conflictos y el diff combinado antes de cada fusión. [1] [2] [3] [4]

## Orden de integración y control después de cada fusión

1. **Integrar #844.** Confirma que `razas.html` tiene una sola sección `fichas-lote-6-7-9-20` con 14 destinos existentes. La nota del propio lote mantiene 1–5 pendientes y excluye la ficha 8. Comprueba que `sitemap.xml` contiene las 14 URL nuevas una sola vez.
2. **Integrar #846.** Si aparece conflicto, combina esta sección con la de #844 en el punto común y conserva ambos textos. Comprueba que `fichas-lote-21-35` mantiene sus 15 destinos. El sitemap debe acumular 29 URL nuevas entre #844 y #846, todas únicas.
3. **Integrar #847.** Conserva su sección `fichas-editoriales-otras-especies` con las categorías gallinas, patos, ocas y pavos. Comprueba los 15 enlaces a páginas existentes y añade sus 15 URL únicas en el sitemap. El total acumulado de los lotes queda en 44.
4. **Integrar #848.** Conserva aparte la sección `fichas-editoriales-especies-silvestres`; sus dos entradas son codorniz china/pintada y colín de Virginia, no razas domésticas. Comprueba que no desaparece la sección de #847 y que el sitemap termina con 46 URL nuevas acumuladas.

Después de cada fusión, valida que `razas.html` conserva el comparador de 61 fichas y no incorpora las páginas complementarias en ese comparador; que cada enlace nuevo tiene destino; que los IDs de las secciones siguen siendo únicos; y que el sitemap se puede parsear como XML, sin URL duplicadas y con `lastmod` para las páginas añadidas. Ejecuta también `git diff --check` y una vista previa de `razas.html` para detectar secciones partidas o ubicadas en el grupo equivocado.

## Coordinación con la resolución de la ficha 8

Los textos de #844 y #846 dicen que la ficha 8 permanece fuera mientras se aclara su denominación. El PR #851 ya propone resolverla como Gallina Pedresa y actualizar la página existente. Si #851 se integra, esa frase de los lotes dejará de describir el estado del directorio. No se han modificado las ramas de #844, #846, #847 ni #848; después de la integración, prepara una actualización documental pequeña de `razas.html` para retirar esa mención obsoleta, sin reconstruir los lotes. [1] [2] [5]

Este orden solo compara los cuatro PR solicitados. Antes de cada fusión, vuelve a comprobar si otra rama abierta está tocando `razas.html` o `sitemap.xml`.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/pull/844/files "PR #844, lote 1 parcial de fichas"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/846/files "PR #846, lote 2 de fichas"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/847/files "PR #847, lote 3 de fichas"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/848/files "PR #848, lote 4 de fichas"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/851 "PR #851, resolución de ficha 8 como Gallina Pedresa"
