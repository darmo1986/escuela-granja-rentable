# Inventario previo de registros y herramientas de Granja Rentable

16 de diciembre de 2026 · Revisión de borradores para jefe maestro · Base [eca6b964b0](https://github.com/darmo1986/escuela-granja-rentable/tree/eca6b964b0d5e12e2b808a765a7c22d2b5291319)

## Cómo se decidió qué preparar

Se comparó la pregunta que resuelve cada material, el dato que guarda y qué permite comprobar después. Se descartó cambiar el formato, la especie del título o el nombre de una hoja existente como única novedad.

Se revisaron las páginas públicas de registros y aplicaciones, el árbol completo de la base (2.707 entradas, incluidas carpetas), los cinco PDF individuales, el PDF conjunto y ambos CSV. Se buscaron coincidencias en los 164 originales del blog de esa base. Antes de abrir esta propuesta se examinaron los títulos, descripciones y listas de archivos de 106 PR abiertos, 98 de ellos marcados como borrador. Para los candidatos afines se leyó también su contenido. Se rastrearon nombres de ramas y se revisaron las propuestas del cuaderno web. El número de hojas no equivale al número de funciones diferentes.

### Lo que ya existe en la web o en el repositorio

| Material revisado | Función que se conserva y no se repite |
| --- | --- |
| [Descargas](https://granjarentable.com/descargas/) | Cinco PDF separados. Puesta diaria con pienso y bajas, finanzas mensuales con ingresos y gastos, salud, seguimiento semanal de engorde e incubación por tanda. |
| [Paquete de cinco hojas](../../hojas/1-granja-rentable-5-hojas-de-registro.pdf) | Puesta, pienso y coste por docena, crecimiento y bajas, sanidad y ventas y gastos del mes. Su segunda hoja es de costes y su quinta es de caja mensual. |
| [CSV de puesta](../../descargas/hoja-registro-puesta.csv) y [CSV de ponedoras](../../descargas/registro-semanal-ponedoras.csv) | Dos variantes semanales en el repositorio. La [hoja web](https://granjarentable.com/hoja-registro-puesta.html) permite completar, imprimir y exportar el registro. Ya distingue huevos y pienso añadido y considera el remanente en el comedero. |
| [Rentabilidad](https://granjarentable.com/calculadora.html) y [calculadoras rápidas](https://granjarentable.com/calculadoras.html) | Presupuesto y resultado del lote, espacio, costes por docena, comparación de sacos por kilo, días de pienso y fecha de nacimiento. Las direcciones antiguas de las calculadoras de pienso y espacio redirigen a las actuales. |
| [Aplicaciones](https://granjarentable.com/app.html) | Gestión de gallinas, puesta, genealogía, pienso, gastos e ingresos. Registros de codorniz japonesa para puesta y para carne con datos del lote y economía. Registro de pollos en Android descrito en la página, incluido su seguimiento de peso. |
| [Cuaderno externo](https://granja-rentable-cuaderno-aves.diligentcandy2.chatgpt.site/) y [recursos de vídeos](https://granjarentable.com/youtube/) | La interfaz del cuaderno anuncia diario, peso, cuentas, impresión y CSV. Los recursos de vídeos derivan a puesta, alimentación, costes e incubación. |
| [Almacenar pienso](https://granjarentable.com/blog/almacenar-pienso-gallinas.html) y [duración del saco](https://granjarentable.com/blog/cuanto-dura-un-saco-de-pienso.html) | Identificación, rotación, pesajes y consumo estimado. Se descarta otra calculadora de autonomía. |
| [Pedidos semanales](https://granjarentable.com/blog/pedidos-semanales-huevos-lista-espera.html) y [margen por canal](https://granjarentable.com/blog/margen-docena-recogida-reparto.html) | La tabla de pedidos ya permite anotar el pendiente. La guía de margen trata descuentos, devoluciones y comisiones por canal. Se descarta otra agenda de pedidos o una calculadora de margen. |
| Libro de seguimiento y otros documentos | Se consultaron la descripción y la muestra de dos páginas del libro. Se identificaron las siete muestras de ebooks y la ficha técnica de Patas Oro. No se reprodujeron sus contenidos. |

### Borradores que podrían confundirse con estos recursos

| Referencia | Qué cubre |
| --- | --- |
| #21, #280, #286, #505, #513, #519, #602 | Registro de pollos, mejoras de apps, hoja de puesta semanal, acceso a recursos, indicaciones sobre ceros, datos ausentes y cálculo de puesta. |
| #34, #129 y #275 | El kit anuncia hoja de rentabilidad y registros productivos. El simulador incluye reservas de juego. La calculadora de costes controla si falta el precio del pienso. |
| #643 y #645 | Previsión de caja y plazo de cobro. Simulación, comparación de lotes y cuaderno mensual exportable con un campo de existencias de pienso y totales de ventas y pagos. |
| #646, #648, #653 | Ficha imprimible de trazabilidad, balance y consumo por grupo, aportes por ave, incubación y autonomía de silo. Que se anoten saldos no implica que se compruebe el almacén por partida y recuento. |
| #638, #655, #657, #660, #661 | Parte de observación, escalas, registros e indicadores, contenidos de incubación y crecimiento, comparación de ofertas de maquinaria y registro de bioseguridad. Se mantienen independientes. |
| Ramas de cuaderno web | Se revisaron el esquema c60f9f33 y el modelo d9c4a817. La gestión de aves, registros y cuentas tiene otra finalidad. |

## Selección final

1. **Descuadre de pienso por partida y almacén.** Se contrastan las entradas y salidas registradas con un pesaje independiente. Se identifica la diferencia pendiente de explicar y se arrastra el peso contado. No se interpreta el descuadre como ingesta o desperdicio.
2. **Conciliación de pedidos de huevo de mesa.** Cada pedido se cruza por código con varios cobros y reembolsos identificados. El descuento acordado cambia lo que se debe cobrar. El reembolso cambia el dinero recibido. Se detectan pendientes y excesos por separado.

No se encontró un descargable equivalente en el material comprobado. No se instaló el APK, no se creó un lote en el servicio externo y no se accedió a contenidos privados de pago. La revisión de nombres y cambios no equivale a ejecutar todas las ramas históricas.

## Referencias de la revisión

Las referencias siguientes identifican las versiones consultadas. No implican aprobación de los PR.

[#21 · `ab9f800a`](https://github.com/darmo1986/escuela-granja-rentable/tree/ab9f800a02f296efe675b4604db5a3002b0da3f5) · [#34 · `6106fc27`](https://github.com/darmo1986/escuela-granja-rentable/tree/6106fc2713852edd6cb622a1c914b1ecd749232b) · [#129 · `aeb7f259`](https://github.com/darmo1986/escuela-granja-rentable/tree/aeb7f259c80a98df8693680a15f5ef5cd667aff4) · [#275 · `6ec530be`](https://github.com/darmo1986/escuela-granja-rentable/tree/6ec530be8befdb8238116af1d9079c865f3634ce) · [#280 · `638851c2`](https://github.com/darmo1986/escuela-granja-rentable/tree/638851c24970a5e13cff09c8416ca0afeff209ac) · [#286 · `e329ef1c`](https://github.com/darmo1986/escuela-granja-rentable/tree/e329ef1c0f495208e90b42e873ebfe622d323157) · [#505 · `ac523fe8`](https://github.com/darmo1986/escuela-granja-rentable/tree/ac523fe865293bf1253e8b97e760d70ee3f6e50f) · [#513 · `137e3c53`](https://github.com/darmo1986/escuela-granja-rentable/tree/137e3c5392804bc2577f587147285f4c4a748fb2) · [#519 · `2f8ad134`](https://github.com/darmo1986/escuela-granja-rentable/tree/2f8ad13465a641111bb93bfd080b55bcce9c117e) · [#602 · `e7f145aa`](https://github.com/darmo1986/escuela-granja-rentable/tree/e7f145aaab433fa686d52500d02d10c197a7724b) · [#638 · `b6881e8a`](https://github.com/darmo1986/escuela-granja-rentable/tree/b6881e8a2e3cc9996205087e5347b20b30d965cf) · [#643 · `a072b532`](https://github.com/darmo1986/escuela-granja-rentable/tree/a072b532878992496626a6b630402f7eafec60ec) · [#645 · `10d6f7b9`](https://github.com/darmo1986/escuela-granja-rentable/tree/10d6f7b917d0daecac3d3c7c20d5370e5085aad7) · [#646 · `42f18bb5`](https://github.com/darmo1986/escuela-granja-rentable/tree/42f18bb5b69d620c80e91ecff6fb141250ae59b2) · [#648 · `9055f052`](https://github.com/darmo1986/escuela-granja-rentable/tree/9055f0523e10ef250b21b9a4c50ae9f147290baf) · [#653 · `3e9b7b91`](https://github.com/darmo1986/escuela-granja-rentable/tree/3e9b7b91fcf83e9e65bf2a9b311dd69271046f06) · [#655 · `db79a338`](https://github.com/darmo1986/escuela-granja-rentable/tree/db79a33800094771f781b4426e1f52785fe319ed) · [#657 · `d00345f5`](https://github.com/darmo1986/escuela-granja-rentable/tree/d00345f55cfa39a75db36df783ddad48753aad0a) · [#660 · `d1d4b18a`](https://github.com/darmo1986/escuela-granja-rentable/tree/d1d4b18a2be38e3912d6d3ae85cb551dbb0ad900) · [#661 · `3703fcd8`](https://github.com/darmo1986/escuela-granja-rentable/tree/3703fcd8cd2e394204dcc41c2e8a6034ae5af89b)

[Campos, ejemplos, comprobaciones y propuesta de enlaces](REVISION.md)
