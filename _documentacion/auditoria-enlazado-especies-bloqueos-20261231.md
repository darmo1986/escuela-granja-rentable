# Auditoría de enlazado de especies: bloqueos y siguiente candidata

**Corte:** 31-12-2026, 00:40 UTC.
**`main` remoto:** `8e9b27a71834fe1d1d0e6bca893299905bd4e315`.
**PR abiertas:** 357; #1262 y #1264 siguen abiertas y son documentales.

## Dictamen

No encontré una oportunidad de enlace a las guías/pilares de especie que esté libre de solape en ambos extremos. Los tres destinos de referencia indicados por el bloque propuesto en #1264 están tocados por PR abiertas. Aunque algunas fuentes relacionadas están libres, no añadí enlaces hacia destinos que también están en revisión. No se modificaron páginas, artículos ni `sitemap.xml`.

## Verificación

Contrasté el SHA de `main` con la API de GitHub y `git ls-remote`; coincidieron. Consulté las listas de archivos de las 357 PR abiertas, sin errores, y confirmé que el conjunto de PR abiertas permanecía igual al cierre de la revisión. Revisé el árbol remoto y el contenido de los tres destinos de referencia y de artículos relacionados; el análisis se limita a los archivos y enlaces presentes en ese `main`, sin datos de Search Console.

## Tabla de bloqueos en orden de prioridad

| Prioridad | Destino pilar | Estado del destino en PR abiertas | Fuentes relacionadas comprobadas | Estado de la fuente y decisión |
|---|---|---|---|---|
| 1. Ponedoras | `blog/gallinas-ponedoras.html` | Solapado por #24, #28, #30, #66 y #67. | El hub enlaza a `juntar-pollitas-gallinas-adultas`; su fuente es `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md`. En la versión de `main` no aparece ya un enlace a este destino. | La fuente no está tocada por PR abierta, pero el destino sí. **No editar ahora.** Es la primera candidata condicional tras liberarse el destino. |
| 2. Engorde | `pollos-engorde.html` | Solapado por #80, #805, #888, #925, #968, #973, #980 y #986. | Entre los artículos relacionados de engorde están `_articulos/2026-12-12-agua-pollos-engorde-bebederos-manejo.md` y `_articulos/2026-12-05-frio-pollos-engorde-calor-manejo.md`. `_articulos/2026-11-27-peso-pollos-engorde-seguimiento.md` ya enlaza al destino mediante `../pollos-engorde.html`. | Las dos primeras fuentes tienen solape con #923 y #925; la tercera ya enlaza y, además, está en #899, #1025 y #1217. **No añadir un enlace duplicado ni editar fuentes bloqueadas.** |
| 3. Codornices | `blog/criar-codornices-desde-cero.html` | Solapado por #66 y #67. | La fuente del artículo es `_articulos/2026-11-09-criar-codornices-desde-cero.md`; otras lecturas relacionadas incluyen `_articulos/2026-12-07-huevos-codorniz-recoger-limpiar-conservar.md`. | La primera está en #66, #287 y #805; la segunda, en #529, #574, #696, #923 y #925. El destino también está bloqueado. **No editar.** |

Las PR #1262 y #1264 se incluyeron en la comprobación general; ninguna modifica estas fuentes candidatas o destinos porque ambas son únicamente documentales. Que se fusione o cierre una PR no despeja por sí solo los demás solapes del mismo archivo: habrá que reevaluar los extremos en ese momento.

## Siguiente bloque propuesto (no ejecutado)

Después de que se resuelvan las PR que tocan `blog/gallinas-ponedoras.html`, volver a comprobar `main`, todas las PR abiertas y el contexto del artículo `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md`. Si el enlace sigue ausente y ambos extremos están libres, ejecutar solamente ese enlace contextual hacia la guía de ponedoras. Si ya existe o deja de ser apropiado, pasar a la siguiente fuente de ponedoras; después revisar engorde (sin repetir el enlace que ya existe en el artículo de seguimiento de peso) y, por último, codornices. No se ejecutó ninguna de esas mejoras en este tramo.
