# Verificar borradores sin desplegar

`verificar-borradores.yml` usa el árbol de fusión propuesto del PR y el SHA de su base. También admite el push solo de la rama inicial de ensayo. No envía el sitio a Pages: el contenedor oficial de Jekyll construye una copia y GitHub conserva como artefacto únicamente los XML de prueba y el informe. El flujo de producción y la configuración de Pages quedan intactos.

La comprobación repite el generador de artículos dos veces y exige el mismo XML, ejecuta el verificador de publicación contra el HTML de Jekyll y muestra altas, bajas y Normativa en el resumen de Actions. La base anterior al arreglo admite 0 entradas de Normativa; la prueba de guías autónomas de #659 o una base donde ya existe la URL activan la exigencia de exactamente 1. Si la URL está presente, su HTML debe existir, ser indexable y declarar canonical exacta. La compilación no significa que Google haya indexado la página.

## Bajas previstas

Usa `sitemap-retiros.tsv` solo para una retirada clínica revisada. Anota en la misma revisión una URL exacta y un motivo, separados por un tabulador. No hay patrones admitidos. Una fila nueva solo sirve para el cambio de la candidata actual y debe coincidir con una baja real; una fila heredada nunca autoriza una regresión nueva. Si la ficha sigue servida en el artefacto, debe tener noindex. No hay retiradas autorizadas de partida. Para la retirada prevista de #638, añadir la lista exacta en su candidata, después de cotejar base, XML y HTML y sin reutilizar el registro para otras bajas.

## Reproducir
- `python3 .github/ci/test_sitemap.py`: siete casos de sitemap sobre archivos de prueba, sin red.
- `python3 .github/ci/sitemap.py BASE CANDIDATA PRIMER_XML`: espera sitemap generado de base, XML de candidata de primera y segunda pasadas y salida real de Jekyll en `CANDIDATA/_site`.
- El navegador y la revisión clínica no se consideran verificados por esta CI. El HTML de Normativa se comprueba por presencia, canonical y robots; el resto de QA visual se registra por borrador.

## Control sanitario en la salida real

La regla se activa si el inventario declara `indexacionClinica: false`. Deriva todas las fichas clínicas, categorías y páginas de bienestar desde los inventarios, añade coriza del blog y excluye la portada. Exige HTML construido con `noindex` y ausencia en el XML incluso para una ficha nueva. Una prueba negativa demuestra que faltar del XML no basta si el HTML sigue indexable. Solo la huella exacta del inventario histórico puede carecer del marcador; si aparece un inventario distinto sin él o con otro valor, el control falla en lugar de omitirlo. La lista genérica de retiros del XML se mantiene vacía.
