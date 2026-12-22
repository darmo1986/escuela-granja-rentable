# Auditoría #940: ejecución del lote 8

El Lote 8 atiende los pendientes priorizados sobre cinco páginas con fuentes verificables. No cierra la ejecución completa de #940: siguen abiertas las PR #948 y #962, además de la decisión editorial sobre dos artículos de ácaros.

Rama: `audit/lote8-contenido-pobre-20261222`
Base utilizada: `main` en `0f738ac67fc50b00070acde889370c4e2602793e`
Fecha de revisión: 2026-12-22

## Cambios del lote

| Página | Trabajo presentado |
|---|---|
| `blog/sobras-cocina-gallinas.html` | Se sustituyeron listas de alimentos, cantidades y afirmaciones de seguridad no respaldadas por una explicación acotada a MSD y Oregon State Extension. Se distingue la regla de la UE sobre residuos de cocina y no se extrapola a otros países ni a restos vegetales que nunca entraron en una cocina. Se conserva la recomendación de usar una ración completa como base. [2] [3] [4] |
| `blog/reposicion-descarte-tras-muda.html` | Se quitaron plazos de recuperación, cuotas de reposición, criterios de descarte y consejos de manejo que no tenían respaldo suficiente. La página ahora prioriza registros del lote y presenta las señales físicas como indicios, no como diagnóstico. Mississippi State Extension no establece un plazo ni porcentaje anual universal. [5] |
| `blog/cuanto-cuesta-criar-100-pollos-engorde.html` | Se añadió una estimación fechada del MAPA para pienso completo de pollos de engorde: 415,49 €/t en la semana 48 del informe titulado internamente «noviembre de 2026». El nombre del PDF contiene «diciembre-2025»; se informa esa diferencia en el artículo. Para 493 kg de consumo de referencia, el cálculo es 493 × 415,49 ÷ 1.000 = 204,84 €. Es una ilustración de pienso para España, no una compra local ni el coste total del ciclo. [1] |
| `pollos/indian-river.html` | Se precisó que los objetivos de Aviagen dependen del manejo, ambiente y nutrición indicados. Se añadieron prioridades que la guía de objetivos de Indian River destaca —acceso a agua y alimento, confort térmico, ventilación, consumo y llenado del buche, peso a siete días y bioseguridad— sin presentarlas como un programa completo para toda granja. [6] |
| `pollos/hubbard-redbro-ja57.html` | Se añadieron objetivos de rendimiento Hubbard V-2026-07 para lote mixto en interior. Son referencias condicionadas, no garantías. La guía de manejo Premium citada es general y no específica de Redbro o JA57. [7] [8] |

| Edad Hubbard Redbro | Peso objetivo del lote mixto | Conversión acumulada |
|---:|---:|---:|
| 28 días | 1.228 g | 1,47 |
| 35 días | 1.705 g | 1,58 |
| 42 días | 2.203 g | 1,67 |
| 49 días | 2.701 g | 1,77 |
| 56 días | 3.170 g | 1,91 |
| 63 días | 3.608 g | 2,07 |

Las fichas Indian River y Hubbard Redbro declaran `dateModified: 2026-12-22` en sus datos de generación y en el JSON-LD resultante. Los tres artículos incorporan el control individual `sin_promociones: true`; el HTML generado ya no incluye los bloques promocionales ni enlaces a ebooks.

## Picaje: cotejado sin cambio

Se revisó `_articulos/2026-11-14-picaje-ponedoras.md` y su página publicada. La pieza ya presenta fuentes técnicas, observaciones prudentes y derivación veterinaria. No se encontró una afirmación priorizada que justificara otro cambio en este lote, por lo que ambos archivos permanecen intactos.

## Pendientes y diferidos

### Revisión de PR abiertas

- **PR #948, Cobb 500:** permanece abierta para revisión de jefe maestro. Este lote no modificó su rama ni sus archivos.
- **PR #962, yema naranja:** permanece abierta para revisión de jefe maestro. Este lote no modificó su rama ni sus archivos.
- Las PR #943, #947 y #951 constan como fusionadas. No se repitió su trabajo.

### Fusión editorial diferida

`blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` siguen pendientes de cotejo conjunto, preservación del contenido útil y decisión editorial sobre una posible redirección. **La posible fusión editorial sigue diferida y documentada.** No se fusionaron, reescribieron ni redirigieron.

### Excluido por contenido comercial o noindex

`blog/grandpas-feeders-comedero-pedal-guia.html` sigue excluido: la auditoría anterior lo registró como `noindex,follow` y con contenido comercial/afiliado. No se enlazó ni se editó.

### Sin acción nueva justificada en este lote

- `blog/criar-codornices-desde-cero.html` y `blog/cuidados-codornices.html` siguen con la clasificación «sin hallazgo/dejar» de #940.
- `blog/coccidiosis-pollitos.html` no tuvo una fila verificable de hallazgo y acción en el cotejo de los informes previos.
- `blog/ajo-cebolla-gallinas-limites.html`, `blog/alimento-casero-vs-balanceado.html`, `blog/gallinas-solo-maiz.html` y `blog/mezclar-pienso-maiz-proporciones.html` no se repitieron: los lotes anteriores ya documentan el estado de sus fuentes y límites. La página de cáscara de huevo se atendió en el Lote 6, PR #953.

El Lote 8 queda cerrado como tramo de trabajo, pero no se declara cerrada toda la ejecución de #940. La revisión de las dos PR abiertas y la decisión de fusión editorial siguen pendientes.

La propuesta de siguiente bloque priorizado por impacto sobre páginas ya en main queda pendiente de la revisión y priorización de jefe maestro.

## Verificaciones

- `blog/generar.py` y `_fuentes/pollos/construir.py` se ejecutaron en un worktree temporal con las fuentes modificadas. Solo se copiaron los cinco HTML enumerados arriba; no se copiaron sitemap, índices ni otros archivos generados.
- Los cinco HTML pasan comprobaciones de título, descripción, canonical propio, encabezado H1, dos bloques JSON-LD válidos y sección visible de fuentes. Se resolvieron los enlaces locales dentro del contenido y se verificaron las imágenes locales WebP.
- Se comprobó que las tres páginas de artículos no contienen bloques `banner-ebook`, llamadas de compra ni enlaces a ebooks.
- El cálculo MAPA se verificó aritméticamente: 493 × 415,49 ÷ 1.000 = 204,83657 €, redondeado a 204,84 €.
- `git diff --check` final: sin errores. Los 12 archivos de contenido/código corresponden solo a las tres fuentes de artículos, dos fuentes de fichas, sus datos/generador y los cinco HTML generados; este informe completa el lote.
- No se inició sesión en Google, no se consultó Search Console y no se envió una solicitud de AdSense.

## Referencias

[1]: https://www.mapa.gob.es/dam/mapa/contenido/ganaderia/temas/alimentacion-animal/precios/informe-estimacion-precios-piensos-diciembre-2025.pdf "Estimación de precios de piensos: noviembre de 2026, semanas 45 a 48"
[2]: https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/manejo-de-aves-de-traspatio "Manejo de aves de traspatio"
[3]: https://extension.oregonstate.edu/catalog/pub/pnw477 "PNW 477: How to feed your laying hens"
[4]: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:02009R1069-20140101 "Reglamento CE 1069/2009, artículos 3 y 11"
[5]: https://extension.msstate.edu/agriculture/livestock/poultry/culling-hens "Culling Hens"
[6]: https://aviagen.com/assets/Tech_Center/LIR_Broiler/IndianRiver-BroilerPerformanceObjectives2022-EN.pdf "Indian River Broiler Performance Objectives 2022"
[7]: https://www.hubbardbreeders.com/library?pdf=13804 "Performance Objectives REDBRO Premium, versión V-2026-07"
[8]: https://www.hubbardbreeders.com/library?pdf=3665 "Husbandry Guidelines Premium Chickens, Metric"
