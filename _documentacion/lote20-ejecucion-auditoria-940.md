# Lote 20 de la ejecución de la auditoría #940: cuarentena de gallinas nuevas

Este lote sincroniza la página publicada `blog/cuarentena-gallinas-nuevas.html` con el manuscrito vigente, corrigiendo una recomendación desactualizada y retirando sus elementos promocionales. No cierra la auditoría #940: quedan hallazgos fuera de este lote y decisiones diferidas.

## Hallazgo y motivo de selección

La página corresponde a la fila 73 del inventario #940 y tiene severidad media. En `main`, el HTML conservaba un plazo fijo de 30 días y contenido de tienda/productos que ya no estaban en el manuscrito actualizado el 17 de diciembre de 2026. La página no estaba incluida en los lotes 1–19 ni en los archivos de las PR abiertas cotejadas para esta selección. Se eligió como el siguiente hallazgo aplicable que podía resolverse con las fuentes ya verificadas, sin añadir normas ni protocolos clínicos.

## Cambios realizados

Se actualizó únicamente el manuscrito `_articulos/2026-11-16-cuarentena-gallinas-nuevas.md` y su salida generada `blog/cuarentena-gallinas-nuevas.html`. El manuscrito ahora incluye `sin_promociones: true`; el HTML ya no contiene el banner promocional ni enlaces de ebook, tienda o afiliados.

El texto no presenta un número de días como regla universal: indica consultar con un veterinario o especialista para definir el período del caso concreto. La guía de Victoria consultada sí publica 30 días como recomendación de su jurisdicción, pero el artículo no traslada esa cifra como plazo universal. También conserva orientación educativa sobre separación, procedencia sanitaria, vigilancia y consulta veterinaria, con fuentes enlazadas en el cuerpo.

No se modificaron el generador, otros artículos, la PR #1000 ni archivos de otras ramas.

## Fuentes verificadas y criterio editorial

La guía de Agriculture Victoria recomienda mantener separados a los grupos, usar utensilios y ropa dedicados, atender primero a las aves residentes y dejar para el final a las recién llegadas; su recomendación de al menos 30 días pertenece a esa guía jurisdiccional y no se generaliza en el artículo. También advierte que un ave enferma no debe integrarse solo porque haya transcurrido el plazo previsto.[1]

La Agencia Canadiense de Inspección de Alimentos indica que el período para añadir aves a grupos multiedad debe establecerse con veterinario o especialista avícola. Su estándar también respalda observar cambios de comportamiento, aspecto, mortalidad y productividad, sin convertir esas señales en diagnóstico del autor.[2]

SENASA Argentina recomienda conocer el origen sanitario de las aves antes de intercambiarlas en sistemas de traspatio.[3] Ante signos compatibles con influenza aviar, su información oficial indica avisar al servicio veterinario oficial.[4]

## Verificación de generación

`git diff --check` pasó. El render aislado del artículo planificó 540 salidas, pero persistió exclusivamente `blog/cuarentena-gallinas-nuevas.html` y no ejecutó eliminaciones. Para aislar este render se omitió temporalmente, solo en memoria, la carga de noticias; no se editó el generador.

La generación integral continúa bloqueada por cinco imágenes de noticias ausentes en el checkout usado para este lote:

- `_noticias/2026-12-19-ayudas-salmonela-andalucia.md` → `img/blog/noticia-ayudas-salmonela-andalucia.webp`
- `_noticias/2026-12-20-huevo-mexico-navidad.md` → `img/blog/noticia-huevo-mexico-navidad.webp`
- `_noticias/2026-12-21-gripe-aviar-nuevas-zonas.md` → `img/blog/noticia-gripe-aviar-zonas-riesgo.webp`
- `_noticias/2026-12-22-huevo-colombia-carton-barato.md` → `img/blog/noticia-huevo-colombia-carton.webp`
- `_noticias/2026-12-23-gripe-aviar-santona.md` → `img/blog/noticia-gripe-aviar-santona.webp`

La validación de la salida confirma que no quedan marcadores de banner de ebook, rutas de tienda/ebook, texto de compra ni la antigua fórmula fija de duración. Las referencias técnicas indicadas arriba permanecen en el HTML generado.

## Pendientes de la auditoría #940

La auditoría no está agotada y no se añade documento de cierre. Los lotes 1–19 ya tienen sus entregas propias; este cambio no duplica ni altera esos archivos. Las acciones que estén en PR abiertas quedan sujetas a la revisión y fusión de jefe maestro, sin incorporarlas de nuevo aquí. La PR #1000 permanece intacta.

La posible fusión editorial entre `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` sigue diferida para revisión editorial. Tampoco se incorporaron `blog/buche-agrio-impactado-revisarlo.html` ni la candidata sobre cojera, porque sus manuscritos estaban siendo modificados en PR abiertas cotejadas durante la selección; se evita solapar esos trabajos.

Persisten otros hallazgos del inventario que requieren revisión o verificación específica antes de actuar. Se deben atender en lotes posteriores, solo sobre páginas de `main`, sin repetir cambios reservados en PR abiertas y con fuentes verificables. Por tanto, #940 debe permanecer abierta.

## Referencias

[1]: https://agriculture.vic.gov.au/biosecurity/animal-diseases/poultry-diseases/quarantine-advice-when-introducing-new-birds "Agriculture Victoria: Quarantine advice when introducing new birds"
[2]: https://inspection.canada.ca/en/animal-health/terrestrial-animals/biosecurity/standards-and-principles/national-avian-farm-biosecurity-standard "Canadian Food Inspection Agency: National Avian Farm Biosecurity Standard"
[3]: https://www.argentina.gob.ar/node/512211 "SENASA Argentina: bioseguridad y notificación"
[4]: https://www.argentina.gob.ar/node/503333 "SENASA Argentina: prevención de influenza aviar en aves de traspatio"
