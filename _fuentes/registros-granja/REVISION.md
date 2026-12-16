# Dos registros nuevos para Descargas

Propuesta del 16 de diciembre de 2026 para auditoría de jefe maestro. [Inventario y descarte de duplicados](INVENTARIO.md).

## 1. Qué diferencia hay entre el pienso apuntado y el que pesé

Para quien recibe sacos o reparte pienso a lotes de pollos, gallinas o codornices. Una copia por almacén, tipo de pienso y partida del proveedor. Anota el lote de destino de cada salida en la referencia. Si hubo varias entre dos pesajes, suma las salidas y conserva el detalle en el parte de reparto que identifiques en la fila. El recuento sirve para identificar apuntes que conviene repasar. Una salida de almacén no demuestra cuánto comieron las aves.

- [PDF](../../descargas/control-pienso.pdf) de una página A4 horizontal con diez filas para escribir a mano. [XLSX](../../descargas/control-pienso.xlsx) con 31 recuentos en Inventario y un ejemplo independiente.
- Cabecera de almacén, pienso, proveedor, partida y peso inicial. Por recuento se registran fecha, referencia o destino, entradas, salidas a lotes, mermas documentadas y peso físico. Usar kg con hasta tres decimales, fechas en orden y ceros expresos si no hubo movimiento.
- Teórico = redondear(inicio + entradas − salidas − mermas, 3). Diferencia = redondear(físico − teórico, 3). Un resultado negativo indica que falta peso respecto a lo previsto. El inicio de la fila siguiente es el físico comprobado de la fila anterior, redondeado a tres decimales. Si falta un dato de esa fila o el teórico es negativo, resolver el aviso antes de seguir.
- Ejemplo simulado. 120 + 50 − 38 − 2 = 130 kg. Si la báscula marca 128 kg, la diferencia es −2 kg. Revisa la anotación y el pesaje. Si confirmas los 128 kg, el siguiente recuento parte de 128. Descontar otra vez los 2 kg duplicaría el ajuste.
- En el borrador se encuentra en `/descargas/#control-pienso`. Tras la revisión, conviene enlazarlo desde «Utiliza primero lo que corresponde», bajo la tabla de [almacenamiento de pienso](../../_articulos/2026-11-07-almacenar-pienso-gallinas.md). Texto sugerido «Comprueba los kilos anotados frente al pesaje real».

## 2. Cuánto queda por cobrar cuando un pedido tiene varios pagos

Para quien vende huevos de mesa de gallina o de codorniz japonesa. Cada copia corresponde a una especie, lote de puesta, periodo de entregas y moneda. Mantén en esa copia los cobros y reembolsos posteriores de esos mismos pedidos. No vuelvas a dar de alta el pedido en el siguiente periodo. Así se puede reconstruir el saldo por movimiento sin perder el origen de un pago parcial.

- [PDF](../../descargas/pedidos-huevos.pdf) con dos páginas A4 horizontales, diez pedidos y diez movimientos por pareja de hojas. Reimprime la segunda si hace falta. [XLSX](../../descargas/pedidos-huevos.xlsx) con 30 pedidos, 60 movimientos y una pestaña de ejemplo separada. Los ejemplos no son tarifas.
- En Pedidos anota fecha de entrega, código único, huevos entregados y devueltos en unidades, importe inicial y abono o descuento acordado. En Cobros apunta fecha, código del pedido, referencia única de la operación, entrada de dinero y reembolso efectivamente pagado. Usa códigos breves como H-001 y R-01, sin datos personales. Solo una de las dos cantidades por movimiento debe ser positiva. En la otra escribe 0. Deja sin movimientos los pedidos aún sin cobrar.
- Huevos netos = entregados − devueltos. Importe neto = acordado − abono. Movimiento = entrada − reembolso. Cobrado neto = suma de movimientos de ese código. Pendiente = máximo(importe neto − cobrado neto, 0). Exceso = máximo(cobrado neto − importe neto, 0). Cada diferencia y suma por código se redondea a dos decimales de la moneda elegida. Los totales de pendientes y excesos se suman por separado. El abono reduce lo acordado, mientras que el reembolso registra dinero que ya salió.
- Ejemplo simulado. H-001 registra 120 − 6 = 114 huevos netos y 48 − 2 = 46 unidades monetarias. R-01 y R-02 son pagos de 20 y 10. Pendiente de H-001 = 16 y exceso = 0. Si después se reembolsan 4 y se mantiene el importe acordado, los cobros netos quedan en 26 y el nuevo pendiente en 20.
- En el borrador se encuentra en `/descargas/#pedidos-huevos`. Tras la revisión, conviene enlazarlo después de «Lleva el control con una fila por pedido» en [pedidos semanales](../../_articulos/2026-11-24-pedidos-semanales-huevos-lista-espera.md). Texto sugerido «Cruza cada pedido con sus pagos y reembolsos».

## Qué se comprobó

Solo se modifica una página existente. Las dos tarjetas contienen enlaces directos a los archivos y a los artículos. Los enlaces en sentido inverso quedan propuestos aquí para evitar cambios en los originales que se están auditando. No se crea otro índice. El PDF se rellena a mano y el XLSX conserva las fórmulas. Se descarta el CSV porque perdería las referencias entre pestañas, las validaciones y los avisos.

En una copia de trabajo con las fuentes del blog y los recursos de esta página se ejecutó el generador dos veces. El HTML de Descargas, los siete PDF, las dos hojas de cálculo y el sitemap mantuvieron sus hash entre pasadas. El sitemap generado coincidió con el de la base generada, con 609 direcciones, 304 de tienda y una sola entrada de Descargas. Las rutas de esta prueba pertenecen al borrador independiente.

Para repetir la prueba desde la raíz en una copia de trabajo, con Python 3, las dependencias del blog y pdfinfo de Poppler, ejecuta los siguientes comandos.

```sh
python3 blog/generar.py
python3 _fuentes/registros-granja/comprobar.py
sha256sum descargas/index.html descargas/*.pdf descargas/*.xlsx sitemap.xml > /tmp/granja-registros.sha256
python3 blog/generar.py
sha256sum -c /tmp/granja-registros.sha256
```

El script comprueba los enlaces, la entrada de Descargas, los tamaños y páginas de los PDF, la estructura de los libros, las filas vacías y los resultados almacenados en los ejemplos. No recalcula las fórmulas. Para contrastarlas en una copia de los XLSX se probaron además estos casos.

| Entrada en la copia | Resultado esperado |
| --- | --- |
| Inventario con los datos del ejemplo y un físico de 131 | Diferencia +1, siguiente inicio 131. |
| Falta el peso físico o se deja una fila intermedia vacía | El siguiente inicio queda en blanco y se pide revisar la fila al continuar. |
| Pedido de 46, cobros de 20 y 10 | Cobrado 30, pendiente 16. Añadir reembolso de 2 deja 28 cobrados y 18 pendientes. |
| Otro pedido con exceso de 4 | Los 18 pendientes siguen visibles junto con los 4 de exceso. |
| Referencia duplicada, código inexistente o importes de entrada y salida positivos a la vez | Aviso en Cobros y totales retenidos hasta resolverlo. |

Se reabrieron las hojas para las pruebas de cálculo y se contrastaron los ejemplos en LibreOfficeDev. Se verificaron también diez escenarios de pedidos en LibreOfficeDev. Los tres A4 se inspeccionaron renderizados. Se revisó la maquetación local con Qt WebEngine a 320, 390, 768 y 1366 píxeles, con scripts locales y sin ellos. Los cuatro botones cabían en cada ancho sin desbordamiento horizontal. A anchuras estrechas el menú sin JavaScript se desplaza con la página.

Quedan sin comprobar Excel de escritorio, dispositivos físicos, impresión en papel, compilación completa de Jekyll y descarga en producción. La auditoría y la decisión de publicación corresponden a jefe maestro.
