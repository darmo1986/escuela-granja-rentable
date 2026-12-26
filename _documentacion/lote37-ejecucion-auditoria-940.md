# Auditoría #940 — lote 37

**PR #1055:** abierta para revisión, sin fusionar. La rama `audit/lote37-eclosion-con-fuentes-20261225` parte de `main` en `2d17c313b8c26595336a3429781a904d63fe20a6`. El commit del lote es `82577ede`.

## Hallazgo aplicado

Se atendió la fila 176 del inventario, severidad media: [Últimos días de incubación: preparar la eclosión](https://granjarentable.com/blog/ultimos-dias-incubacion-eclosion.html). La auditoría señalaba una recomendación de humedad sin rango, condiciones ni fuente visible.

Se actualizaron el manuscrito `_articulos/2026-12-04-ultimos-dias-incubacion-eclosion.md` y su HTML publicado `blog/ultimos-dias-incubacion-eclosion.html`. Para huevos de gallina, Mississippi State University Extension recomienda 58–60 % de humedad relativa desde la puesta hasta tres días antes de eclosionar, y 65 % o más durante el nacimiento [1]. La fuente también presenta valores de bulbo húmedo, que requieren la temperatura de bulbo seco para convertirlos a humedad relativa [1]. Utah State University Extension señala que los incubadores varían y recomienda seguir el manual del modelo [2].

El texto identifica las cifras como referencia y no como ajuste universal. Se añadieron las dos fuentes, consultadas el 25 de diciembre de 2026. También se sincronizaron `actualizado`, la fecha de revisión visible y `dateModified`.

## No duplicación

La ruta de la fila 176 estaba publicada en el `main` usado como base y no aparece entre los archivos modificados por los lotes 1–36. Las filas 169 y 173 se excluyeron porque sus rutas ya fueron tocadas en el lote 8, PR #964. La fusión editorial de los dos artículos de ácaros sigue diferida.

## Validación y alcance

`git diff --check` pasó. Las anclas del índice HTML existen y el enlace interno a la guía de temperatura y humedad resuelve localmente. `blog.generar.planificar()` terminó sin errores y se ejecutó solo en memoria, sin escribir páginas adicionales. No se ejecutó la compilación integral del sitio porque regeneraría artículos fuera del alcance del lote.

No se añadieron imágenes ni elementos comerciales. Este lote no cierra la auditoría #940; quedan otras filas por revisar. No se fusionó ninguna PR ni se envió solicitud a AdSense.

## References

[1]: https://extension.msstate.edu/agriculture/livestock/poultry/important-incubation-factors "Important incubation factors"
[2]: https://extension.usu.edu/utah4h/research/hatching-and-caring-for-chicks "Hatching and Caring for Chicks"
