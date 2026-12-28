# Bloque 2 — legales y coherencia de autoría

**Corte:** 27 de diciembre de 2026, 00:41 UTC. **Base:** `origin/main` en `ee627ce8ec003963bdfaeb16fffbfaf6019edc0c`, sin cambios respecto del corte de #1109. Este informe audita el texto de esa base; no modifica ni aprueba los textos legales. [1] [2]

**Dictamen del corte:** las seis rutas legales/contacto existen y responden HTTP 200. La presentación observada de Juan es educativa y no se atribuye credencial veterinaria o de avicultor en la muestra. La coherencia global **suspende** por discrepancias verificables sobre afiliación y medio de pago. La conclusión final queda **bloqueada** hasta que se resuelvan las PR abiertas que pisan estas páginas y Juan revise el texto legal definitivo.

## Cambios respecto al plan #1109

| Punto del plan | Evidencia del corte | Resultado |
|---|---|---|
| Base de revisión | `origin/main` continúa en `ee627ce8`; #1109 y #1110 siguen abiertas y mergeables, cada una con su propio documento. | Sin cambio de base; no se tomó contenido de ramas de PR como si estuviera en `main`. |
| Páginas legales y de contacto | Aviso legal, privacidad, cookies, condiciones de venta, contacto y quiénes somos están en `main`; GET público seguido de redirecciones devolvió 200 para las seis rutas. | Accesibles en este corte. |
| Acceso desde navegación | Los enlaces estáticos a las seis páginas aparecen en el pie compartido; contacto aparece además en la cabecera. | Aprobado en el árbol HTML. La prueba no evalúa interacción móvil ni teclado. |
| PR que pisan el ámbito | #918, #923 y #1027 continúan abiertas y conflictivas; también hay PR anteriores abiertas sobre estos mismos archivos. #1109 y #1110 solo cambian documentos de `_documentacion/`. | No hay solape con el archivo nuevo; las conclusiones sobre la versión legal final quedan bloqueadas. |

La comprobación exacta de rutas en PR abiertas no encontró el nuevo archivo `_documentacion/bloque2-legales-coherencia-autoria-20261227.md`. La revisión de #1109 y #1110 confirmó que sus únicos archivos son sus respectivos documentos. [20] [21] [22]

## Checklist del Bloque 2

| Criterio | Dictamen | Evidencia observada en `origin/main` y límite |
|---|---|---|
| Existencia y respuesta pública de las seis páginas | **APROBADO** | `aviso-legal.html`, `privacidad.html`, `cookies.html`, `condiciones-venta.html`, `contacto.html` y `quienes-somos.html` existen en el árbol. Cada URL pública devolvió 200 en la prueba del 27-12-2026. [23]–[28] |
| Enlaces desde menú/pie | **APROBADO parcial** | El pie estático enlaza a las páginas legales y a contacto; la cabecera incluye contacto. No se clasifican como inaccesibles por no estar en la navegación principal. La prueba no cubrió comportamiento dinámico. [33] |
| Rol de Juan y credenciales | **APROBADO en la muestra** | `quienes-somos.html` identifica a Juan como publicador y define su rol estructurado como “creador de contenido educativo de avicultura”; también dice que la autoría editorial no acredita titulación veterinaria ni prueba de campo. No aparece una afirmación de que Juan sea veterinario o avicultor. [8] |
| Firmas y descargos por especie | **APROBADO en la muestra; alcance limitado** | La guía de ponedoras firma a Juan Pablo González García y señala que el Equipo editorial revisa las fuentes; la guía de codornices atribuye el texto al Equipo editorial y aclara que no es diagnóstico veterinario. La ficha Cobb 500 no muestra una firma editorial en el texto visible de la página examinada, pero sí indica que su información es orientativa y deriva la atención sanitaria al veterinario. No se halló una credencial profesional atribuida en estas tres páginas. [9] [10] [11] |
| Coherencia sobre afiliación | **SUSPENSO** | Aviso legal y cookies dicen que el sitio no participa en afiliación; privacidad repite esa declaración. En cambio, condiciones de venta dice que el sitio puede incluir enlaces de afiliado y obtener comisión. En la cabecera y el pie de las páginas legales siguen visibles “Afiliados”, “Tienda”, “Material avícola en Amazon” y “Condiciones de afiliados”. Esos cuatro destinos públicos respondieron 404; `afiliados.html`, `afiliados-condiciones.html` y `tienda/index.html` sí figuran en el árbol de `main`. No se modificaron. [3] [4] [5] [6] [29]–[33] |
| Coherencia sobre compras de ebooks | **SUSPENSO** | Contacto dice que la compra se gestiona en Amazon y que Amazon entrega el archivo. Condiciones de venta describe pago con tarjeta mediante Stripe; privacidad también identifica Stripe para pagos de ebooks. No se puede determinar desde esta auditoría cuál flujo está vigente. [4] [6] [7] |
| Alcance de “asesoramiento” | **BLOQUEADO para texto final** | Aviso legal y privacidad describen un servicio Premium de asesoramiento por escrito; quiénes somos enlaza a asesoramiento avícola. Las condiciones aclaran que el sitio no presta asesoramiento veterinario ni profesional. Es una diferencia de alcance que Juan debe aprobar en el texto final; aquí no se infiere que Juan tenga credenciales. [3] [4] [6] [8] |
| Alcance web/app en privacidad y cookies | **APROBADO en el texto observado** | Cookies separa la web —que ya no carga la red publicitaria anterior— de la app Registro de pollos, cuya política de privacidad describe su propia publicidad. No se detectó una contradicción interna en esa distinción. [4] [5] |
| Revisión legal final | **BLOQUEADO** | La redacción legal final corresponde a Juan. Esta auditoría registra el texto actual y las discrepancias, pero no lo redacta ni lo aprueba. Tampoco se evaluó cumplimiento legal específico por país. [2] |

## Dependencias que deben resolverse antes del dictamen final

| PR | Estado GitHub al corte | Solape observado y efecto |
|---|---|---|
| [#918](https://github.com/darmo1986/escuela-granja-rentable/pull/918) | Abierta, conflictiva | Toca las seis páginas legales/contacto revisadas y declara cambios de confianza y rol educativo. La evaluación actual solo describe `main`. |
| [#1027](https://github.com/darmo1986/escuela-granja-rentable/pull/1027) | Abierta, conflictiva | Toca aviso, privacidad, cookies, condiciones y quiénes somos. Repetir la revisión después de su cierre o fusión. |
| [#923](https://github.com/darmo1986/escuela-granja-rentable/pull/923) | Abierta, conflictiva | Toca aviso, condiciones, contacto y cookies; afecta sus tarjetas sociales. |
| [#878](https://github.com/darmo1986/escuela-granja-rentable/pull/878) | Abierta, conflictiva | Toca contacto. |
| [#806](https://github.com/darmo1986/escuela-granja-rentable/pull/806) | Abierta, mergeable | Toca quiénes somos y su transparencia de autoría. |
| PR históricas abiertas | Abiertas según GitHub: #679, #678, #603, #260, #254, #155, #145, #144, #122, #66, #34, #30, #29, #28, #27, #25, #24, #23, #22, #21, #17, #8 y #1. | También incluyen uno o más de los archivos auditados. Deben clasificarse como fusionar, cerrar o dejar expresamente fuera antes de congelar la base; no se recomienda fusionarlas en bloque. [22] |
| [#1109](https://github.com/darmo1986/escuela-granja-rentable/pull/1109) y [#1110](https://github.com/darmo1986/escuela-granja-rentable/pull/1110) | Abiertas, mergeables | Solo contienen sus documentos de planificación e inventario. No pisan las páginas legales ni el archivo de este informe. |
| [#927](https://github.com/darmo1986/escuela-granja-rentable/pull/927), [#1026](https://github.com/darmo1986/escuela-granja-rentable/pull/1026) y [#1014](https://github.com/darmo1986/escuela-granja-rentable/pull/1014) | Abiertas, conflictivas | #927 afecta canonical/JSON-LD; #1026 y #1014 pisan páginas o fotos de engorde. La muestra de Cobb 500 se limita al `main` observado y deberá repetirse tras esas PR. |

Además de las PR recientes, GitHub muestra veintitrés PR anteriores abiertas sobre estas rutas legales. Sus estados y archivos se cotejaron en la lista y las vistas individuales de GitHub. La base no se debe declarar final hasta que el responsable del repositorio resuelva esos solapes.

## Siguiente comprobación

Después de la decisión de jefe maestro sobre las PR que pisan archivos legales, repetir el examen desde el nuevo `main` y confirmar que las páginas públicas corresponden a esa base. Juan debe revisar y aprobar la redacción final de aviso, privacidad, cookies, condiciones, contacto y quiénes somos, y decidir el alcance del servicio Premium y el flujo de compra que realmente opera. La legalidad aplicable a España, México, Perú, EE. UU., Argentina y Colombia queda fuera de este corte.

Los bloques siguientes del plan conservan su orden: enlaces internos y fuentes; sitemap, robots, canonical y metadatos; navegación y primera visita; imágenes y licencias; compilación y dictamen final. No se inició sesión en Google, no se consultó Search Console y no se envió una solicitud de AdSense. La decisión de envío sigue siendo de Juan. [2]

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/commit/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c "Snapshot de origin main"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pull/1109 "Plan #1109 y criterios del Bloque 2"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/aviso-legal.html#L152 "Aviso legal en origin main"
[4]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/privacidad.html#L152 "Privacidad en origin main"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/cookies.html#L151 "Cookies en origin main"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/condiciones-venta.html#L156 "Condiciones de venta en origin main"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/contacto.html#L231 "Contacto en origin main"
[8]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/quienes-somos.html#L51 "Quiénes somos en origin main"
[9]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/por-que-mis-gallinas-no-ponen-huevos.html#L155 "Guía de ponedoras en origin main"
[10]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/pollos/cobb-500.html#L379 "Ficha Cobb 500 en origin main"
[11]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/blog/codornices-ponedoras-cuidados.html#L147 "Guía de codornices en origin main"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/918 "PR #918 de legales y autoría"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/923 "PR #923 de tarjetas sociales"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pull/1027 "PR #1027 de migas y datos estructurados"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/878 "PR #878 que toca contacto"
[16]: https://github.com/darmo1986/escuela-granja-rentable/pull/806 "PR #806 de autoría y procedencia"
[17]: https://github.com/darmo1986/escuela-granja-rentable/pull/927 "PR #927 de canonical y JSON-LD"
[18]: https://github.com/darmo1986/escuela-granja-rentable/pull/1026 "PR #1026 de hubs y fichas de engorde"
[19]: https://github.com/darmo1986/escuela-granja-rentable/pull/1014 "PR #1014 de imágenes de fichas broiler"
[20]: https://github.com/darmo1986/escuela-granja-rentable/pull/1109 "PR #1109"
[21]: https://github.com/darmo1986/escuela-granja-rentable/pull/1110 "PR #1110"
[22]: https://github.com/darmo1986/escuela-granja-rentable/pulls?q=is%3Apr+is%3Aopen "Lista actual de PR abiertas"
[33]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee627ce8ec003963bdfaeb16fffbfaf6019edc0c/index.html "Menú y pie de la portada en origin main"
[23]: https://granjarentable.com/aviso-legal.html "Aviso legal público"
[24]: https://granjarentable.com/privacidad.html "Privacidad pública"
[25]: https://granjarentable.com/cookies.html "Cookies públicas"
[26]: https://granjarentable.com/condiciones-venta.html "Condiciones de venta públicas"
[27]: https://granjarentable.com/contacto.html "Contacto público"
[28]: https://granjarentable.com/quienes-somos.html "Quiénes somos público"
[29]: https://granjarentable.com/afiliados.html "Ruta pública de afiliados"
[30]: https://granjarentable.com/afiliados-condiciones.html "Ruta pública de condiciones de afiliados"
[31]: https://granjarentable.com/tienda/ "Ruta pública de tienda"
[32]: https://granjarentable.com/tienda/merchandising/ "Ruta pública de merchandising"
