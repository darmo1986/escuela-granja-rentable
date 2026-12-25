# Auditoría de contenido pobre #940 — lote 29

**Fecha:** 23 de diciembre de 2026

**Rama:** `audit/lote29-coccidiosis-pollitos-20261223`

**Entrega:** PR nueva contra `main`; se deja abierta y sin fusionar para revisión editorial.

## Hallazgo atendido

Se actualizó `blog/coccidiosis-pollitos.html`, fila 54 del inventario #940. La auditoría la clasifica como contenido pobre de severidad baja y recomienda mejorarla porque repetía las preguntas frecuentes y presentaba «90 %» sin una atribución identificable. Es una guía sobre pollitos, pertinente a la prioridad avícola del programa.

La fila 55, sobre cojera en gallinas, tiene severidad media, pero no se eligió: la PR abierta #729 modifica el manuscrito de esa página. No se tocó esa PR ni sus archivos. El informe del lote 1 dejó anotado que no había localizado una acción verificable para la página de coccidiosis; la fila 54 sí aparece en el inventario. La PR #941 no modificó sus archivos, por lo que este lote atiende ahora esa acción pendiente sin repetir sus cambios.

## Cambios

Se sincronizó el HTML con el manuscrito y se amplió la orientación observacional para que el lector pueda preparar una consulta veterinaria. La guía pide anotar qué signos se ven, cuántas aves muestran cambios, desde cuándo, si hubo muertes y qué ocurre con la cama y los bebederos. Incluye ejemplos prudentes y remite al veterinario para la evaluación.

Se retiraron las afirmaciones del HTML anterior sobre una edad «típica» de 3–6 semanas, la pérdida de media criadora en 48 horas y «90 % del control». También se eliminaron las respuestas FAQ repetidas, las recomendaciones de medicación y los enlaces a productos y tienda. El manuscrito lleva `sin_promociones: true`, de modo que el HTML no incorpora banners comerciales.

No se incluyen dosis, medicamentos, protocolos terapéuticos ni plazos de aplicación. Juan y Granja Rentable se presentan como creadores de contenido educativo, no como veterinarios.

## Fuentes verificadas y citadas

- [Manual Veterinario MSD — Coccidiosis en aves de producción](https://www.msdvetmanual.com/es/veterinary/aves-de-corral/coccidiosis-en-aves-de-producci%C3%B3n/coccidiosis-en-aves-de-producci%C3%B3n), última actualización indicada en la página: septiembre de 2024. Sustenta la variación de signos, la posibilidad de cuadros graves y la evaluación mediante pruebas fecales y hallazgos veterinarios.
- [Penn State Extension — Managing Chicken Coccidiosis in Small Flocks During Summer](https://extension.psu.edu/managing-chicken-coccidiosis-in-small-flocks-during-summer), actualizado el 20 de enero de 2026. Sustenta los signos descritos en infecciones intensas, la evaluación veterinaria o de laboratorio y la relación entre cama húmeda, contacto con heces y exposición.

Las fuentes se enlazan en el artículo. Se excluyeron sus detalles de tratamiento, medicación, edades y densidades para no convertir la guía en un protocolo clínico.

## Validaciones y alcance

- El generador `blog/generar.py` planificó todas las páginas en memoria con **cero errores**. Se escribió únicamente `blog/coccidiosis-pollitos.html`; no se aplicaron borrados ni se regeneraron otros archivos.
- El HTML contiene los enlaces a MSD y Penn State. No conserva las cifras o plazos retirados ni bloques de tienda, producto, banner de ebook o anuncios en el cuerpo.
- `git diff --check` no detectó errores de formato.
- No se consultó Search Console, no se inició sesión en Google y no se envió solicitud de AdSense.
- La fusión editorial de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` continúa diferida; no se modificó.
- Este lote no agota los hallazgos aplicables de #940, por lo que no es un documento de cierre de la auditoría.
