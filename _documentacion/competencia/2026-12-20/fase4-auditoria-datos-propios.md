# Fase 4 — auditoría y método para datos citables

**Fecha:** 20 de diciembre de 2026
**Base de código:** `origin/main`, commit `888ff60f4ae99195e53965825ea0fd5763aa5535`.
**Estado:** auditoría de alcance limitado y propuesta de ficha metodológica en esta rama; el cambio no está aún en producción. No se publica una tabla de datos propios ni se abre un formulario.

## Resultado de la auditoría

La página [`/datos-del-lote/`](https://granjarentable.com/datos-del-lote/) está accesible en producción. El HTML auditado en `main` tiene canonical propio y aparece en `sitemap.xml`. [1] [2]

En esa página, los resultados cuantitativos de investigaciones se enlazan a publicaciones externas. Los ejercicios de lotes, los recuentos de plumaje y los casos de incubación se identifican como simulados o ficticios. Las fórmulas permiten repetir cálculos, pero no son una observación de un lote. [1] [2]

En la copia revisada de `_fuentes/registros-granja/` están versionados `INVENTARIO.md`, `REVISION.md` y `comprobar.py`. Son documentación y comprobaciones de formatos, no archivos de observaciones avícolas. `_documentacion/datos-lote-20261216.md` registra el cotejo de referencias y ejemplos del recurso; no contiene un conjunto de mediciones propias publicable. La ficha de papel indica que sus campos no se envían ni guardan. [2] [3] [4] [5]

La auditoría se limita a esos recursos y al contenido de `datos-del-lote`. No afirma que no haya observaciones en cualquier otra parte del proyecto. La revisión no encontró en el alcance de esta fase una muestra de registros propios con procedencia, método y permisos suficientes para una primera tabla pública. [2] [3] [4] [5]

## Cambio de esta entrega

Esta rama añade a la página existente una sección visible «Cómo se clasifican las cifras de esta página», con enlace desde la introducción. Separa estudio externo, cálculo reproducible y simulación; describe los metadatos requeridos para futuras observaciones y explica que no hay un canal de envío de lectores en esta página. La publicación depende de la revisión y fusión del PR.

La sección no añade formulario ni envío de valores introducidos. No se atribuyen mediciones a Juan. No se cambian los ejemplos numéricos, el contenido clínico, la política legal, las páginas TSR ni la navegación compartida.

## Ficha mínima para una futura tabla

Una fila o agregado que se evalúe para publicación tendría que documentar:

| Campo | Qué identificar |
|---|---|
| Procedencia y tipo | Registro interno autorizado, aporte voluntario, cálculo, simulación o estudio externo. En observaciones, indicar quién registró y con qué fuente primaria disponible. |
| Período y unidad | Fechas, duración, unidad de análisis y definición de `n` (aves, ave-días, huevos, tandas, lotes u otra unidad pertinente). |
| Población | Especie, estirpe/línea y destino cuando se conozcan; edad/fase y sistema si son relevantes y están documentados. |
| Lugar | País o región con granularidad suficiente para contextualizar, sin coordenadas ni identificadores de granja que expongan a la persona. |
| Método | Instrumentos o criterio de medición, unidades, denominador, frecuencia, agrupación, transformaciones y control de calidad. |
| Integridad | Exclusiones con motivo, datos faltantes, cambios de protocolo y discrepancias conservadas. No completar por inferencia. |
| Permisos y límites | Consentimiento verificable para aportes de terceros, revisión de privacidad, riesgos de reidentificación, alcance de representación y límites causales. |

Los agregados no deben ocultar cómo se formó su denominador. Una app o una plantilla que guarda información introducida por quien la usa es una herramienta, no una muestra de datos del sitio.

## Condiciones previas a recibir aportes de lectores

No se habilitó un canal para aportar registros destinados a publicación ni se solicitaron archivos o casos. Antes de diseñarlo se requiere definir la finalidad, los campos mínimos, quién moderará, el procedimiento de consentimiento y retiro, la seguridad y retención, el uso de ubicación, la anonimización y el aviso de privacidad pertinente. No se deben pedir datos sensibles de una explotación sin decisión y consentimiento expresos. Esta entrega no resuelve la revisión legal aparcada ni sustituye esa decisión.

## Próximo paso condicionado

Si el responsable localiza registros primarios autorizados, primero se preparará una muestra anonimizada y reproducible para revisión privada. Solo después de verificar procedencia, método, consentimiento y límites se propondrá una tabla pública, con cada cifra rotulada como observación, aporte, cálculo o fuente externa. Si no aparece material apto, la ficha metodológica queda como la entrega de Fase 4 y no se fabrican datos para rellenar el vacío.

## References

[1]: https://granjarentable.com/datos-del-lote/ "Datos del lote avícola, página pública"
[2]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/datos-del-lote/index.html "HTML de datos del lote en la base auditada"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_fuentes/registros-granja/INVENTARIO.md "Inventario de registros y herramientas"
[4]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_fuentes/registros-granja/REVISION.md "Revisión de propuestas de registros"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_documentacion/datos-lote-20261216.md "Cotejo documental del recurso de datos del lote"
