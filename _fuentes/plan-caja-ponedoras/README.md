# Plan de caja para ponedoras · prototipo para revisión

Abrir `index.html` como archivo local en un navegador; no necesita servidor. Para comprobar los cálculos: `node --test _fuentes/plan-caja-ponedoras/test.cjs`. Nada se publica ni se enlaza. El prototipo se guarda en `_fuentes/`, fuera del sitio construido. Sin dependencias, cuentas, almacenamiento, solicitudes de red ni precios precargados.

## Por qué es independiente

La [calculadora actual](https://granjarentable.com/calculadora.html) ya muestra beneficio, margen y coste por docena con instalaciones amortizadas. No duplicamos ni sustituimos sus fórmulas. [Ovimetra](https://www.ovimetra.com/calculadora) ofrece recuperación y ROI; [Rentabilidad Rural](https://rentabilidadrural.com/guia-granja-campera-rentabilidad.html) presenta un caso de inversión. Este prototipo parte de los números del lector y muestra, mes a mes, cuánto dinero le haría falta incluso si antes de vender ya paga pienso, y qué cambia si vende menos y el pienso sube. Los cobros del escenario difícil bajan solo desde el primer mes de ventas; el coste de pienso más alto se aplica desde el primer mes. No se convierte moneda.

## Modelo y límites

- Mes 0: sale la inversión inicial. No se vuelve a restar como amortización.
- Mes 1 en adelante: se restan gastos mensuales; los cobros empiezan después de la demora. La reserva adicional es el mayor déficit acumulado, neto de inversión inicial. La recuperación estimada es el primer cierre de mes con saldo acumulado no negativo; no se informa si no hay inversión o no se cruza en el horizonte.
- El precio de equilibrio del mes cubre pagos operativos a las docenas cobradas del escenario; no cubre inversión. Si no se cobran ventas no se da un precio.
- No incluye automáticamente impuestos, crédito, estacionalidad ni inversión posterior. Antes de plantear publicación, verificar textos y decidir si ofrecer entradas mensuales variables o exportación. La siguiente mejora editorial recomendada es enlazar fuentes oficiales de España/Canarias por tipo de explotación y fecha, sin presentar una guía como trámite aprobado ni formación homologada.

