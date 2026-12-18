# Verificar borradores sin desplegar

`verificar-borradores.yml` usa el árbol de fusión propuesto del PR y el SHA de su base. También admite el push solo de la rama inicial de ensayo. No envía el sitio a Pages: el contenedor oficial de Jekyll construye una copia y GitHub conserva como artefacto únicamente los XML de prueba y el informe. El flujo de producción y la configuración de Pages quedan intactos. Se prueban el catálogo y el inicio de pago de ebooks en pruebas locales, la retirada del escaparate y el alias heredado `tienda.html`; no se exige que exista `_site/tienda/` y no se inicia un pago real.

La comprobación repite el generador de artículos dos veces y exige el mismo XML, ejecuta el verificador de publicación contra el HTML de Jekyll y muestra altas, bajas y Normativa en el resumen de Actions. La base anterior al arreglo admite 0 entradas de Normativa; la prueba de guías autónomas de #659 o una base donde ya existe la URL activan la exigencia de exactamente 1. Si la URL está presente, su HTML debe existir, ser indexable y declarar canonical exacta. La compilación no significa que Google haya indexado la página.

## Bajas previstas

Usa `sitemap-retiros.tsv` solo para una retirada clínica revisada. Anota en la misma revisión una URL exacta y un motivo, separados por un tabulador. No hay patrones admitidos. Una fila nueva solo sirve para el cambio de la candidata actual y debe coincidir con una baja real; una fila heredada nunca autoriza una regresión nueva. Las únicas rutas admitidas son la portada de Enfermedades, ácaro rojo, coccidiosis, coriza y el artículo de coriza del blog. El HTML debe seguir disponible con noindex. No hay retiradas autorizadas de partida. Para la retirada prevista de #638, añadir la lista exacta en su candidata, después de cotejar base, XML y HTML y sin reutilizar el registro para otras bajas.

## Reproducir
- `python3 .github/ci/test_sitemap.py`: ocho casos de sitemap sobre archivos de prueba, sin red.
- `python3 .github/ci/sitemap.py BASE CANDIDATA PRIMER_XML`: espera sitemap generado de base, XML de candidata de primera y segunda pasadas y salida real de Jekyll en `CANDIDATA/_site`.
- El navegador y la revisión clínica no se consideran verificados por esta CI. El HTML de Normativa se comprueba por presencia, canonical y robots; el resto de QA visual se registra por borrador.

## Control sanitario en la salida real

El inventario actual del #638 exige los dos marcadores en falso, `indexacionClinica` e `indexacionVerificada`. El control identifica 29 fichas, 10 categorías y 8 anexos de bienestar. Añade la portada sanitaria y coriza del blog. Las 49 rutas deben estar presentes con `noindex` en la salida de Jekyll y ausentes del XML. La excepción a los marcadores se limita a las huellas exactas de los dos inventarios históricos comprobados (la base original y la limpieza editorial de #706). Un inventario nuevo sin ambos marcadores sigue bloqueado.

La lista genérica de retiros del XML permanece vacía. La candidata de integración lleva cinco bajas con motivo individual. Para ensayar el cambio sobre una base que incluya esas direcciones, usar las mismas filas solo si corresponden a bajas reales del XML de esa base. El verificador rechaza una excepción que no se aplica. Antes de incorporar los cambios, jefe maestro debe revisar ese contraste y los HTML retenidos.

Para revisar las cifras y las autorizaciones exactas, consultar el manifiesto `encargo22-referencias.json` y el fichero `sitemap-retiros.tsv` de la rama de prueba `ci-verificacion-profesional-20261216`. La rama reúne varios PR únicamente para construir y contrastar la salida, sin desplegar. No se debe integrar la rama de prueba.

## Rutas y anclas

El paso de enlaces se ejecuta con el sitio completo en disco, después de Jekyll. Comprueba los enlaces de navegación, imágenes, scripts, iconos, hojas de estilo y anclas HTML de las páginas editoriales indicadas en `SECCIONES`. Rechaza identificadores duplicados. Para reproducirlo, ejecutar `python3 .github/ci/test_enlaces.py` y `python3 .github/ci/enlaces_editoriales.py _site`. No recorre el contenido generado en tiempo de ejecución, los candidatos de srcset, los enlaces externos ni las redirecciones del servidor.
