# Ejecución de la auditoría #940 — Lote 1

**Fecha:** 22 de diciembre de 2026
**Base:** `origin/main` en `0907a6de`
**Alcance:** solo páginas publicadas en `main`; no se modifica la auditoría #940, las razas, el sitemap ni otros PR abiertos.

Los artículos del blog se mantienen en Markdown bajo `_articulos/`; `blog/generar.py` produce el HTML que se publica. Por eso los enlaces y metadatos de estos artículos se han cambiado en sus fuentes, no solo en los HTML generados. Hubbard es una página estática y su metadato se ajustó directamente en HTML.

## Acciones aplicadas

| Hallazgo de #940 | Cambio en este lote | Verificación |
|---|---|---|
| `blog/alimentacion.html` — huérfana, severidad baja; 0 enlaces editoriales (58 de chrome en el inventario). | En `_articulos/2026-11-07-leer-etiqueta-pienso-aves.md`, añadido un enlace editorial con el ancla **«Alimentación»** hacia `blog/alimentacion.html`. Es pertinente al artículo sobre lectura de etiquetas y distinto de su miga de pan. | El origen y el destino están en `origin/main`; la ruta relativa existe. |
| `blog/cuantas-gallinas-necesito-vivir-huevos.html` — huérfana, severidad media; sin entradas editoriales ni de chrome en el inventario. | En `_articulos/2026-11-03-cuantas-gallinas-para-30-huevos.md`, añadido un enlace contextual con el ancla **«la guía sobre cuántas gallinas hacen falta para vivir de los huevos»**. La frase diferencia los dos cálculos y no añade datos. | El origen y el destino están en `origin/main`; la URL no estaba enlazada en el archivo base. |
| `blog/salud.html` — huérfana, severidad baja; las 50 entradas registradas eran de chrome. | En `_articulos/2026-11-05-acaros-piojos-cama-humeda.md`, añadido un enlace editorial con el ancla **«Salud»**, junto a los recursos relacionados. | El origen y el destino están en `origin/main`; el enlace editorial es distinto de la miga de pan. |
| `blog/renovar-lotes-ponedoras-pollos-engorde.html` — metadatos débiles, severidad baja; el title/meta del HTML de referencia omitían «pollos de engorde» aunque el cuerpo trata ambas actividades. | En `_articulos/2026-10-29-renovar-lotes-ponedoras-pollos-engorde.md`, ajustados `titulo_seo` y `descripcion` para nombrar ambos ámbitos. El H1 (`titulo`), el cuerpo, el canonical y los enlaces no se cambian. El generador sincroniza las descripciones asociadas y el Article JSON-LD. | Title SEO: 46 caracteres; descripción: 117. Cargador de artículos reconoce el registro. |
| `pollos/hubbard-redbro-ja57.html` — contenido pobre y metadatos débiles, severidad baja; descripción terminaba con puntos suspensivos. | Sustituida la descripción truncada por una descripción concisa del alcance y límites de la ficha; sincronizada en `description`, Open Graph, Twitter y Article JSON-LD. | HTML parseable; no se alteran cuerpo, H1, canonical ni enlaces. Sin nuevos datos. |

## Diferidos y fuera de este lote

- **`blog/grandpas-feeders-comedero-pedal-guia.html`**: aunque #940 la marca como huérfana (severidad media), no se le añadió enlace. La página declara `noindex,follow` y contiene material comercial/afiliado; enlazarla contravendría las restricciones del encargo.
- **Primera ola de ponedoras pendiente de fuentes:** `blog/ajo-cebolla-gallinas-limites.html`, `blog/alimento-casero-vs-balanceado.html`, `blog/calcio-grit-gallinas-diferencias.html`, `blog/cascara-huevos-blandos-rotos.html`, `blog/gallinas-solo-maiz.html`, `blog/mezclar-pienso-maiz-proporciones.html` y `blog/yema-naranja-que-darles.html`. #940 señala cifras, afirmaciones o fuentes por revisar; no se añadieron hechos ni se reescribieron hasta contar con referencias verificables.
- **Posible fusión editorial aplazada:** `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html`. No se fusionaron ni redirigieron; requiere cotejo, preservación del contenido útil y decisión editorial del responsable.
- **Pollos de engorde:** `blog/cuanto-cuesta-criar-100-pollos-engorde.html`, `pollos/arbor-acres-plus.html`, `pollos/cobb-500.html`, `pollos/ross-708.html`, `pollos/indian-river.html` y `pollos/kuroiler.html` quedan para el siguiente lote: las observaciones de #940 requieren comprobar o aportar fuentes y contexto. En Hubbard solo se corrigió la descripción autosuficiente; no se amplió el manejo.
- **Codornices:** `blog/criar-codornices-desde-cero.html` y `blog/cuidados-codornices.html` quedan sin cambio. #940 no identifica un defecto accionable en esas fichas; su plan pide confirmación editorial y solo añadir enlaces pertinentes, no forzarlos sin razón concreta.
- **Otros hallazgos de severidad media para revisar con fuentes:** `blog/reposicion-descarte-tras-muda.html` (cifras y recomendaciones sanitarias sin referencias visibles) y `blog/sobras-cocina-gallinas.html` (afirmaciones de nutrición/seguridad y recomendación imprecisa sin referencias). Se difieren hasta poder revisar fuentes, sin inventar normas, precios ni recomendaciones clínicas.
- **`blog/coccidiosis-pollitos.html`** no se modificó: no se localizó una fila por URL con hallazgo y acción verificables en el documento #940 consultado. Se mantiene el límite de actuar solo sobre acciones justificadas en esa auditoría.

## Checklist de cierre

- [x] Rama creada desde `origin/main`; sin modificar #940 ni otros PR.
- [x] Cada edición corresponde a URL y acción documentadas en #940.
- [x] Los cuatro artículos Markdown modificados cargan como registros del generador.
- [x] Los tres destinos editoriales existen en `main`; las rutas relativas están comprobadas.
- [x] `git diff --check` sin errores.
- [x] Sin cifras, normas, precios, dosis ni afirmaciones nuevas.
- [x] Sin contenido comercial añadido; destino noindex/comercial expresamente excluido.
- [x] Sin cambios en `razas.html`, `sitemap.xml` ni componentes globales.
- [x] No se inició sesión en Google, no se consultó Search Console por URL y no se envió una solicitud de AdSense.
- [ ] **Compilación integral:** el generador no llegó a escribir el sitio porque la rama base ya tiene un error en `_articulos/2026-12-21-incubadora-casera-como-hacerla-y-que-funcione.md`: «cada imagen inline necesita un texto alt descriptivo». El archivo pertenece al artículo del tema 9 y no se ha tocado en este lote. Debe corregirse en su propio alcance; no se atribuye este fallo a los cambios de #940.

**Siguiente lote:** continuar con las revisiones de ponedoras que requieren fuentes y después con engorde y codornices, siguiendo el orden del #940. La posible fusión editorial permanece diferida a decisión del responsable.
