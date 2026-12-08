# Encargo 07 · Integración y verificación antes de publicar

**No fusionar ni desplegar.** Rama `mejoras-ventas-20261206` rebasada sobre el main del 8 de diciembre. Las siete compras existentes siguen su flujo; el pack propuesto de siete ebooks cuesta 14,99 USD frente a 21,00 USD (6,01 USD menos).

## Integrar en Apps Script v12 sin cambiar el servicio público

1. Abrir **Granja Rentable formularios** en la cuenta propietaria. En **Implementar → Gestionar implementaciones**, comprobar que la implementación web activa coincide con el `/exec` de `ebooks/index.html` y `contacto.html`. Identificar la versión v12; guardar una copia privada y el historial de la versión desplegada para poder volver atrás. El `Codigo.gs` del repositorio es histórico: **no lo copiar sobre v12**.
2. En una copia privada de pruebas de v12, añadir el archivo `apps-script/MejorasVentas.gs`. Dentro del `doPost(e)` existente, justo después de la lectura del JSON y **antes de adquirir cualquier lock**, añadir solo estas dos líneas. Sustituir `p` y `json_` por las variables/reutilizables de v12; no volver a parsear el cuerpo si v12 ya lo leyó. Todo lo que devuelve `null` sigue al flujo existente:

   ```js
   var mejora = grVentasMejoras_(p);
   if (mejora !== null) return json_(mejora);
   ```

3. En **Configuración del proyecto → Propiedades de secuencia de comandos**, cargar **solo en la copia** la credencial `GR_PACK_STRIPE_SECRET_KEY` del entorno de prueba de Stripe (`sk_test_` o `rk_test_` con permisos suficientes). No poner claves en archivos, historial, capturas ni chat. Asegurar que **también los siete flujos individuales** de la copia usan exclusivamente sus credenciales Stripe de prueba; no arrastrar claves ni disparadores de producción.
4. Cargar `GR_PACK_PDF_IDS_JSON` cotejando cada clave con el catálogo de v12: `pienso-hacer`, `pienso-elegir`, `guia-empezar`, `alimenta-ponedoras`, `gallinaza-compostaje`, `libro-seguimiento-granja`, `enfermedades-gallinas`. Verificar siete IDs **distintos**, siete archivos completos privados (no las muestras), MIME PDF, no enviados a la papelera y acceso desde la cuenta de ejecución. Sumar tamaños de los originales: máximo **20.971.520 bytes** (20 MiB). Si exceden el límite, no activar hasta adaptar la entrega; nunca cambiar permisos de los PDF para saltarse ese límite.
5. Conservar `GR_PACK_ENABLED` **ausente en el proyecto real**. Tras verificar archivos, permisos y sandbox, habilitar `si` **solo temporalmente en la copia** para ejecutar la matriz de pruebas. Usar una copia privada de la web que apunte al entorno de prueba y un retorno privado (en esa copia del módulo, ajustar `GR_PACK_URL` a su URL de ebooks); no permitir que el retorno de una prueba dispare la web pública. Para contacto, dirigir en la copia `GR_CONTACTO_DESTINO` a una bandeja controlada y usar remitente de prueba; no enviar pruebas a clientes. Tener en cuenta que el correo del pack no se entrega hasta que se confirma la sesión: revisar en v12 la recuperación de pagos cobrados que nunca vuelven desde Stripe; no abrir el pack hasta que exista conciliación operativa o confirmación equivalente.
6. Ejecutar una compra del pack **sin cobro real**: consentimiento, importe exacto 14,99 USD, cancelar, pago no confirmado, pago test correcto, retorno sin `sessionStorage`, refrescar o repetir confirmación y verificar **un** correo al email de Stripe con los siete PDF correctos y sin adjuntos públicos. Repetir las siete compras individuales en Stripe de prueba. En un móvil real, comprobar teclado, validación, error con datos intactos, respuesta del servidor y recepción del mensaje en bandeja controlada (incluido Reply-To). El `mailto` sigue como respaldo; no confirma que el formulario funcione.
7. Si la marca de una sesión queda en `enviando:`, el sistema no envía otra vez ni afirma que se haya entregado. Un operador debe verificar la sesión y contrastar el envío en una bandeja controlada o en los registros del servicio. Si constata que ya se envió, marcar `enviado:`; solo retirar la reserva para reintentar tras constatar que no salió. Si no puede determinarlo, mantener la reserva y resolver el pedido manualmente sin repetir automáticamente. En una sesión que sigue en `enviando:`, el navegador indica que no se vuelva a pagar.
8. Tras todas las pruebas y solo cuando Pablo lo apruebe, copiar la adición verificada al proyecto real, configurar sus propiedades protegidas y desplegar primero el backend conservando el `/exec`; comprobar compatibilidad de v12 y dejar identificada la reversión. No activar compra ni publicar la web antes de que el backend pase las pruebas. **No se ha hecho ese despliegue.**

## Tienda y condiciones

- Tres ilustraciones aprobadas (no fotos comerciales): ZenxyHoC B0BH2QQT9K y NyPots con sus WebP originales cotejados con las imágenes adjuntas; malla GoldPeak 60″ convertida desde el JPEG adjunto a WebP de 1200 × 675 sin recorte. Se retiraron los tres SVG provisionales y se actualizó el catálogo y su fuente.
- Puerta NyPots B0CJBJ26VY y malla B0DPDN819L: borradores `noindex,follow`, sin compra, precio, afiliación, inclusión en catálogo activo ni sitemap. Mantener así hasta que se confirmen en Amazon la variante, el precio y el enlace. La antigua URL de puerta marrón conserva su redirección al modelo preexistente B0CWXWX52L.
- Se añadieron envíos digitales y devoluciones/reembolsos de ebooks. Los artículos Amazon continúan fuera de estas condiciones. Marco legal consultado: [RDL 1/2007, arts. 102, 103.m, 107 y 117–119](https://www.boe.es/buscar/act.php?id=BOE-A-2007-20555).

## Pruebas ejecutadas sin cobros ni correos reales

- `node blog/pruebas/test_mejoras_ventas.cjs`: 44 comprobaciones simuladas. Incluye la marca previa, fallos antes y después de enviar, ausencia de duplicados y paso de las siete compras individuales al controlador existente.
- `node blog/pruebas/test_ebooks_checkout.cjs`: inicio de los ocho checkouts simulados y controles de concurrencia, fallos y reintentos.
- `python3 blog/pruebas/test_ebooks_venta.py`: 7 pruebas, incluidas las cinco menciones a Envato. Los tres enlaces «Proteína y forraje», los artículos de codorniz y coriza, y las fechas existentes del sitemap se conservaron.
- Pendiente: acceso de edición a v12, inventario privado de los PDF y pruebas reales en Apps Script, Stripe test, bandeja de prueba y móvil físico. Las pruebas locales no sustituyen esa verificación.
