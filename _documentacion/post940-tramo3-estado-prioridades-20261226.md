# Ciclo post-#940 · Tramo 3: estado de las prioridades de #1060

- **Fecha de comprobación:** 26 de diciembre de 2026, 00:35 UTC
- **Base revisada:** `origin/main` en `9bfcf68de15c77277424f49117567626b52ef548`
- **Resultado:** no hay una corrección de página aplicable sin solaparse con PR abierta. Este documento no cambia el sitio; registra los bloqueos para retomar el orden de #1060 cuando se despejen.

## Método y alcance

Se actualizaron `origin/main` y las referencias de PR, y se compararon los archivos propuestos en las prioridades de la sección 4 de #1060 con los diffs de las 297 PR abiertas al momento de la consulta. No se modificaron `main`, la PR #1060, la #1061 ni otra rama. Se respetó la instrucción de trabajar solo sobre páginas que ya estén en `main`; no se inició sesión en Google, no se consultó Search Console y no se envió solicitud a AdSense.

## Prioridades verificadas

| Prioridad #1060 | Resultado de la comprobación actual | Decisión para este tramo |
|---|---|---|
| **1 · Meta de Newcastle** | Hay PR abiertas en la fuente y/o el HTML: #723, #67, #66 y #46. | Omitida. No editar manuscrito ni página hasta que se resuelvan esas PR. La indicación de cobertura de la tabla de #1060 quedó desactualizada frente a esta comprobación. |
| **2 · Cifras de puesta en razas** | Las rutas del manuscrito o de la comparativa aparecen en #923, #900, #771, #67, #66, #46 y #30. | Omitida. No alinear cifras mientras la misma comparativa/fuente esté abierta en esas ramas. |
| **3 · Meta de `pollos-engorde.html`** | El hub o su generador aparecen en #1020, #1015, #1014, #1002, #986, #980, #973, #968, #966, #964, #925, #923, #888, #805 y #80. | Omitida. No editar el hub ni `_fuentes/pollos/construir.py` durante esas PR. |
| **4 · Enlace desde el pilar de engorde** | Las rutas del pilar o de la guía destino aparecen en #870, #829, #67, #66, #46, #30, #28 y #24. Además, #1025/#1027 requieren revisión por sus cambios de generación compartida. | Omitida. Esperar a que se resuelvan las rutas implicadas y revalidar el enlace. |
| **5 · Enlaces desde el pilar de ponedoras** | Los archivos del pilar, picaje o renovación aparecen en #1019, #985, #925, #923, #67, #66, #46, #30, #28 y #24. | Omitida. No editar las rutas mientras las PR estén abiertas. |
| **6 · Enlaces desde `enfermedades.html`** | La portada o su JS aparecen en #1026, #980, #923, #802, #638, #580, #162, #67, #66, #46, #30, #29, #28, #27, #25, #24, #23 y #22; #991 también toca metadatos de Marek. | Omitida. Primero debe revisarse el resultado de #1026 y la navegación efectiva. |
| **7 · Codornices** | `blog/cuidados-codornices.html` está en la PR #1061; `blog/codornices-ponedoras-cuidados.html` en #870; `blog/codornices-no-ponen-causas.html` en #872. La guía de recogida/conservación y sus fuentes aparecen en #574, #529, #696, #925 y #986, entre otras. Las dos herramientas de codornices también están en diffs abiertos (#1036, #1027, #1016, #1005, #986, #973, #968, #966, #923, #917, #826, #813, #812, #618 y #531). | Omitida por solapamiento. El cambio de etiqueta ya se propuso en #1061, todavía abierta; no se vuelve a editar. Los demás accesos previstos pertenecen a páginas o destinos con PR abiertas. |
| **8 · Reconciliar producción con el repositorio** | Los siete destinos observados en producción no están en el árbol de `origin/main`. El propio informe condiciona esta acción a una decisión del mantenedor sobre cuál es la fuente de verdad. | No aplicable a este tramo: no se crean ni modifican páginas que no estén ya en `main`, ni se sustituyen rutas servidas. Pendiente de decisión del jefe maestro. |
| **9 · Seguimiento de canonical en `criaderos.html`** | La ruta está en los diffs abiertos #1036, #1027, #970, #966, #961, #927, #923, #888, #816, #810, #679, #603, #573, #517, #136 y #133. | Omitida. El informe la define como seguimiento posterior a #927; no se abre una corrección paralela. |

## Aclaración sobre las rutas de las aplicaciones de codornices

La verificación del árbol Git confirma que `app-codornices/huevos/index.html` y `app-codornices/carne/index.html` **sí están en `origin/main`**. La lectura previa de un worktree no materializó esos archivos en el sistema de archivos, pero eso no significa que falten en el commit. Por tanto, la afirmación de la descripción de la PR #1061 de que esas rutas no están en `origin/main` es incorrecta. No se modifica la #1061 por la instrucción expresa de no tocarla; se deja aquí la corrección factual. El acceso desde `blog/cuidados-codornices.html` sigue sin ser elegible en este tramo porque esa página está modificada por la propia #1061 y las páginas de destino tienen PR abiertas.

## Próximo paso

Cuando se cierren o integren las PR que cubren las prioridades 1–7 y 9, volver a cotejar las rutas contra `main` y los diffs abiertos. Retomar la primera prioridad de #1060 que siga pendiente y no tenga solapamiento, conservar cualquier mejora ya integrada y mantener la decisión de fuente de verdad de la prioridad 8 a cargo del jefe maestro.

Este registro no declara que el sitio esté listo para AdSense ni recomienda enviar una solicitud. La revisión y fusión de la PR documental corresponden al jefe maestro.
