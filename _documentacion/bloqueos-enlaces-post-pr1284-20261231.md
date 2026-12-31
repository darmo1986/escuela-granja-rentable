# Reevaluación de enlaces tras la PR #1284

**Corte de PR:** 31 de diciembre de 2026, 22:34 UTC.
**`origin/main` remoto:** `ee21c73c649142b54ac658d31abb0fb4b03914ab`.
**Resultado:** las tres parejas solicitadas siguen bloqueadas en al menos un extremo. No se ejecuta ningún enlace; esta entrega es solo documental.

## Cambios desde el corte de la PR #1284

El `main` avanzó desde `72bc7cc99907ed7eab882bc82f7373db8717e3a5` mediante la fusión de #1255. El cambio incorporó `calculadora-deposito.html`, `calculadoras.html`, `contenedores-agua.html`, `js/calculadoras.js` y `sitemap.xml`; no modificó las rutas candidatas de este informe. No se edita el sitemap.

El inventario actual contiene 388 PR abiertas y el mapa de archivos actualizado cubre 388/388. Frente a la captura de 07:36 UTC (371), se detectaron 18 PR abiertas nuevas (#1279, #1280, #1281, #1282 y #1284–#1297), una cerrada (#1255, fusionada en `main`) y ningún cambio de `head` en las PR comunes. Las rutas y enlaces se revalidaron contra el `main` remoto actualizado.

## Tabla de bloqueos actualizada

| Orden | Pareja propuesta | Enlace directo en `main` | PR abiertas que tocan la fuente | PR abiertas que tocan el destino | Dictamen |
|---|---|---|---|---|---|
| 1 · Codornices (#1281) | `_articulos/2026-12-21-codornices-huevos-cascara-blanda-calcio-vitamina-d.md` → `blog/codornices-ponedoras-cuidados.html` | No; ambas rutas existen. | #888 | #870 | **Bloqueada en ambos extremos.** |
| 2 · Ponedoras (#1265) | `_articulos/2026-12-12-juntar-pollitas-gallinas-adultas.md` → `blog/gallinas-ponedoras.html` | No; ambas rutas existen. | Ninguna identificada | #24, #28, #30, #66, #67 | **Bloqueada en el destino.** |
| 3 · Engorde (#1267) | `_articulos/2026-11-25-razas-pollos-engorde-cobb-ross-camperos.md` → `pollos/cobb-500.html` | No; ambas rutas existen. | #771, #876, #1025, #1202 | #80, #888, #923, #925, #948, #966, #980, #1002, #1014, #1026, #1118 | **Bloqueada en ambos extremos.** |

Las PR bloqueantes citadas siguen abiertas en el corte. Ninguna candidata cumple la condición de tener fuente y destino libres, así que se omiten sin editar páginas.

## Siguiente propuesta, sin ejecutar

Para un tramo posterior, evaluar un enlace contextual desde `_articulos/2026-12-16-codorniz-japonesa-puesta-hembra-dia.md` hacia `blog/cuidados-codornices.html`. Ambos archivos existen en `main`; la fuente no contiene el enlace directo y el mapa actual no muestra PR abiertas que toquen ninguno de los dos extremos. La fuente explica el cálculo de puesta por hembra-día y el registro semanal. El índice de destino incluye **«Codornices ponedoras: rutina de cuidados y registros»**; además, el HTML del índice no contiene el slug de la fuente. La propuesta es por tanto distinta de un enlace ya presente. No se ejecuta en este tramo; antes de implementarla habrá que revalidar el contenido y los solapes.

## Alcance

Solo se añade este documento. No se modifica contenido del sitio, HTML ni `sitemap.xml`; no se modifica ni fusiona ninguna PR existente.
