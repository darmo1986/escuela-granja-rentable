# Medición del embudo sin seguimiento individual (Encargo 20)

**Propuesta para revisión.** Solo hay un contador local y pruebas en `_fuentes/`, excluido de Pages. Nada se carga en la web, no se consulta ningún dato real, no se toca Stripe ni se activa un registro nuevo.

## Por qué no sirve el registro actual para este encargo

- `js/site.js` y `supabase/migrations/20261020193000_panel.sql` registran una fila por visita o intención. El registro actual incluye ruta y, según el caso, dominio referente, país, producto, canal y marca de tiempo. `estadisticas_publicas()` devuelve cifras, pero esa lectura agregada no convierte la escritura en un contador agregado. Además, «intenciones de compra» mezcla clics de tienda, pago y consultas de WhatsApp.
- `js/registro-banners.js` escribe un evento por impresión o clic con fecha ISO, página y referente. Ya reconoce aperturas de muestra y señales de pago del catálogo, pero su remitente y esquema de filas no cumplen este encargo. Se pueden conservar las señales de interfaz que figuran abajo, no la recogida actual. La baliza opcional de Cloudflare tampoco se amplía ni se da por apta sin comprobar qué guarda.
- No se cambia la analítica que ya existe. No se añade conexión, SDK, migración, endpoint ni evento público.

## Los cuatro conteos

| Contador | Disparo candidato | Una sola vez |
| --- | --- | --- |
| `ebook_ficha_vista` | Al hacerse visible al menos la mitad del encabezado de una ficha real de `ebooks/index.html`. Observar el encabezado y no la tarjeta entera para no infracontar en móvil. Un enlace con ancla solo cuenta cuando el encabezado se ve. | Una vez por ficha y documento; hay once fichas. |
| `ebook_muestra_abierta` | Al abrirse `details[data-muestra-ebook]` mediante `toggle` y estar `open`; cerrar, pulsar otra parte de la ficha o cargar una imagen no cuenta. | Primera apertura por ficha y documento, no vuelve a contar al cerrar y reabrir. |
| `ebook_pago_iniciado` | Después de verificar el consentimiento y de activar el bloqueo `pagoEnCurso`, justo antes de la solicitud existente `stripe-ebook / crear`. No se registra al pulsar un botón bloqueado ni con «Próximamente». Si falla la creación del checkout, sigue siendo un inicio, nunca un pago confirmado. | Una vez por intento admitido; doble clic/concurrencia no crean otro intento. Un nuevo intento admitido tras un fallo sí cuenta. |
| `tienda_clic_saliente` | Activación real del botón «Ver precio en Amazon» o equivalente en la tienda y fichas de Granja Rentable; solo enlaces de compra a un comercio externo verificado, incluidos los que aparecen al cargar más. La identificación del enlace es local y no se transmite. | Una vez por activación; clic de teclado incluido. No cuenta navegación interna a `/tienda/`, impresiones, WhatsApp ni ventas. |

Se evita contar otra vez el mismo hito con objetos locales y conjuntos que viven en memoria. Una recarga o pestaña nueva empieza otra observación; no se cosen sesiones ni se deduplican personas. El prototipo no genera identificadores, tokens ni registros de eventos. Conserva cuatro números en memoria y entrega al sumador solo uno de cuatro nombres fijos, nunca el producto, enlace, ruta, referente, país, fecha exacta, correo, IP ni datos del checkout.

## Fallo y decisión previa a activar

- La compra y los enlaces no esperan un registro. No se cancela la navegación ni se reintenta una escritura que pudo haber llegado antes de fallar. Se acepta un conteo menor cuando haya fallos antes que inflarlo o estorbar al usuario.
- Tras aprobación, el diseño exigiría un receptor que acepte un nombre de la lista y sume de forma atómica a un contador agregado por día UTC y evento, sin filas por visita ni datos del navegador. No usar un tercero ni activar el receptor antes de comprobar que proxy, alojamiento, CDN y registros de acceso no retienen IP, agentes de usuario, encabezados de identidad ni cuerpo de solicitudes. La conexión de red expone una IP de transporte al punto de entrada; omitirla del JSON no equivale a no conservarla. Si no se puede garantizar que no se conserve, la propuesta se queda apagada.
- Leer fichas → muestras → inicios como volúmenes agregados por periodo, no como conversiones de personas ni un recorrido obligatorio. Se puede iniciar pago sin abrir la muestra. El clic saliente a un tercero es una rama aparte. No hay medición de pago confirmado ni dato de entrega en este encargo, así que no se etiqueta un clic ni un inicio como «venta».

## Verificación reproducible (sin red)

Desde el repositorio: `node --test _fuentes/medicion-embudo/test.cjs`. Incluye repeticiones, clics no elegibles, cierre/reapertura, fallos síncronos y asíncronos y un sumador que no termina. La prueba del checkout toma el JavaScript existente, coloca el observador solo en una copia en memoria y simula sus peticiones: una aceptación, doble clic descartado, fallo, nuevo intento y navegación final. No sale ninguna petición real.

## Solapes

Sin archivos compartidos con #608, #614, #615, #616, #617, #618, #619 o #620. Antes de una instrumentación futura, volver a leer el HTML efectivo de ebooks tras #615/#620 y comprobar los botones/listado de tienda tras #616/#618. No es requisito fusionar este borrador para que funcionen los otros y fusionarlo tampoco encendería seguimiento.
