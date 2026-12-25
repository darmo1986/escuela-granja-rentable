# Auditoría #940 — ejecución del lote 37

**Estado:** listo para revisión; rama nueva basada en `origin/main` (`2d17c313b8c26595336a3429781a904d63fe20a6`). No se fusionó ni se modificó ninguna PR anterior.

## Hallazgo aplicado

Se atendió la fila 176 del inventario: [Últimos días de incubación: preparar la eclosión](https://granjarentable.com/blog/ultimos-dias-incubacion-eclosion.html), severidad media. El informe señalaba que la recomendación central de humedad quedaba en «por encima», sin rango, condiciones ni fuente visible.

Se actualizó el manuscrito `_articulos/2026-12-04-ultimos-dias-incubacion-eclosion.md` y su HTML publicado `blog/ultimos-dias-incubacion-eclosion.html`. El párrafo ahora presenta como referencia —no como ajuste universal— 58–60 % de humedad relativa desde la puesta hasta tres días antes de la eclosión y 65 % o más durante el nacimiento, según Mississippi State University Extension. También aclara que los valores expresados como bulbo húmedo no se convierten directamente a humedad relativa sin considerar la temperatura de bulbo seco. Se incorporó la advertencia de Utah State University Extension de que los modelos varían y debe seguirse el manual del equipo. Se añadieron las fuentes con fecha de consulta y se sincronizaron la fecha de revisión visible y `dateModified`.

## Verificación de no duplicación

La página de eclosión estaba presente en el `origin/main` utilizado como base. Se cotejaron los archivos modificados por las PR de auditoría de los lotes 1–36; la ruta de la fila 176 no aparece en ellas. Se descartaron las filas 169 (`blog/reposicion-descarte-tras-muda.html`) y 173 (`blog/sobras-cocina-gallinas.html`) porque ambas rutas ya habían sido tocadas en el lote 8, PR #964. También se excluyeron asuntos atendidos en otros lotes, incluidos coriza (#1054), lectura de etiqueta del pienso (#1008), picaje (#985) y mezcla de pienso con maíz (#984). La fusión editorial de los dos artículos sobre ácaros sigue diferida y no se ejecutó.

## Fuentes consultadas

- [Mississippi State University Extension — Important incubation factors](https://extension.msstate.edu/agriculture/livestock/poultry/important-incubation-factors). La página diferencia el periodo previo a los tres días de eclosión y la fase de nacimiento, con valores de humedad relativa y referencias de bulbo húmedo. Consulta: 25 de diciembre de 2026.
- [Utah State University Extension — Hatching and Caring for Chicks](https://extension.usu.edu/utah4h/research/hatching-and-caring-for-chicks). Indica elevar la humedad en los últimos tres días y seguir las instrucciones del incubador porque los modelos varían. Consulta: 25 de diciembre de 2026.

## Validaciones y límites

`git diff --check` pasó. La comprobación HTML confirmó que las anclas internas del índice existen, que el enlace a la guía de temperatura y humedad resuelve localmente y que ambas fuentes aparecen una sola vez. `blog.generar.planificar()` terminó sin errores y se usó solo en memoria para comprobar el artículo; no se escribieron páginas adicionales. No se ejecutó la compilación integral del sitio, que volvería a generar el conjunto completo de artículos fuera del alcance de este lote.

No se añadieron imágenes ni contenido comercial. Esta entrega no cierra la ejecución de #940: quedan otras acciones del inventario por revisar y aplicar cuando correspondan y haya fuentes suficientes. No se realizó la fusión editorial diferida ni se envió ninguna solicitud a AdSense.
