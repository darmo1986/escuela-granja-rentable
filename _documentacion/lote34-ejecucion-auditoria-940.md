# Siguiente tramo: lote 34 de la ejecución escalonada de la auditoría #940

**Fecha de ejecución:** 24 de diciembre de 2026

**Base:** `origin/main` en `2d17c313`

**Estado:** preparado en la rama `audit/lote34-buche-con-fuentes-20261224`; para revisión, no fusionado.

## Hallazgo atendido

- **Fila 49** del inventario #940: `blog/buche-agrio-impactado-revisarlo.html`.
- **Severidad/acción:** media / mejorar.
- **Motivo documentado:** el HTML publicado contenía recomendaciones sanitarias concretas sin fuentes identificables visibles.

## Cambios

1. En `_articulos/2026-12-14-buche-agrio-impactado-revisarlo.md` se actualizó `actualizado` a `2026-12-24` y se añadió `sin_promociones: true`.
2. Se regeneró el HTML a partir del manuscrito mediante `blog.generar.planificar(root)`, que devolvió cero errores. La planificación se hizo en memoria; se escribió únicamente `blog/buche-agrio-impactado-revisarlo.html`, sin guardar las demás salidas del generador.
3. La versión publicada ahora corresponde al manuscrito prudente: observación sin sujetar ni manipular el buche, registro de lo que se sabe y de lo que no se pudo observar, y consulta veterinaria. Se retiraron del HTML anterior las instrucciones de palpación, privación de alimento/agua, masaje, tratamientos, criterios diagnósticos caseros y plazos de espera. No se incorporaron dosis, tratamientos ni protocolos clínicos. El módulo promocional de ebook quedó suprimido en esta página.
4. Se conserva la imagen existente, el aviso de que no representa un caso clínico diagnosticado y los enlaces internos pertinentes. La URL de University of Maryland del manuscrito se mantuvo como está: la URL exacta responde HTTP 200 y el título oficial coincide con la publicación EBR-60.

## Fuentes verificadas y alcance de uso

- [University of Maryland Extension — “Common Crop Issues in Backyard Chickens (EBR-60)”](https://extension.umd.edu/resource/common-crop-issues-backyard-chickens-ebr-60), publicada/actualizada el 1 de abril de 2024. Describe la función del buche, que puede hacerse visible tras comer y que antes de la comida matutina puede ser difícil de distinguir; enumera materiales poco digestibles asociados a impactación y advierte del riesgo de aspiración por manipulación agresiva. La página contiene instrucciones clínicas que **no** se reprodujeron.
- [MSD Veterinary Manual — “Candidiasis en aves de producción”](https://www.msdvetmanual.com/es/aves-de-corral/candidiasis-en-aves-de-producci%C3%B3n/candidiasis-en-aves-de-producci%C3%B3n), actualización septiembre de 2024. Señala que las lesiones de candidiasis se encuentran con mayor frecuencia en el buche y que apatía e inapetencia pueden ser los únicos signos. Se usa solo como contexto y motivo para derivar a valoración veterinaria; no se copiaron tratamientos ni dosis.
- [MSD Veterinary Manual — “Exploración física de las aves de traspatio”](https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/exploraci%C3%B3n-f%C3%ADsica-de-las-aves-de-traspatio), actualización noviembre de 2024. Enumera, entre otras señales de emergencia, dificultad respiratoria extrema y debilidad; el artículo remite a atención urgente sin explicar exploraciones o procedimientos.
- [University of Minnesota Extension — “Raising chickens for eggs”](https://extension.umn.edu/agriculture/animals-and-livestock/poultry/raising-chickens-for-eggs). Recomienda conocer y observar hábitos individuales de alimentación y producción para advertir cambios. Se usa para sustentar el registro de observaciones, no para proponer parámetros clínicos.

## Comprobaciones

- Generador planificado en memoria: **0 errores** (498 HTML en el mapa; no se escribieron las salidas globales).
- JSON-LD: **2 bloques parseables**.
- Enlaces locales incluidos en el cuerpo del artículo: **todos resuelven a archivos presentes**.
- Imágenes principal y Open Graph: ambas existen y su firma es **WebP válida**.
- Banner promocional: ausente del HTML regenerado.
- Las instrucciones legadas de masaje, retirada de alimento sólido y vómito forzado: ausentes del HTML final.
- `git diff --check`: **pasa**. La suite disponible de `unittest` ejecutó 155 pruebas: **14 fallos y 18 errores**. Los errores incluyen recursos globales ausentes en este checkout (`ebooks/index.html`, `youtube/alimentacion.html`, manifiesto PWA y CSS de portada); los fallos reportados corresponden a comprobaciones globales de sitemap, navegación, ofertas, PWA, fichas de pollos/razas y páginas de alimentación/forraje. Ninguno se refiere a la URL del buche. No se alteraron esos archivos fuera del alcance.
- Los cambios del lote se limitan a este manuscrito, su HTML generado y este informe.

## Alcance pendiente

No se declara agotada la auditoría #940: el plan de prioridad aún enumera otros hallazgos accionables, incluidos los bloques de ponedoras, pollos de engorde, codornices y el resto por país. La fusión editorial de los artículos de ácaros **sigue diferida** y no se ejecutó. No se añadió documento de cierre.
