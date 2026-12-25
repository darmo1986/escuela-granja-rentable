# Ejecución de la auditoría #940 — Lote 14

**Fecha:** 23 de diciembre de 2026

**Base:** `origin/main` en `f058f4e6`

**Rama:** `audit/lote14-juegos-metadata-20261223`

**Alcance:** una corrección de metadatos directamente justificada por la fila 202 del inventario #940. No se modificaron artículos, razas, sitemap, componentes globales ni PR abiertas.

## Cambio aplicado

| Hallazgo de #940 | Acción | Verificación |
|---|---|---|
| `juegos.html` — metadatos débiles, severidad baja: las tarjetas Open Graph y Twitter describían la página de FAQ, no el quiz y el juego de memoria. | Se alinearon `og:title`, `og:description`, `twitter:title` y `twitter:description` con el `<title>` y la descripción que ya tenía la página. No se añadió información nueva. | La página pública `https://granjarentable.com/juegos.html` muestra el título «Juegos y preguntas de avicultura» y presenta un quiz y un juego de memoria. `canonical`, `og:url`, imagen y `noindex,follow` se conservaron sin cambios. |

No se modificó la indexabilidad: el hallazgo autorizaba alinear las tarjetas sociales, no retirar `noindex`. No se añadieron enlaces ni contenido comercial.

## Candidatos revisados y diferidos

- **Ya corregidos en la versión pública; HTML local rezagado:** coccidiosis, cuarentena, botiquín y cáscara de huevo. No se duplicaron las revisiones visibles públicamente. Se conserva la comprobación de coccidiosis, cuarentena y botiquín en las notas del lote; la corrección pública de cáscara ya se atribuye al PR #953.
- **Fuentes ya enlazadas:** Azolla. La fila del inventario sugería que las referencias escritas como Markdown no generaban enlaces; la fuente local y la versión pública comprobadas ya presentan enlaces a FAO, MITECO, BOE, MSD y el ensayo avícola. No se hizo ningún cambio.
- **Solapamiento con PR abiertas:** FAQ (`faq.html`) está tocada por las PR abiertas #871, #878, #923, #927 y #968; además, #970 modifica el filtro de FAQ. No se intervino. También siguen afectados por PR abiertas los candidatos `gallinas-criollas` y `corral-anti-depredadores` (#876), `coste-mantener-10-gallinas` (#850), `cojera-gallinas-causas-revision` (#923 y #925) y fichas de Indian River/Hubbard Redbro (#850, #888, #964, #966 y #980). No se tocaron sus ramas ni archivos.
- **Pendiente editorial:** la posible fusión de `blog/piojos-acaro-rojo-tabla.html` y `blog/acaros-piojos-cama-humeda.html` continúa aplazada; no se fusionó ni redirigió nada.
- **Fuentes pendientes:** las mejoras nutricionales, de manejo o de costes que requieran nuevos datos siguen sujetas a referencias verificables y citadas; no se añadieron afirmaciones para llenar vacíos.

Este lote **no cierra** la ejecución de #940: quedan hallazgos condicionados por PR abiertas, verificaciones de fuentes y decisiones editoriales. El informe no declara finalizada la auditoría ni la ejecución escalonada.

## Checklist

- [x] Rama nueva creada desde `origin/main`.
- [x] Cambio asociado a un hallazgo concreto de #940 y fuera de las PR abiertas.
- [x] `og:title`/`og:description` y `twitter:title`/`twitter:description` alineados con el contenido ya publicado.
- [x] Canonical, `og:url`, imagen, `noindex,follow` y contenido visible sin cambios.
- [x] Sin cifras, normas, precios, datos técnicos, protocolos clínicos ni fuentes nuevas.
- [x] Fusión editorial de ácaros diferida; no se tocó.
- [x] Sin contenido comercial añadido; sin acceso a Search Console ni envío de AdSense.
- [ ] Auditoría #940 cerrada: **no**; el lote documenta diferidos y no declara cierre.

## Validaciones

- `git diff --check`: sin errores.
- `HTMLParser` y aserciones sobre `juegos.html`: tags Open Graph/Twitter presentes y alineados; canonical y `noindex,follow` intactos.
- No se ejecutó el generador de artículos: este lote solo toca una página HTML estática y el informe; así se evita regenerar archivos ajenos.
