# Ejecución de la auditoría #940 — Lote 4

**Base:** `origin/main` en `187ef83b` (incluye la fusión del PR #941).
**Rama:** `audit/lote4-contenido-pobre-20261222`
**Alcance:** siguiente mejora aplicable de la ola de engorde en páginas ya publicadas en `main`. No se modifican los PR #943 ni #947, ni se ejecuta la posible fusión editorial.

## Acción aplicada

| Hallazgo de #940 | Cambio | Fuente y alcance |
|---|---|---|
| `pollos/cobb-500.html` — contenido pobre, severidad baja: la tabla era concreta, pero los cuidados eran genéricos y declaraban que la guía de manejo no se había revisado. | Se sustituyó únicamente el párrafo de cuidados. Se retiró la regla sin fuente de «no pasar de 8 semanas en granja pequeña»; se añadió una pauta de observación conductual tras la colocación y la referencia [4]. Se actualizó `dateModified` del JSON-LD a `2026-12-22`. No se alteraron la tabla, título, metadescripción, imagen ni otros apartados. | [Cobb-Vantress, *Cobb Broiler Management Guide* (2021)](https://www.cobbgenetics.com/assets/Cobb-Files/Broiler-Guide_English-2021-min.pdf), manual oficial general de manejo broiler, no promesa de rendimiento ni protocolo individual. Indica observar a los pollitos dos horas después de colocarlos y vigilar su distribución y conducta estrechamente durante las primeras 24–48 horas; describe jadeo, amontonamiento, vocalización intensa o distribución irregular como señales para investigar las condiciones. La guía se presenta como apoyo para desarrollar el manejo y advierte que puede requerir adaptación local. El texto no atribuye un diagnóstico a esos signos. |

## Revisión de prioridades y pendientes

- **Ponedoras:** no se duplican las revisiones previas. Las fuentes Markdown actuales de `alimento-casero-vs-balanceado`, `gallinas-solo-maiz` y `mezclar-pienso-maiz-proporciones` ya contienen orientación prudente y referencias técnicas; el flujo de publicación genera su HTML desde `_articulos/`, así que no se copian ni reescriben páginas generadas. El tema calcio/grit sigue en el PR #943, abierto. `cascara-huevos-blandos-rotos` requiere cotejo afirmación por afirmación de cifras, plan y sugerencias; `yema-naranja-que-darles` requiere fuente verificable para sus afirmaciones de pigmentación y cualquier cantidad sugerida. `picaje-ponedoras` y `sobras-cocina-gallinas` permanecen pendientes de respaldo específico. No se amplían sin fuentes comprobadas.
- **Engorde:** `pollos/arbor-acres-plus.html` corresponde al PR #943, y `pollos/ross-708.html` al PR #947; ambos siguen abiertos y no se tocan aquí. `pollos/cobb-500.html` es el cambio de este lote. `pollos/indian-river.html` y `pollos/kuroiler.html` requieren verificar el manual o estudio concreto y sus condiciones antes de precisar manejo o contextualizar resultados. `blog/cuanto-cuesta-criar-100-pollos-engorde.html` requiere importes fechados y una base verificable; no se añaden precios.
- **Codornices:** `blog/criar-codornices-desde-cero.html` y `blog/cuidados-codornices.html` figuran en #940 como «sin hallazgo/dejar». No se fuerza una ampliación ni un enlace sin una carencia concreta.
- **Fusión editorial diferida:** `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` no se fusionan, redirigen ni reescriben. Sigue pendiente la revisión editorial indicada en #940.
- **Exclusiones comerciales/noindex:** no se añaden enlaces ni se promueve contenido comercial o marcado `noindex`; se mantiene la exclusión documentada en el Lote 1 para `blog/grandpas-feeders-comedero-pedal-guia.html`.

**#940 no se da por cerrada en este lote.** Quedan hallazgos que necesitan verificación de fuentes o datos, así como la decisión editorial indicada; las codornices priorizadas no tienen una acción concreta nueva en el informe.

## Comprobaciones

- [x] Rama nueva basada en `origin/main` actualizado; PR #941 confirmado como fusionado y PR #943/#947 confirmados abiertos; ningún PR anterior fue modificado.
- [x] PDF oficial de Cobb-Vantress localizado y consultado; las observaciones añadidas coinciden con el manual y se presentan sin diagnosticar ni atribuir especificidad de lote.
- [x] HTML parseado; JSON-LD válido; `dateModified` coherente; fuente [4] enlazada.
- [x] La regla de ocho semanas sin fuente fue retirada del párrafo intervenido.
- [x] `git diff --check`.
- [x] No se tocó Search Console, no se inició sesión en Google ni se envió solicitud de AdSense.

La fusión de este PR corresponde a jefe maestro.
