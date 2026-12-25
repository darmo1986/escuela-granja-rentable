# Fase 5 — estándar editorial y revisión periódica

La plantilla siguiente define cuándo una guía prioritaria está lista para publicar y cómo dejar trazable su revisión. Es una propuesta editorial interna en una rama separada; no modifica páginas públicas ni atribuye a Juan experiencia de campo o titulación veterinaria.

**Fecha:** 20 de diciembre de 2026
**Base de código:** `origin/main`, commit `888ff60f4ae99195e53965825ea0fd5763aa5535`.
**Estado:** entregable documental para revisión. No se ha editado ni publicado contenido de las guías piloto.

## Checklist de «listo para publicar»

Marcar cada punto como cumplido o no aplicable e indicar el motivo. Una guía no queda lista si falta una fuente necesaria, la jurisdicción está sin definir, una simulación parece observación o no se sabe quién responde por la autoría.

- [ ] **Problema:** el texto responde una pregunta concreta y declara qué decisión educativa ayuda a tomar.
- [ ] **Audiencia y alcance:** especifica especie, etapa, destino y escala pertinentes. Distingue autoconsumo, lote pequeño y producción comercial cuando cambie la orientación.
- [ ] **Jurisdicción:** identifica país y, si corresponde, región, estado o municipio. Si la guía es general, declara ese alcance y no extrapola requisitos entre países.
- [ ] **Fechas:** consigna primera publicación, revisión real más reciente y fecha de consulta de cada fuente que pueda cambiar. No renovar una fecha sin revisar el contenido.
- [ ] **Autoría:** identifica a la persona autora o al equipo que elaboró el texto y describe su función real. No implica experiencia de granja, titulación, aval o revisión profesional que no esté documentada y autorizada.
- [ ] **Fuentes junto a las afirmaciones:** cada afirmación normativa o técnica importante lleva su enlace cerca del texto. Los trámites remiten a la autoridad primaria de la jurisdicción. Las fuentes técnicas se identifican por nombre y alcance.
- [ ] **Tipo de afirmación:** separa dato de una fuente, resultado de estudio, cálculo, recomendación editorial, experiencia documentada y ejemplo simulado. Rotula los ejemplos ficticios.
- [ ] **Método y supuestos:** las cifras calculadas indican fórmula, unidades, período, denominador y supuestos. Las observaciones propias identifican procedencia y método. No completar campos por inferencia.
- [ ] **Límites:** dice para qué especies, escalas o lugares no se ha verificado la orientación y qué no permite concluir la información usada.
- [ ] **Siguiente paso:** ofrece una acción educativa o un recurso relacionado que sí exista y esté revisado. No presenta una herramienta o escenario como prueba de resultados.
- [ ] **Derivación profesional:** indica cuándo parar la lectura y consultar a un veterinario o a la autoridad competente. Las fichas de salud no diagnostican ni incluyen dosis o protocolos clínicos.
- [ ] **Enlaces y consistencia:** funcionan los enlaces citados e internos; autoría, fecha, metadatos y encabezados coinciden con el contenido.
- [ ] **Registro de revisión:** quedan anotados la decisión, quien revisó, fecha, versión o commit, cambios relevantes y próxima fecha objetivo.

## Ficha editorial para completar

Copiar esta ficha al expediente de la guía o al registro editorial que el equipo adopte. No rellenar una ausencia con una suposición.

```text
Título y URL:
Pregunta que resuelve:
Público, especie y etapa:
Escala o sistema de producción:
Jurisdicción y alcance:
Fecha de primera publicación:
Fecha de última revisión sustantiva:
Autoría y función real:
Revisión profesional externa (si existe; persona, alcance, fecha y autorización):

Afirmaciones que requieren respaldo:
- Afirmación / ubicación en la página:
  Tipo: fuente / estudio / cálculo / recomendación editorial / observación / simulación
  Fuente y enlace:
  Fecha de consulta:
  Jurisdicción, población o alcance:
  Supuesto o límite:

Cálculos, datos o ejemplos:
Unidades, período y denominador:
Qué no permite concluir:
Siguiente paso para el lector:
Cuándo consultar a veterinario o autoridad:
Enlaces internos verificados:
Resultado: listo / pendiente / retirar temporalmente
Motivo y cambios:
Revisor y fecha:
Versión, commit o PR:
Próxima revisión prevista:
```

## Revisión periódica trazable

Como pauta editorial inicial, revisar las guías estables al menos una vez cada 12 meses y las que dependen de trámites, alertas sanitarias o especificaciones técnicas cambiantes cada 6 meses. Estos intervalos son una propuesta interna, no un plazo legal ni una pauta veterinaria. Una novedad oficial, una fuente corregida, un error confirmado o un cambio de alcance activa una revisión inmediata, sin esperar al siguiente vencimiento.

En cada revisión, comprobar las fuentes desde las afirmaciones correspondientes, la fecha de consulta, la jurisdicción y el alcance. Volver a probar los enlaces, los cálculos y la separación entre fuente, recomendación y ejemplo. Confirmar que la autoría y las derivaciones profesionales siguen siendo correctas. Si una afirmación clave deja de estar respaldada, marcar la página pendiente y corregirla o retirarla temporalmente.

Conservar una fila por revisión, incluso cuando no cambie el texto. El registro mínimo es: URL, fecha, versión examinada, revisor, disparador o vencimiento, fuentes consultadas, cambios, decisión y siguiente fecha. En una revisión con cambios, enlazar el commit o PR que los contiene; no registrar como publicada una modificación que siga únicamente en un PR.

| URL o recurso | Revisión más reciente | Próxima revisión | Disparador | Fuentes consultadas | Decisión y enlace al cambio |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Aplicación piloto a recursos existentes

La aplicación piloto usa tres páginas públicas y los documentos que describen sus fuentes y controles. Se limita al HTML de `origin/main` y no equivale a revisar todas las fichas enlazadas ni a aprobar cambios públicos.

| Recurso | Qué aporta al estándar | Acción editorial que queda registrada |
|---|---|---|
| [`quienes-somos.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/quienes-somos.html) | Presenta una atribución de publicación y describe el papel del Equipo editorial y sus límites. [1] | Usar la página solo como punto de contraste para autoría y alcance. Confirmar en cada guía quién la escribió y qué revisión ocurrió. Esta Fase 5 no actualiza la página ni resuelve decisiones legales pendientes. |
| [`fuentes-alimentacion-automatica-20261216.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_documentacion/fuentes-alimentacion-automatica-20261216.md) | La revisión está fechada el 16 de diciembre de 2026, enumera 21 destinos externos distintos y aclara que no se probaron equipos. Distingue especificaciones citadas de una prueba física. [2] | Una guía derivada debe enlazar la especificación al fabricante y no describirla como rendimiento medido. Con la cadencia propuesta, fijar revisión para el 16 de junio de 2027 o antes si cambia una fuente. |
| [`LEEME.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_fuentes/enfermedades/LEEME.md) y [`articulos.json`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_fuentes/enfermedades/articulos.json) | La documentación describe el formato y los controles del generador; el catálogo separa borradores y fichas completas. Esos controles técnicos no sustituyen la revisión de fuentes ni una revisión veterinaria. [3] [4] | En cada ficha sanitaria, registrar fuentes y fecha, derivación veterinaria y canal oficial pertinente para la jurisdicción. No presentar el resultado del generador como validación clínica. |
| [`zona-academica-revision-20261216.md`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_documentacion/zona-academica-revision-20261216.md) | El registro califica la revisión como documental y de software, menciona asistencia de IA y deja pendiente una revisión veterinaria nominal. [5] | Mantener explícitos el alcance y el estado de cualquier revisión. No nombrar a un profesional como revisor ni atribuirle aval sin evidencia y autorización. |

### Guías públicas de la muestra

| Guía en `main` | Evidencia observada | Resultado de la plantilla y siguiente control |
|---|---|---|
| [`material-profesional/alimentacion-automatica.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/material-profesional/alimentacion-automatica.html) | Declara especies y sistemas, muestra revisión del 16 de diciembre de 2026 y próxima fecha del 16 de junio de 2027. El cierre dice que Juan es creador educativo y no ha probado esos equipos. Sus ejemplos numéricos se identifican como ficticios. [6] | Cumple varios campos de fecha, autoría y clasificación de ejemplos. La ficha editorial aún debe registrar lector y escala previstos; la próxima revisión queda anotada según el intervalo interno propuesto. |
| [`enfermedades.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/enfermedades.html) | El índice muestra el límite de no diagnóstico y deriva al veterinario. Para muertes repentinas o varias aves enfermas indica avisar a sanidad animal, pero no identifica un canal por país. El HTML del índice no muestra fecha de revisión ni autoría nominal. [7] | Pendiente de completar la ficha de revisión del índice y registrar su alcance geográfico. Antes de tratarlo como orientación localizada, revisar cada ficha y asociar las derivaciones oficiales a la jurisdicción correspondiente. |
| [`pollos-engorde.html`](https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/pollos-engorde.html) | La portada presenta ocho fichas y dice que sus cifras proceden de guías genéticas o estudios citados. El HTML de portada no muestra fecha de revisión ni autoría nominal. [8] | Pendiente de registrar fecha, autoría editorial y audiencia/escala. La portada enlaza ocho fichas; el control de fuente, jurisdicción, supuestos y límites debe hacerse por ficha antes de marcar el conjunto como revisado. |

La muestra no otorga un estado global de «listo para publicar» a ninguna sección del sitio. Las páginas se mantienen sin cambios en esta Fase 5; cada pendiente requiere una revisión editorial posterior y, si implica edición, un PR separado.

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/quienes-somos.html "Página Quiénes somos en la base auditada"
[2]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_documentacion/fuentes-alimentacion-automatica-20261216.md "Revisión de fuentes sobre alimentación automática"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_fuentes/enfermedades/LEEME.md "Formato, generación y controles de fichas sanitarias"
[4]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_fuentes/enfermedades/articulos.json "Catálogo editorial de fichas sanitarias"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/_documentacion/zona-academica-revision-20261216.md "Registro de revisión de la zona académica"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/material-profesional/alimentacion-automatica.html "Guía de alimentación automática en la base auditada"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/enfermedades.html "Índice de enfermedades en la base auditada"
[8]: https://github.com/darmo1986/escuela-granja-rentable/blob/888ff60f4ae99195e53965825ea0fd5763aa5535/pollos-engorde.html "Portada de fichas de pollos de engorde en la base auditada"
