# Reevaluación de enlaces tras la PR #1281

**Corte:** 31 de diciembre de 2026, 09:38 UTC.
**`origin/main` remoto verificado:** `72bc7cc99907ed7eab882bc82f7373db8717e3a5`.
**Resultado:** ninguna de las tres parejas del orden solicitado tiene ambos extremos libres. Se entrega solo este documento; no se ejecuta ningún enlace.

## Cambios desde la verificación anterior

El `main` remoto avanzó dos commits desde `8e9b27a71834fe1d1d0e6bca893299905bd4e315`. El avance culmina en el merge de la PR #1283, registrado a las 09:36:19 UTC. El diff de ese avance afecta `_noticias/2026-12-31-navarra-perdices-patos-newcastle.md` y dos recursos de imagen de esa noticia; no toca las rutas candidatas de esta revisión.

A las 09:38 UTC había 375 PR abiertas. Frente al inventario de las 07:36 UTC (371), las nuevas abiertas son #1279, #1280, #1281 y #1282; no se detectaron cierres ni cambios de `head` en las PR comunes. El mapa de archivos se actualizó y cubre 375/375 PR abiertas. Se verificó que los bloqueadores citados abajo continúan abiertos. Las rutas y enlaces se comprobaron en el `main` remoto actualizado.

## Tabla de bloqueos vigente

| Orden | Pareja propuesta | Enlace directo en `main` | Solape actual en fuente | Solape actual en destino | Estado |
|---|---|---|---|---|---|
| 1 · Codornices (#1281) | `_articulos/2026-12-21-codornices-huevos-cascara-blanda-calcio-vitamina-d.md` → `blog/codornices-ponedoras-cuidados.html` | No; ambas rutas existen. | #888 | #870 | **Bloqueada en ambos extremos.** |
| 2 · Ponedoras (#1265) | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html` | No; ambas rutas existen. | Ninguna PR identificada | #24, #28, #30, #66, #67 | **Bloqueada en el destino.** |
| 3 · Engorde (#1267) | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html` | No; ambas rutas existen. | #771, #876, #1025, #1202 | #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026, #1118 | **Bloqueada en ambos extremos.** |

Las PR bloqueantes listadas siguen abiertas en el corte. Ninguna de las tres parejas está libre en ambos extremos; no se modifica ningún artículo o página.

## Siguiente bloque propuesto, sin ejecutar

Para el siguiente tramo, evaluar un enlace desde `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md` hacia `blog/cuidados-codornices.html`. En `main` existen ambas rutas y no se encontró un enlace directo; tampoco aparecen en el mapa de archivos de las PR abiertas. La fuente explica el cálculo de la puesta por hembra-día y los registros semanales; el índice de destino incluye **«Codornices ponedoras: rutina de cuidados y registros»**, por lo que el enlace propuesto sería contextual. Revalidar ambos extremos y la presencia del enlace antes de ejecutarlo.

## Alcance de esta entrega

Solo se incorpora este documento. No se toca HTML, contenido editorial ni `sitemap.xml`; no se modifica ni fusiona ninguna PR abierta.
