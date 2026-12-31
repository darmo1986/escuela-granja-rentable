# Reevaluación de bloqueos de enlazado interno tras la PR #1277

**Corte:** 31 de diciembre de 2026, 07:38 UTC
**Base verificada:** `origin/main` = `8e9b27a71834fe1d1d0e6bca893299905bd4e315` (coincide con `main` remoto).
**Resultado:** las tres parejas solicitadas siguen bloqueadas en al menos un extremo. No se ejecuta ningún enlace; esta entrega es solo documental.

## Método y cambios desde el corte anterior

Se comparó la lista de PR abiertas de las 07:36 UTC con la captura de las 06:37 UTC: el total pasó de 369 a 371; aparecieron #1277 y #1278, no se detectaron PR cerradas ni cambios de `head` en las PR comunes. Se completó el mapa de archivos de las 371 PR abiertas sin errores, incluyendo las dos nuevas. La revisión de rutas y enlaces directos se hizo contra el `main` indicado arriba; las seis rutas de las tres candidatas existen en esa base.

## Tabla actualizada de candidatas

| Orden | Pareja propuesta | Estado en `main` | Solape en PR abiertas | Dictamen |
|---|---|---|---|---|
| 1 · Codornices (#1277) | `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md` → `blog/codornices-ponedoras-cuidados.html` | No se encontró el enlace directo en la fuente; fuente y destino existen. | Destino en #870. La fuente no aparece en el mapa de archivos abiertos. | **Bloqueada:** un extremo afectado basta para no editar. |
| 2 · Ponedoras (#1265) | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html` | No se encontró el enlace directo en la fuente; fuente y destino existen. | Destino en #24, #28, #30, #66 y #67. La fuente no aparece en el mapa de archivos abiertos. | **Bloqueada:** esperar a que el destino quede libre y revalidar. |
| 3 · Engorde (#1267) | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html` | No se encontró el enlace directo en la fuente; fuente y destino existen. | Fuente en #771, #876, #1025 y #1202; destino en #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026 y #1118. | **Bloqueada:** ambos extremos tienen solapes abiertos. |

**Decisión del tramo:** ninguna pareja cumple la condición de que fuente y destino estén libres. No se editan páginas ni se intenta evitar los solapes mediante otro archivo.

## Siguiente propuesta concreta, no ejecutada

Tras reevaluar los tres bloqueos anteriores, proponer —solo cuando ambos extremos queden libres— un enlace contextual desde `_articulos/2026-12-21-codornices-incubacion-17-dias-temperatura-humedad-volteo.md` hacia `blog/codornices-primeros-siete-dias.html`. Los dos archivos existen en `main`, la fuente no contiene un enlace directo a ese destino y su sección **«¿Qué cuidados necesitan los polluelos al salir?»** trata expresamente del paso del nacimiento a la criadora y los primeros cuidados. El destino se titula **«Codornices recién nacidas: cuidados de la primera semana»**.

Esta propuesta también está bloqueada por ahora: la fuente aparece en #888 y el destino en #872. No se ejecuta aquí. Cuando las PR bloqueantes se fusionen o cierren, comprobar de nuevo estado, contenido, enlace existente y solapes de ambos extremos antes de proponer una implementación.

## Alcance de esta entrega

Se modifica únicamente este documento. No se toca contenido del sitio, HTML ni `sitemap.xml`; tampoco se modifican PR existentes ni se fusiona nada a `main`.
