# Mejoras de ventas — revisión previa al OK

**No desplegar, fusionar ni publicar antes de la aprobación expresa de Pablo.** Rama mejoras-ventas-20261206.

## Pack de siete ebooks

Precio propuesto: 14,99 USD frente a 21,00 USD (ahorro 6,01 USD, 28,6 %). Clave: pack-7-ebooks. La web conserva los siete botones individuales a 3,00 USD y añade el octavo. No se toca el backend de las siete ventas.

La versión real v12 del servidor de Stripe no está en este repositorio (ver docs/apps-script-registro-banners.gs). El archivo apps-script/MejorasVentas.gs es un módulo aditivo preparado para revisión, no una copia de v12. No pegar el Codigo.gs histórico encima del proyecto real. Una vez recibido el OK, cotejar el doPost real y añadir solo el módulo y su despacho, **antes de adquirir el lock del flujo existente**; no sustituir doGet/doPost ni borrar las ramas actuales. Ejemplo (adaptar a los nombres de lectura y respuesta JSON reales):

```js
var mejora = grVentasMejoras_(leer_(e));
if (mejora !== null) return json_(mejora);
```

Propiedades privadas de Apps Script a configurar solo en el proyecto autorizado:

- GR_PACK_STRIPE_SECRET_KEY: reutilizar de manera segura la credencial del entorno de Stripe correspondiente, primero de prueba; no subirla al repositorio.
- GR_PACK_PDF_IDS_JSON: objeto JSON que relaciona las siete claves de GR_PACK_GUIAS con los identificadores **de los PDF completos privados**, no las muestras públicas. Deben ser siete IDs distintos. Cotejar con el catálogo v12.
- GR_PACK_ENABLED: mantener ausente hasta pasar pruebas, luego si para activar checkout. La confirmación de sesiones previamente creadas no depende del interruptor.

El módulo fija el importe en servidor, verifica importe, moneda, estado pagado, clave y consentimiento en Stripe; usa el correo de la sesión verificada, no del navegador. Antes de cobrar comprueba los siete PDF y un máximo conjunto de 20 MiB para una única entrega con adjuntos; si se supera, no activar hasta adaptar la entrega al mecanismo real v12. Guarda marca de envío con lock para evitar reenvíos ordinarios; si el correo se envía pero falla la escritura de la marca, existe una ventana de duplicado. La vuelta de Stripe incluye stripe_pack=1 para resolver la compra incluso sin almacenamiento de sesión. Como en el flujo web actual, la confirmación depende del regreso de Stripe; antes de activar, revisar mecanismo de recuperación/webhook de v12 para pagos sin retorno. No enviar PDF desde el repositorio ni abrir acceso público a los originales.

## Contacto

Formulario POST de texto JSON a la misma URL /exec actual. El servidor valida nombre, email y mensaje, campo trampa y límites básicos de frecuencia. MailApp envía exclusivamente a ventas@granjarentable.com con Reply-To del visitante. El navegador solo confirma tras respuesta explícita de envío; conserva los datos si falla. La protección mediante caché es básica y no sustituye un sistema robusto anti-spam si aumenta el abuso. No se envían correos de prueba sin aprobación del usuario.

## Antes de publicar

1. Revisar la rama y aprobar precio y textos (incluido tratamiento fiscal del pack según el sistema actual).
2. Conseguir copia de v12 y verificar su integración, permisos MailApp/Drive y flujo de confirmación. Probar con Stripe en modo test: 7 PDFs correctos, importe exacto, pago no confirmado, retorno sin sessionStorage, repetición y siete compras individuales sin regresión. Probar formulario en móvil real y correo de prueba controlado; no usar datos de clientes.
3. Solo tras OK expreso: desplegar la nueva versión del backend conservando la URL /exec, verificar compatibilidad y publicar la web. No ejecutar el checkout en producción durante la revisión.

## Productos de tienda

- ZenxyHoC B0BH2QQT9K: entrada recuperada del catálogo anterior; figura en catálogo, portada, categoría y sitemap de esta rama. El precio histórico de 19,99 USD es el del 27-11-2026, no un precio actual. El archivo WebP original aprobado no se ha localizado; se presenta un esquema vectorial provisional, claramente rotulado, para revisar o sustituir por el WebP antes de publicar.
- NyPots B0CJBJ26VY y GoldPeak B0DPDN819L: fichas propias noindex y sin botón de compra ni precio; sus entradas completas se preparan en _fuentes/tienda/ajustes-ventas-20261206.json, no en el catálogo activo (cuyos consumidores presuponen enlaces verificados). Confirmar en Amazon la variante y precio de NyPots y enlace, variante y medidas de GoldPeak. Los esquemas nuevos son orientativos, no fotografías ni confirmación de dimensiones. No activar estas dos referencias sin la confirmación de Pablo.
- La fuente del generador conserva los dos borradores y ya no elimina ZenxyHoC como duplicado. Se conserva el modelo blanco B0FK27D1G7, que tiene ASIN distinto. La antigua URL de malla de 60 pulgadas deja de redirigir a la de 36.

## Comprobaciones de esta rama

24 comprobaciones simuladas de Apps Script y formulario superadas, sin red, Stripe, Drive o correo real. Ejecutar `node blog/pruebas/test_mejoras_ventas.cjs` para repetirlas. Se han verificado las 3 fichas y esquemas, la entrada activa ZenxyHoC y sus enlaces de tienda/categoría/sitemap, los 2 borradores noindex sin compra ni precio y la coherencia del número de tarjetas (268 catálogo, 22 comederos). No se ha ejecutado la construcción completa ni probado un teléfono real: faltan el checkout en entorno de prueba, el backend v12 y la aprobación.
