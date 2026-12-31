# Bloqueos de enlazado tras la PR #1279

**Corte de verificación:** 31 de diciembre de 2026, 08:40 UTC.
**`origin/main`:** `8e9b27a71834fe1d1d0e6bca893299905bd4e315`, confirmado contra `refs/heads/main` remoto.
**Resultado:** ninguna de las tres parejas del orden solicitado tiene libres ambos extremos; no se ejecuta ningún enlace.

## Inventario actual y método

La lista actual contiene 373 PR abiertas. Comparada con el corte de 07:36 UTC (371), se añadieron #1279 y #1280; no hubo cierres ni cambios de `head` en las PR comunes. Se actualizó el mapa de archivos para las nuevas PR; quedó cubierto el inventario completo (373/373). La verificación de rutas, enlaces directos y contexto se hizo sobre el `main` remoto indicado arriba. Los seis archivos de las tres candidatas existen en esa base.

## Revisión en el orden indicado

| Orden | Pareja | Enlace directo en `main` | PR abiertas que tocan fuente | PR abiertas que tocan destino | Dictamen |
|---|---|---|---|---|---|
| 1 · Codornices (#1279) | `_articulos/2026-12-21-codornices-incubacion-17-dias-temperatura-humedad-volteo.md` → `blog/codornices-primeros-siete-dias.html` | No | #888 | #872 | **Bloqueada en ambos extremos.** |
| 2 · Ponedoras (#1265) | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html` | No | Ninguna identificada | #24, #28, #30, #66, #67 | **Bloqueada en el destino.** |
| 3 · Engorde (#1267) | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html` | No | #771, #876, #1025, #1202 | #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026, #1118 | **Bloqueada en ambos extremos.** |

**Decisión:** las tres propuestas se omiten; no se intenta editar un extremo ocupado ni se duplica un enlace.

## Siguiente propuesta, pendiente y no ejecutada

Cuando los extremos estén libres, evaluar un enlace contextual desde `_articulos/2026-12-21-codornices-huevos-cascara-blanda-calcio-vitamina-d.md` hacia `blog/codornices-ponedoras-cuidados.html`. Ambas rutas existen en `main` y no se encontró ese enlace directo. El artículo fuente trata la cáscara blanda de los huevos de codorniz; la guía de destino aborda cuidados de codornices ponedoras, por lo que la conexión temática es pertinente.

Esta propuesta no está libre ahora: la fuente figura en #888 y el destino en #870. No se ejecuta en este tramo. Si se retira el bloqueo por fusión o cierre, volver a comprobar el contenido, el enlace existente y el mapa completo de PR abiertas antes de cualquier cambio.

## Alcance

Esta entrega cambia únicamente este documento. No modifica páginas del sitio, HTML ni `sitemap.xml`; no modifica ni fusiona ninguna PR existente.
