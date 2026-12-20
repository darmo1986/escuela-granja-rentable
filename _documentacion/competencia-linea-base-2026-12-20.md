# Fase 0 del plan de competencia: línea base del proyecto

**Fecha de corte:** 20-12-2026  
**Estado:** inventario documental para revisión; no ejecuta cambios en el sitio.  
**Commit base revisado:** `origin/main` en `e60713e97b224dbdac561260bcdff9efb0e225ce`.

## Propósito y criterio de lectura

Este inventario separa los recursos presentes en la rama `main` de los cambios que siguen únicamente en pull requests abiertos. «En main» significa versionado en el commit citado; **no confirma por sí solo que ese commit sea exactamente la versión desplegada**. No se hizo una comprobación independiente de producción.

El jefe maestro aclaró en esta tarea que `main` conserva elementos comerciales porque el PR #807, «Limpiar navegación y pie comunes», continúa abierto y pendiente de revisión/fusión. Esta explicación resuelve la discrepancia observada en el informe de competencia: no se vuelve a tratar como prueba de que el cambio ya esté publicado. Los PRs permanecen intactos y sin fusionar.

## Resumen de la línea base

| Estado | Qué se verificó | Alcance y límite |
|---|---|---|
| **Versionado en `main`** | Páginas base educativas, categorías del blog, guías de especie, enfermedades, herramientas, registros, apps y documentación técnica listada abajo. | Verificado en el árbol de archivos y sitemap del commit base; no implica que cada URL esté indexada, enlazada desde todas las demás ni desplegada. |
| **Solo propuesto en PR** | Limpieza de navegación/pie (#807), dos anclas (#809), metadatos/canonical (#810–#820) e inclusión de una guía en sitemap (#821). | Estado OPEN, base `main`, confirmado el 20-12-2026 en GitHub. No se editó ni fusionó ninguno. |
| **Producción** | Sin comprobación independiente de la versión activa. | El estado de `origin/main` no se equipara con el sitio desplegado. |
| **No evaluado / aparcado** | Páginas TSR y coherencia legal. | Fuera de esta fase, según instrucciones vigentes; no se alteran ni se recomiendan cambios. |

## Recursos educativos y herramientas presentes en `main`

El sitemap de la rama base incluye rutas de guías y categorías para [ponedoras](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/blog/gallinas-ponedoras.html), [pollos de engorde](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/blog/pollos-de-engorde.html), [codornices](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/blog/cuidados-codornices.html), alimentación, incubación y salud. También existen una [guía general](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/guias.html), una [página de pollos de engorde](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/pollos-engorde.html), [enfermedades](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/enfermedades.html) y una [entrada de normativa avícola](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/normativa-avicola/index.html). Estas rutas se registran como activos existentes, no como auditoría de su calidad o completitud.

La misma versión enumera la [calculadora](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/calculadora.html), las [calculadoras](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/calculadoras.html), la [hoja de registro de puesta](https://github.com/darmo1986/escuela-granja-rentable/blob/e60713e97b224dbdac561260bcdff9efb0e225ce/hoja-registro-puesta.html), la [app de gallinas](https://github.com/darmo1986/escuela-granja-rentable/tree/e60713e97b224dbdac561260bcdff9efb0e225ce/app-gallinas/), las [apps de codornices para huevos y carne](https://github.com/darmo1986/escuela-granja-rentable/tree/e60713e97b224dbdac561260bcdff9efb0e225ce/app-codornices/) y una [página de datos del lote](https://github.com/darmo1986/escuela-granja-rentable/tree/e60713e97b224dbdac561260bcdff9efb0e225ce/datos-del-lote/). El sitemap sirve como inventario, no verifica indexación, precisión ni enlaces entrantes.

La documentación técnica versionada incluye `_documentacion/acceso-normativa-20261216.md`, `_documentacion/normativa-parcial-20261216.md`, `_documentacion/normativa-segunda-revision-20261216.md`, `_documentacion/paises-centro.md`, `_documentacion/paises-sur.md`, `_documentacion/paises-resto.md`, `_documentacion/datos-lote-20261216.md` y `_fuentes/registros-granja/{INVENTARIO.md,REVISION.md}`. En esta fase no se revalidó el contenido de esos archivos ni se afirmó que una guía por país esté publicada o completa por el hecho de existir documentación de trabajo.

**Punto de partida para el siguiente tramo:** organizar estos activos por sistema (ponedoras, engorde, codornices), etapa y escala; separar páginas base y artículos; identificar enlaces entre guías, herramientas y registros antes de proponer contenido nuevo. Los estados exactos de publicación deben volver a comprobarse al iniciar esa fase.

## PRs abiertos que se mantienen separados

Consulta de GitHub realizada el 20-12-2026; todos los PRs de esta tabla estaban **OPEN** y dirigidos a `main`:

| PR | Alcance observado | Estado y decisión |
|---|---|---|
| [#807](https://github.com/darmo1986/escuela-granja-rentable/pull/807) | Limpieza de componentes comunes: plantilla de menú/pie, plantillas del blog, pruebas y verificador de publicación. | Abierto, pendiente de revisión/fusión por jefe maestro. No tocar. |
| [#809](https://github.com/darmo1986/escuela-granja-rentable/pull/809) | Dos anclas a la guía de nidales. | Abierto. No tocar. |
| [#810](https://github.com/darmo1986/escuela-granja-rentable/pull/810) | Canonical en `criaderos.html`. | Abierto. No tocar. |
| [#811–#818](https://github.com/darmo1986/escuela-granja-rentable/pulls?q=is%3Apr+is%3Aopen+811..818) | Metadatos OG/sociales de apps, datos del lote, zona académica, criaderos, comparativas y test de razas. | Abiertos. No tocar. |
| [#819](https://github.com/darmo1986/escuela-granja-rentable/pull/819) | `og:url` de `videos.html`. | Abierto. No tocar. |
| [#820](https://github.com/darmo1986/escuela-granja-rentable/pull/820) | `og:url` de descargas. | Abierto. No tocar. |
| [#821](https://github.com/darmo1986/escuela-granja-rentable/pull/821) | Inclusión de guía de comedero antirratas en sitemap. | Abierto. No tocar. |

La lista de PRs no se considera contenido publicado. El PR #807 tiene alcance en componentes comunes y pruebas asociadas; este informe no presupone que elimine módulos de venta o afiliación que estén en el contenido de páginas individuales. Tampoco evalúa ni propone intervenir esas páginas en esta fase.

## Elementos comerciales observados en el `main` de referencia

El árbol de `main` del commit indicado contiene en `index.html` y componentes comunes enlaces y módulos referidos a ebooks, tienda/Amazon, merchandising y afiliación; `quienes-somos.html` también los muestra en la navegación común y describe ofertas educativas de pago. El equipo ya conoce que #807 está abierto para limpiar navegación/pie: el dato se conserva aquí solo para explicar la diferencia entre el estado de rama base y la limpieza propuesta. No es una solicitud para cambiarlo dentro de este PR ni confirma el estado de producción.

El alcance de esta fase excluye deliberadamente la revisión del contenido comercial de páginas individuales, las páginas TSR y la coherencia legal aparcada. La tarea vigente prohíbe introducir nuevas ofertas comerciales, afiliación o tienda; el informe no añade ninguna.

## Métricas de búsqueda disponibles

Se conservan solo los datos agregados facilitados por el usuario: últimos 7 días, 37 clics, 2.680 impresiones y posición media 9,7; últimas 24 horas, 4 clics y 561 impresiones. No hay desglose por página o consulta en este material y no se asigna ninguna cifra a una URL, especie o país.

## Cambios de esta fase y comprobaciones

- Se creó este inventario en una rama nueva basada en `origin/main`.
- No se modificaron páginas del sitio, sitemap, robots, metadatos ni contenido educativo.
- No se modificaron ni fusionaron #807 ni #809–#821.
- No se tocaron páginas TSR ni se inició sesión en Google.
- No se envió solicitud de AdSense.
- Las cifras de Search Console permanecen agregadas y sin atribución por URL.

## Siguiente fase del plan

**Fase 1 — Mapa de rutas de lectura para lotes pequeños:** organizar los recursos ya existentes en recorridos por especie y etapa, empezando por ponedoras, pollos de engorde y codornices; marcar el nivel de escala, enlazar guía, artículo, herramienta/registro y fuentes, y distinguir lo publicado en `main` de lo que siga en PR. Antes de proponer páginas nuevas, entregar para revisión el mapa de rutas y los enlaces a comprobar.
