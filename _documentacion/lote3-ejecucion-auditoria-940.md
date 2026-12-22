# Ejecución de la auditoría #940 — Lote 3

**Base:** `origin/main` en `f3577c7ac426dcb5572e7c6765d69b3517b623c9`
**Rama:** `audit/lote3-contenido-pobre-20261222`
**Alcance:** siguiente bloque aplicable de #940, únicamente sobre páginas de `main`. No se modifican los PR #941, #943 ni otros PR abiertos. No se toca la posible fusión editorial.

## Acción aplicada

| Hallazgo de #940 | Cambio | Fuente y límites |
|---|---|---|
| `pollos/ross-708.html` — contenido pobre, severidad media: la tabla de objetivos estaba acompañada por una orientación de manejo general y limitada. | Se reemplazó el párrafo vago de cuidados por un resumen de observación ambiental y conducta, se añadió la fuente [4] y se actualizó `dateModified` del JSON-LD a `2026-12-22`. No se cambiaron los valores de la tabla, títulos, metadescripción, imagen ni enlaces existentes. | [Aviagen, Ross Broiler Management Handbook 2025](https://aviagen.com/assets/Tech_Center/Ross_Broiler/Aviagen-ROSS-Broiler-Handbook-EN.pdf). El manual indica medir temperatura y humedad relativa al menos dos veces al día durante los primeros cinco días y diariamente después; recomienda contrastar sensores automáticos con un termómetro convencional y observar la distribución/conducta de los pollitos. El texto aclara que son pautas generales para broilers Ross, no objetivos ni instrucciones específicas de Ross 708, y recoge la advertencia del manual sobre sus límites y variabilidad entre lotes. |

## Revisión del orden prioritario y diferidos

- **Ponedoras:** no se duplican acciones de #941 ni #943. En `main`, el generador de publicación ejecuta `blog/generar.py` sobre `_articulos/` antes de construir el sitio. Se comprobó en una copia temporal que el generador termina correctamente y produce la versión actual de `ajo-cebolla-gallinas-limites` desde su fuente Markdown, que ya limita la orientación, enlaza estudios y evita convertirlos en una receta para el bebedero. Por ello no se copió HTML prerenderizado ni se reabrieron afirmaciones ya revisadas en esa fuente. El hallazgo de calcio/grit está cubierto por el PR #943 abierto y no se repite.
- **Ponedoras pendientes:** `blog/alimento-casero-vs-balanceado.html`, `blog/cascara-huevos-blandos-rotos.html`, `blog/gallinas-solo-maiz.html`, `blog/mezclar-pienso-maiz-proporciones.html` y `blog/yema-naranja-que-darles.html` requieren cotejo afirmación–fuente antes de otro cambio. En particular, no se añadieron ni recomendaron proporciones, cantidades o efectos nutricionales nuevos; en cáscara y pigmentación hay varias cifras/afirmaciones cuya fuente debe comprobarse una por una. `blog/picaje-ponedoras.html` y `blog/sobras-cocina-gallinas.html` también permanecen pendientes de respaldo específico. El artículo sobre mezclas ya tiene una fuente Markdown con referencias técnicas y un ejemplo presentado como cálculo ilustrativo, pero se deja el cambio para cuando se hayan cotejado los valores citados con sus documentos; no se modifica su HTML estático en este PR.
- **Engorde:** `pollos/arbor-acres-plus.html` queda cubierto por el PR #943 abierto y no se toca. `blog/cuanto-cuesta-criar-100-pollos-engorde.html` se difiere porque su título promete costes monetarios que requieren datos verificables y fechados; no se inventan precios. `pollos/cobb-500.html`, `pollos/indian-river.html` y `pollos/kuroiler.html` requieren verificar una guía de manejo pertinente o el estudio exacto antes de ampliar consejos, límites o cifras. La mejora de Ross 708 se basa en el manual oficial Ross general y expresa claramente que no es específica de esa línea.
- **Codornices:** `blog/criar-codornices-desde-cero.html` y `blog/cuidados-codornices.html` constan en #940 como «sin hallazgo/dejar»; no se cambian ni amplían sin una carencia concreta. Las rutas excluidas por #869 siguen diferidas hasta su publicación.
- **Fusión editorial:** `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` no se fusionan, redirigen ni reescriben; la decisión permanece en jefe maestro.

**La ejecución de #940 no queda agotada en este lote.** Los diferidos anteriores necesitan cotejo de fuentes, datos verificables o decisión editorial. La lista se limita a las filas priorizadas y relacionadas por #940; no implica que las demás acciones del inventario estén cerradas.

## Comprobaciones

- [x] Rama basada en `origin/main` actualizado; PR #941 y #943 consultados y dejados intactos.
- [x] Manual Ross 2025 localizado en el dominio oficial de Aviagen y consultado; el texto añadido conserva el alcance general y las limitaciones declaradas por el fabricante.
- [x] HTML parseado; JSON-LD válido, `dateModified` coherente y enlace al manual presente.
- [x] `git diff --check`.
- [x] El generador de publicación de `main` terminó correctamente en una copia temporal; solo se utilizó para comprobar la generación desde Markdown, sin copiar salidas globales ni modificar otras páginas.
- [x] No se consultó Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.

La fusión de este PR corresponde a jefe maestro.
