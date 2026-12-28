# Ejecución de la auditoría #940 — lote 26

## Hallazgo atendido

Se atendió únicamente la fila 63 del inventario de la PR #940: `https://granjarentable.com/blog/corral-anti-depredadores.html` (severidad media, acción recomendada: mejorar). La auditoría identificó afirmaciones categóricas de eficacia en el cierre sin citas visibles. El HTML publicado estaba desfasado frente al manuscrito y además conservaba una recomendación comercial de productos.

## Cambios

- Se sincronizó el manuscrito `_articulos/2026-11-17-corral-anti-depredadores.md` con la página publicada; se actualizó la fecha de revisión y se añadió `sin_promociones: true`.
- Se atribuyeron explícitamente las pautas técnicas a sus fuentes. Penn State Extension describe como opción para un corral exterior enterrar el alambre al menos 12 pulgadas y doblarlo hacia fuera unas 6 pulgadas; también aconseja cubrir el corral frente a aves rapaces y encerrar las aves antes de oscurecer si el recinto no es seguro. Oregon State University Extension aconseja poder cerrar y asegurar el gallinero por la noche y describe barreras enterradas frente a excavadores. El texto aclara que son recomendaciones de esas guías, no medidas universales ni garantías.
- Se retiraron del manuscrito y del HTML el bloque de productos, sus enlaces de tienda y la afirmación categórica de que una abertura concreta «frena» determinados animales. Se mantuvieron límites y criterios de revisión de la instalación, sin prometer porcentajes de eficacia.
- El HTML de la ruta objetivo se actualizó desde la salida del generador, manteniendo el resto del shell y las tarjetas relacionadas existentes. No se regeneraron ni escribieron otras páginas.

## Fuentes incorporadas

1. Penn State Extension, [“Small Scale Poultry Housing”](https://extension.psu.edu/small-scale-poultry-housing/), actualizada el 25 de junio de 2026.
2. Oregon State University Extension, [“Backyard Chicken Coop Design, Part 1”](https://extension.oregonstate.edu/es/node/226506/printable/print), publicado en abril de 2014 y revisado en 2023.

Las medidas se presentan como opciones descritas por cada guía, no como requisito normativo o solución que asegure por sí sola la ausencia de ataques.

## Validación y estado de la auditoría

- El planificador del generador terminó con **0 errores** al recorrer las fuentes disponibles y preparar **398 rutas en memoria**; se escribió únicamente `blog/corral-anti-depredadores.html`.
- Se comprobó que la página contiene las nuevas atribuciones y ya no contiene el bloque de recomendación de productos ni los anuncios del artículo. La comprobación integral de salida del sitio no se ejecutó ni se escribió.
- Este lote no agota los hallazgos aplicables de #940: siguen existiendo entradas pendientes de otras rutas. Por ello no se incluye documento de cierre; la auditoría continúa y la posible fusión editorial de los dos artículos de ácaros sigue diferida.
- No se modificaron la PR #940 ni otras PR abiertas, no se consultó Search Console y no se envió ninguna solicitud a AdSense.
