# Cierre del lote 4 de enlazado interno de la auditoría SEO #869

**Resultado:** el lote 4 agota los enlaces que hoy pueden añadirse sin duplicados y sin editar archivos implicados en otros PR abiertos. No se añadió ningún enlace HTML. Este PR conserva el cierre y el inventario de diferidos para revalidarlos después de las fusiones.

## Alcance y comprobación
La matriz de recomendaciones de #869 (filas 2442–2594) contiene 153 propuestas. Se contrastó cada fila con `origin/main` y con los PR abiertos del repositorio el 21 de diciembre de 2026. En esa consulta había 185 PR abiertos que modificaban 1476 rutas únicas. El checkout de `main` usado fue `b1bc8a53428a0af9313c5b9381c7eced25e3ee47`.
Los lotes #870, #872 y #874 ya aplicaron 20 enlaces. Seis propuestas ya estaban enlazadas en `main`; se dejan sin duplicar. No quedan propuestas elegibles tras esos filtros.
La conclusión se refiere al estado actual de `main`. Los diferidos requieren una nueva comprobación después de las fusiones; no se consideran aplicables ahora.

## Diferidos que dependen de PR abiertos
La tabla conserva todas las filas no aplicadas que requieren fusión o revisión de cambios en el origen o destino. Las anclas se transcriben de la matriz #869. Tras cada fusión, revisar que el HTML y el contexto sigan siendo válidos y comprobar que el enlace no se haya incorporado ya.

| Fila #869 | Prioridad | Fuente → destino | Ancla exacta propuesta | Dependencia / motivo |
|---:|:---:|---|---|---|
| 2443 | media | `blog/agua-gallinas-ponedoras-bebederos.html` → `blog/codornices-agua-bebederos.html` | selección de bebederos para codornices | Fuente publicada, pero modificada por PR abierto #66, #67, #870. |
| 2444 | media | `blog/agua-gallinas-ponedoras-bebederos.html` → `material-profesional/bebederos-avicolas.html` | sistemas de bebida avícolas por especie y escala | Fuente publicada, pero modificada por PR abierto #66, #67, #870. Destino aún no publicado en main; depende de PR #836. |
| 2445 | media | `blog/agua-gallinas-ponedoras.html` → `blog/agua-pollos-engorde-bebederos-manejo.html` | agua y bebederos para pollos de engorde | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2446 | media | `blog/agua-gallinas-ponedoras.html` → `blog/codornices-agua-bebederos.html` | bebederos y acceso al agua para codornices | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2447 | media | `blog/alimentacion-gallinas-ponedoras.html` → `blog/alimentacion-pollos-engorde-fases.html` | alimentación de pollos de engorde por fases | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2448 | media | `blog/alimentacion-gallinas-ponedoras.html` → `blog/alimentacion-gallinas-por-etapas.html` | alimentación de las gallinas por etapas | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2454 | media | `blog/fotoperiodo-gallinas-ponedoras.html` → `blog/primer-huevo-pollitas-que-esperar.html` | madurez sexual | Fuente publicada, pero modificada por PR abierto #30, #66, #67, #870. |
| 2455 | media | `blog/fotoperiodo-gallinas-ponedoras.html` → `material-profesional/equipamiento-escala-avicola.html` | equipos adecuados para el ambiente del gallinero | Fuente publicada, pero modificada por PR abierto #30, #66, #67, #870. Destino aún no publicado en main; depende de PR #803. |
| 2457 | media | `blog/gallinas-ponedoras.html` → `material-profesional/equipamiento-escala-avicola.html` | Equipamiento avícola por especie y escala | Fuente publicada, pero modificada por PR abierto #24, #28, #30, #66, #67. Destino aún no publicado en main; depende de PR #803. |
| 2458 | media | `blog/gallinas-ponedoras.html` → `material-profesional/saltos-escala-avicola.html` | Saltos de escala avícola: espacio, equipo y trámites | Fuente publicada, pero modificada por PR abierto #24, #28, #30, #66, #67. Destino aún no publicado en main; depende de PR #804. |
| 2460 | media | `blog/levante-pollitas-0-18-semanas.html` → `material-profesional/equipamiento-escala-avicola.html` | Material que te hace falta para organizar el levante de pollitas | Fuente publicada, pero modificada por PR abierto #30, #66, #67, #870. Destino aún no publicado en main; depende de PR #803. |
| 2466 | media | `blog/primer-huevo-pollitas-que-esperar.html` → `blog/fotoperiodo-gallinas-ponedoras.html` | manejo del fotoperiodo en ponedoras | Fuente publicada, pero modificada por PR abierto #870. |
| 2467 | media | `blog/primer-huevo-pollitas-que-esperar.html` → `blog/alimentacion-gallinas-ponedoras.html` | alimentación de las gallinas ponedoras | Fuente publicada, pero modificada por PR abierto #870. |
| 2471 | media | `blog/alimentacion-pollos-engorde-fases.html` → `blog/agua-pollos-engorde-bebederos-manejo.html` | agua accesible | Fuente publicada, pero modificada por PR abierto #66, #67, #870. |
| 2472 | media | `blog/comedero-para-pollitos-como-elegir.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento avícola por especie y escala | Destino aún no publicado en main; depende de PR #803. |
| 2475 | media | `blog/criar-pollitos-30-dias.html` → `blog/pienso-iniciador-pollitos.html` | pienso iniciador para pollitos | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2476 | media | `blog/criar-pollitos-30-dias.html` → `blog/levante-pollitas-0-18-semanas.html` | levante de pollitas de 0 a 18 semanas | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2477 | baja | `blog/criar-pollitos-30-dias.html` → `blog/agua-pollos-engorde-bebederos-manejo.html` | manejo del agua en pollos de engorde | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2479 | media | `blog/densidad-pollos-engorde-metro.html` → `blog/frio-pollos-engorde-calor-manejo.html` | manejo del calor y la ventilación | Fuente publicada, pero modificada por PR abierto #870. |
| 2480 | media | `blog/densidad-pollos-engorde-metro.html` → `blog/peso-pollos-engorde-seguimiento.html` | control semanal del peso del lote | Fuente publicada, pero modificada por PR abierto #870. |
| 2481 | media | `blog/frio-pollos-engorde-calor-manejo.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento avícola por especie y escala | Destino aún no publicado en main; depende de PR #803. |
| 2482 | media | `blog/frio-pollos-engorde-calor-manejo.html` → `material-profesional/bebederos-avicolas.html` | sistemas de bebida avícolas | Destino aún no publicado en main; depende de PR #836. |
| 2486 | media | `blog/pienso-iniciador-pollitos.html` → `blog/levante-pollitas-0-18-semanas.html` | guía de levante de futuras ponedoras de 0 a 18 semanas | Fuente publicada, pero modificada por PR abierto #66, #67. |
| 2487 | baja | `blog/pienso-iniciador-pollitos.html` → `blog/criar-pollitos-30-dias.html` | manejo de los primeros 30 días de los pollitos | Fuente publicada, pero modificada por PR abierto #66, #67. |
| 2488 | alta | `blog/pollos-de-engorde.html` → `blog/alimentacion-pollos-engorde-fases.html` | alimentación de pollos de engorde por fases | Fuente publicada, pero modificada por PR abierto #24, #28, #30, #66, #67. |
| 2489 | media | `blog/pollos-de-engorde.html` → `blog/conversion-alimenticia-pollos-engorde.html` | calcular la conversión alimenticia | Fuente publicada, pero modificada por PR abierto #24, #28, #30, #66, #67. |
| 2497 | media | `blog/codornices-agua-bebederos.html` → `material-profesional/bebederos-avicolas.html` | guía de bebederos avícolas por especie y escala | Fuente publicada, pero modificada por PR abierto #872. Destino aún no publicado en main; depende de PR #836. |
| 2499 | media | `blog/codornices-alojamiento-seguro.html` → `material-profesional/bebederos-avicolas.html` | bebida | Destino aún no publicado en main; depende de PR #836. |
| 2500 | media | `blog/codornices-alojamiento-seguro.html` → `material-profesional/equipamiento-escala-avicola.html` | dimensionamiento técnico | Destino aún no publicado en main; depende de PR #803. |
| 2501 | baja | `blog/codornices-alojamiento-seguro.html` → `material-profesional/saltos-escala-avicola.html` | tipo de recinto y los recursos | Destino aún no publicado en main; depende de PR #804. |
| 2503 | baja | `blog/codornices-calor-frio-ventilacion.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento avícola por especie y escala | Fuente publicada, pero modificada por PR abierto #872. Destino aún no publicado en main; depende de PR #803. |
| 2505 | baja | `blog/codornices-grupos-picaje.html` → `blog/codornices-ponedoras-cuidados.html` | rutina de cuidados y registros | Fuente publicada, pero modificada por PR abierto #872. |
| 2506 | media | `blog/codornices-ponedoras-cuidados.html` → `blog/codornices-no-ponen-causas.html` | qué revisar si baja la puesta | Fuente publicada, pero modificada por PR abierto #870. |
| 2510 | media | `blog/codornices-ponedoras-cuidados.html` → `blog/huevos-codorniz-recoger-limpiar-conservar.html` | recoger y conservar los huevos de codorniz | Fuente publicada, pero modificada por PR abierto #870. |
| 2511 | media | `blog/codornices-ponedoras-cuidados.html` → `blog/codornices-no-ponen-causas.html` | causas de una bajada de puesta | Fuente publicada, pero modificada por PR abierto #870. |
| 2513 | baja | `blog/codornices-primeros-siete-dias.html` → `blog/codornices-agua-bebederos.html` | manejo del agua y bebederos para codornices | Fuente publicada, pero modificada por PR abierto #872. |
| 2514 | alta | `blog/codornices-senales-enfermedad.html` → `enfermedades/notificacion-por-pais.html` | canales oficiales de notificación por país | Fuente publicada, pero modificada por PR abierto #874. Destino aún no publicado en main; depende de PR #802. |
| 2515 | media | `blog/codornices-senales-enfermedad.html` → `material-profesional/bebederos-avicolas.html` | sistemas de bebida avícolas por especie y escala | Fuente publicada, pero modificada por PR abierto #874. Destino aún no publicado en main; depende de PR #836. |
| 2517 | media | `blog/huevos-codorniz-recoger-limpiar-conservar.html` → `blog/codornices-ponedoras-cuidados.html` | rutina de cuidados de las codornices ponedoras | Fuente publicada, pero modificada por PR abierto #529, #574. |
| 2518 | baja | `blog/huevos-codorniz-recoger-limpiar-conservar.html` → `registro-codorniz-huevos.html` | registro de codornices para huevos | Fuente publicada, pero modificada por PR abierto #529, #574. |
| 2520 | media | `blog/aspergilosis-aves.html` → `blog/criar-pollitos-30-dias.html` | guía de los primeros 30 días de los pollitos | Fuente publicada, pero modificada por PR abierto #66, #67. |
| 2521 | baja | `blog/aspergilosis-aves.html` → `blog/codornices-senales-enfermedad.html` | señales de alarma en codornices | Fuente publicada, pero modificada por PR abierto #66, #67. |
| 2522 | media | `blog/enfermedades-comunes-gallinas.html` → `enfermedades/coriza.html` | Coriza infecciosa | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2523 | media | `blog/enfermedades-comunes-gallinas.html` → `enfermedades/coccidiosis.html` | Coccidiosis | Fuente publicada, pero modificada por PR abierto #30, #66, #67. |
| 2524 | media | `blog/enfermedades-comunes-gallinas.html` → `enfermedades/notificacion-por-pais.html` | avisa a las autoridades de sanidad animal | Fuente publicada, pero modificada por PR abierto #30, #66, #67. Destino aún no publicado en main; depende de PR #802. |
| 2525 | media | `blog/gumboro-pollitos.html` → `enfermedades/notificacion-por-pais.html` | canales oficiales de notificación por país | Fuente publicada, pero modificada por PR abierto #66, #67. Destino aún no publicado en main; depende de PR #802. |
| 2526 | alta | `enfermedades.html` → `enfermedades/notificacion-por-pais.html` | Ver guía de notificación por país | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #162, #580, #638, #802. Destino aún no publicado en main; depende de PR #802. |
| 2528 | media | `enfermedades/acaro-rojo.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2529 | alta | `enfermedades/bronquitis.html` → `enfermedades/notificacion-por-pais.html` | canales oficiales de notificación por país | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. Destino aún no publicado en main; depende de PR #802. |
| 2531 | media | `enfermedades/categoria/carencias.html` → `blog/alimentacion-gallinas-ponedoras.html` | guía de alimentación de gallinas ponedoras | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2532 | baja | `enfermedades/categoria/carencias.html` → `blog/codornices-alimentacion-por-etapas.html` | alimentación de codornices por etapas | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2533 | media | `enfermedades/categoria/digestivas.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2534 | alta | `enfermedades/categoria/parasitarias.html` → `enfermedades/lombrices.html` | Lombrices | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2535 | media | `enfermedades/categoria/parasitarias.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2536 | media | `enfermedades/categoria/pollitos.html` → `blog/gumboro-pollitos.html` | Gumboro en pollitos: signos, contagio y prevención | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2537 | media | `enfermedades/categoria/pollitos.html` → `blog/aspergilosis-aves.html` | Aspergilosis en gallinas y pollitos: causas y prevención | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2538 | media | `enfermedades/categoria/puesta.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2539 | alta | `enfermedades/categoria/respiratorias.html` → `enfermedades/bronquitis.html` | bronquitis infecciosa | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2540 | alta | `enfermedades/categoria/respiratorias.html` → `enfermedades/micoplasma.html` | micoplasma | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2541 | media | `enfermedades/categoria/respiratorias.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2542 | alta | `enfermedades/categoria/viricas.html` → `enfermedades/gripe-aviar.html` | Gripe aviar | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2543 | alta | `enfermedades/categoria/viricas.html` → `enfermedades/newcastle.html` | Newcastle | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2544 | alta | `enfermedades/coccidiosis.html` → `blog/criar-pollitos-30-dias.html` | pollitos | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2545 | media | `enfermedades/coccidiosis.html` → `blog/bioseguridad-10-puntos-granja.html` | Lava la criadora entre lotes | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2546 | alta | `enfermedades/coriza.html` → `enfermedades/gripe-aviar.html` | gripe aviar | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2547 | alta | `enfermedades/coriza.html` → `enfermedades/newcastle.html` | Newcastle | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2548 | media | `enfermedades/coriza.html` → `enfermedades/notificacion-por-pais.html` | canales oficiales de notificación por país | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. Destino aún no publicado en main; depende de PR #802. |
| 2549 | alta | `enfermedades/gripe-aviar.html` → `enfermedades/notificacion-por-pais.html` | canales oficiales de notificación por país | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. Destino aún no publicado en main; depende de PR #802. |
| 2550 | media | `enfermedades/gripe-aviar.html` → `blog/bioseguridad-10-puntos-granja.html` | guía de bioseguridad para la granja | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2551 | media | `enfermedades/gripe-aviar.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2552 | alta | `enfermedades/categoria/parasitarias.html` → `enfermedades/lombrices.html` | Lombrices | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638. |
| 2553 | media | `enfermedades/lombrices.html` → `enfermedades/parte-observacion-lote.html` | parte de observación del lote | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2554 | alta | `enfermedades.html` → `enfermedades/marek.html` | Marek | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #162, #580, #638, #802. |
| 2555 | alta | `enfermedades/micoplasma.html` → `enfermedades/coriza.html` | coriza | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2556 | alta | `enfermedades/micoplasma.html` → `enfermedades/bronquitis.html` | bronquitis | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2557 | media | `enfermedades/micoplasma.html` → `blog/bioseguridad-10-puntos-granja.html` | Cuarentena de aves nuevas | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2558 | media | `enfermedades/newcastle.html` → `blog/bioseguridad-10-puntos-granja.html` | Bioseguridad estricta | Fuente publicada, pero modificada por PR abierto #22, #23, #24, #25, #27, #28, #29, #30, #66, #580, #638, #686. |
| 2560 | media | `enfermedades/parte-observacion-lote.html` → `enfermedades/notificacion-por-pais.html` | canales oficiales de notificación por país | Destino aún no publicado en main; depende de PR #802. |
| 2566 | media | `blog/bioseguridad-10-puntos-granja.html` → `blog/codornices-cuarentena-bioseguridad.html` | bioseguridad y cuarentena de codornices | Fuente publicada, pero modificada por PR abierto #30, #66, #67, #530, #841. |
| 2567 | media | `blog/bioseguridad-10-puntos-granja.html` → `blog/codornices-limpieza-cama.html` | rutina de limpieza entre lotes | Fuente publicada, pero modificada por PR abierto #30, #66, #67, #530, #841. |
| 2573 | media | `ayudas-avicultura/argentina/index.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento avícola por especie y escala | Fuente aún fuera de main; en PR #834. Destino aún no publicado en main; depende de PR #803. |
| 2574 | media | `ayudas-avicultura/argentina/index.html` → `material-profesional/saltos-escala-avicola.html` | qué cambia al ampliar una explotación avícola | Fuente aún fuera de main; en PR #834. Destino aún no publicado en main; depende de PR #804. |
| 2578 | media | `ayudas-avicultura/index.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento avícola por especie y escala | Fuente aún fuera de main; en PR #834. Destino aún no publicado en main; depende de PR #803. |
| 2579 | media | `ayudas-avicultura/index.html` → `material-profesional/saltos-escala-avicola.html` | pasar de autoconsumo a pequeña y producción comercial | Fuente aún fuera de main; en PR #834. Destino aún no publicado en main; depende de PR #804. |
| 2580 | media | `ayudas-avicultura/mexico/index.html` → `blog/empezar-con-10-gallinas-ponedoras.html` | guía para empezar con gallinas ponedoras | Fuente aún fuera de main; en PR #834. |
| 2581 | alta | `ayudas-avicultura/mexico/index.html` → `enfermedades/gripe-aviar.html` | signos de gripe aviar y qué hacer ante una sospecha | Fuente aún fuera de main; en PR #834. |
| 2582 | media | `ayudas-avicultura/peru/index.html` → `blog/alimentacion-gallinas-ponedoras.html` | guía de alimentación de gallinas ponedoras | Fuente aún fuera de main; en PR #834. |
| 2584 | media | `enfermedades/notificacion-por-pais.html` → `ayudas-avicultura/mexico/index.html` | Consulta también los apoyos oficiales para avicultura en México | Fuente aún fuera de main; en PR #802. Destino aún no publicado en main; depende de PR #834. |
| 2585 | media | `enfermedades/notificacion-por-pais.html` → `ayudas-avicultura/espana/index.html` | Ver ayudas oficiales para avicultura en España por comunidad autónoma | Fuente aún fuera de main; en PR #802. Destino aún no publicado en main; depende de PR #834. |
| 2586 | baja | `enfermedades/notificacion-por-pais.html` → `ayudas-avicultura/argentina/index.html` | Consultar la ayuda oficial para agricultura familiar avícola en Buenos Aires | Fuente aún fuera de main; en PR #802. Destino aún no publicado en main; depende de PR #834. |
| 2587 | alta | `material-profesional/bebederos-avicolas.html` → `blog/agua-gallinas-ponedoras-bebederos.html` | bebederos y limpieza para gallinas ponedoras | Fuente aún fuera de main; en PR #836. |
| 2588 | alta | `material-profesional/bebederos-avicolas.html` → `blog/agua-pollos-engorde-bebederos-manejo.html` | manejo del agua en pollos de engorde | Fuente aún fuera de main; en PR #836. |
| 2589 | media | `material-profesional/bebederos-avicolas.html` → `blog/codornices-agua-bebederos.html` | acceso al agua en codornices | Fuente aún fuera de main; en PR #836. |
| 2590 | alta | `material-profesional/bebederos-avicolas.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento por especie y escala | Fuente aún fuera de main; en PR #836. Destino aún no publicado en main; depende de PR #803. |
| 2591 | media | `material-profesional/saltos-escala-avicola.html` → `material-profesional/equipamiento-escala-avicola.html` | equipamiento para cada especie y escala | Fuente aún fuera de main; en PR #804. Destino aún no publicado en main; depende de PR #803. |
| 2592 | alta | `guias.html` → `material-profesional/saltos-escala-avicola.html` | Saltos de escala avícola | Fuente publicada, pero modificada por PR abierto #8, #22, #23, #24, #25, #27, #28, #29, #30, #66, #123, #274, #284, #603, #653, #679, #697, #717, #803, #804, #836. Destino aún no publicado en main; depende de PR #804. |
| 2593 | media | `normativa-avicola/index.html` → `material-profesional/saltos-escala-avicola.html` | qué cambia al ampliar una explotación avícola | Fuente publicada, pero modificada por PR abierto #658, #794, #795, #796, #797, #799, #800, #801, #834. Destino aún no publicado en main; depende de PR #804. |
| 2594 | media | `material-profesional/alimentacion-automatica.html` → `material-profesional/saltos-escala-avicola.html` | espacio, trámites y trabajo al ampliar una explotación | Fuente publicada, pero modificada por PR abierto #653, #803. Destino aún no publicado en main; depende de PR #804. |

## Propuestas ya cubiertas o fuera de alcance
**Ya aplicadas:** nueve enlaces en #870, ocho en #872 y tres en #874. No se repitieron.
**Ya existentes en `main`:** las filas 2452, 2527, 2530, 2559, 2561, 2568. Enlaces detectados:
- Fila 2452: `blog/empezar-con-10-gallinas-ponedoras.html` → `enfermedades.html` — «signos de enfermedad».
- Fila 2527: `blog/enfermedades-comunes-gallinas.html` → `enfermedades.html` — «Consulta la biblioteca de enfermedades».
- Fila 2530: `enfermedades/bronquitis.html` → `hoja-registro-puesta.html` — «registrar la caída de puesta y los cambios del lote».
- Fila 2559: `enfermedades.html` → `enfermedades/parte-observacion-lote.html` — «Abrir el parte de observación del lote».
- Fila 2561: `enfermedades/categoria/parasitarias.html` → `enfermedades/acaro-rojo.html` — «ácaro rojo y piojos».
- Fila 2568: `blog/bioseguridad-10-puntos-granja.html` → `enfermedades.html` — «guía de enfermedades de gallinas y pollos».

**Fuera del bloque de razas, por instrucción:** filas 2450, 2456, 2461, 2462, 2463, 2470, 2474, 2485, 2490, 2491, 2492, 2493, 2494, 2495, 2496, 2565, 2569, 2570, 2571, 2572, 2575, 2576, 2577. No se editaron fichas, páginas de razas ni sus índices.

**Sin enlace por orientación comercial:** filas 2449, 2562, 2563, 2564, 2583. Todas apuntan a `material-profesional/alimentacion-automatica.html`, cuya página incluye presupuesto/ofertas y un flujo de adquisición de equipo.

**Destino no editorial:** fila 2519. `registro-codorniz-carne.html` tiene `noindex,follow`, canonical a `/app-codornices/carne/` y redirección inmediata.

## Cierre y siguiente verificación
No se modificaron páginas HTML, archivos de otros PR, `razas.html` ni `sitemap.xml`. No se inició sesión en Google ni se usó Search Console. No se enviará una solicitud de AdSense.
El pipeline de #869 queda cerrado para las relaciones actualmente aplicables entre páginas publicadas en `main`. La tabla anterior queda pendiente de revalidación tras las fusiones de los PR relacionados; esa revalidación será otro tramo y no se debe aplicar antes de que jefe maestro revise y fusione esos cambios.

### Conteo de control
| Estado de recomendación | Filas |
|---|---:|
| Aplicadas por #870/#872/#874 | 20 |
| Pendientes de fusiones de PR | 98 |
| Ya existentes en `main` | 6 |
| Fuera de alcance por razas | 23 |
| Excluidas por orientación comercial | 5 |
| Excluida por `noindex`/redirección | 1 |
| Elegibles restantes | 0 |
| Total de la matriz | 153 |
