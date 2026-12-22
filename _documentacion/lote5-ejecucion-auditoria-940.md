# Ejecución de la auditoría #940 — Lote 5

**Fecha:** 22 de diciembre de 2026
**Base:** `origin/main` en `ec91ce53` (incluye la fusión de #950).
**Rama:** `audit/lote5-contenido-pobre-20261222`
**Alcance:** siguiente mejora aplicable de engorde documentada en #940, sin duplicar los lotes #941, #943, #947 y #948. No se modifican las ramas ni los archivos de esos PR, `razas.html`, `sitemap.xml` ni componentes globales.

## Acción aplicada

| Hallazgo de #940 | Cambio | Fuente y alcance |
|---|---|---|
| `pollos/kuroiler.html` — contenido pobre, severidad baja: resultados de un estudio sin contexto suficiente sobre condiciones, límites y aplicación práctica. | Se identifican los resultados como procedentes de hogares rurales de cinco distritos de Uganda; se contextualizan edad y sexo de los pesos, el confinamiento inicial y la crianza posterior bajo búsqueda de alimento; se informa que la diferencia de supervivencia observada no fue estadísticamente significativa (p=0,327); se evita presentar esos resultados como resistencia a enfermedades o como garantía general. La preferencia de sabor queda delimitada a las 76 personas encuestadas. Se sustituyó una afirmación de compra a un proveedor por los límites que sí permite afirmar la fuente. Se actualizó `dateModified` en Article JSON-LD. | Sharma J. et al., “Higher weight gain by Kuroiler chickens than indigenous chickens raised under scavenging conditions by rural households in Uganda”, *Livestock Research for Rural Development* 27(9), 2015: [estudio primario](https://www.lrrd.org/lrrd27/9/shar27178.html). No se trasladaron los conteos totales de aves por sexo debido a discrepancias entre las cifras reproducidas en el resumen y las figuras del artículo. No se añadieron recomendaciones sanitarias, edades de vacunación, dosis, precios ni normas. |

## Pendientes agrupados

La auditoría #940 **no queda cerrada**. Esta lista mantiene los asuntos concretos pendientes que ya estaban anotados en el documento base y en los informes de los lotes anteriores; no representa una nueva revisión exhaustiva de las 205 rutas.

### Necesita fuente o cotejo verificable

- **Ponedoras:** `blog/cascara-huevos-blandos-rotos.html` requiere cotejo de sus afirmaciones, cifras y sugerencias; `blog/yema-naranja-que-darles.html` necesita respaldo para las afirmaciones sobre pigmentación y cualquier cantidad sugerida; `blog/picaje-ponedoras.html`, `blog/sobras-cocina-gallinas.html` y `blog/reposicion-descarte-tras-muda.html` requieren fuentes específicas para sus afirmaciones nutricionales, de seguridad o sanitarias. No ampliar estas páginas sin verificar cada afirmación.
- **Engorde:** `pollos/indian-river.html` necesita una fuente específica de manejo o debe limitarse a información verificable de una fuente general, claramente identificada como tal. `pollos/hubbard-redbro-ja57.html` conserva cuidados escuetos: en el Lote 1 solo se corrigió su descripción meta; falta evidencia específica para ampliar el manejo. `blog/cuanto-cuesta-criar-100-pollos-engorde.html` requiere datos de costes fechados y con base verificable; no añadir precios sin fuente.
- **Resto del inventario:** cualquier expansión de páginas de severidad menor, incluidas páginas funcionales o de colección, debe seguir la acción concreta y el motivo anotados en #940; no se deben añadir hechos solo para aumentar la extensión.

### Cambios presentados en PR abiertos, pendientes de revisión/fusión

- PR #943: calcio/grit y Arbor Acres Plus.
- PR #947: Ross 708.
- PR #948: Cobb 500.

No se modificaron ni se repitieron sus archivos. La revisión y eventual fusión corresponden a jefe maestro.

### Fusión editorial diferida

- `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html`: la posible fusión sigue pendiente de decisión editorial y cotejo del contenido. No se fusionaron, reescribieron ni redirigieron.

### Comercial/noindex excluido

- `blog/grandpas-feeders-comedero-pedal-guia.html`: se mantiene excluido de enlaces y de mejoras orientadas a promoción por estar marcado `noindex,follow` y contener material comercial/afiliado, según el registro del Lote 1. No se tocó.

### Otro / dejar sin acción

- `blog/criar-codornices-desde-cero.html` y `blog/cuidados-codornices.html`: #940 las marca «sin hallazgo/dejar»; no se forzó una mejora ni un enlace.
- `blog/coccidiosis-pollitos.html`: el Lote 1 no localizó en #940 una fila verificable con hallazgo y acción para esa URL; se mantiene fuera del alcance hasta encontrar una justificación precisa.
- Las páginas `blog/alimento-casero-vs-balanceado.html`, `blog/gallinas-solo-maiz.html` y `blog/mezclar-pienso-maiz-proporciones.html` ya tenían orientación y referencias en sus fuentes Markdown al revisar el Lote 4; no se duplicaron cambios.

## Comprobaciones del Lote 5

- [x] `git diff --check` sin errores.
- [x] Ficha Kuroiler parseada con `HTMLParser`; los dos bloques JSON-LD parsean correctamente con `json.loads`.
- [x] El enlace HTML visible apunta al estudio primario ya consultado.
- [x] Lista de archivos: únicamente `pollos/kuroiler.html` y este informe.
- [ ] No se ejecutó compilación integral del sitio; las validaciones de este lote se limitaron a la ficha, los datos estructurados, el enlace a la fuente y el diff.
- [x] Sin acceso a Search Console, sin inicio de sesión de Google y sin solicitud de AdSense.

La fusión de este PR corresponde a jefe maestro.
