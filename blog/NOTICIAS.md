# Cómo publicar una noticia del día

La sección **Noticias** (`/noticias/`) funciona igual que Artículos: el texto
vive en Markdown, la acción de GitHub genera el HTML y publica la web. No hay
que tocar código.

La noticia **no sale** mientras ponga `borrador: true`. Así queda al crearla.
Para publicarla, cambia esa línea a `borrador: false` y guarda. Si el archivo
está mal, la acción falla y **deja la web como estaba**.

Al publicarse una noticia, sin hacer nada más:

- Aparece en el índice `/noticias/`, la primera de la lista (van por fecha).
- La portada muestra la última en el bloque **«Noticias de hoy»**, con su imagen.
- Entra en el sitemap con su fecha.
- Su página queda en `/noticias/<titulo-en-minusculas>.html`.

Si se borra el Markdown de una noticia, su página desaparece de la web y del
sitemap en la siguiente publicación.

## Criterio editorial (lo que entra y lo que no)

- **Del día**: actualidad real de hoy, no temas reciclados.
- **En tendencia y con intención de búsqueda**: antes de redactar se comprueba
  que el tema se está buscando o moviendo; nada de noticias por rellenar.
- **Para el pequeño criador**: precios y mercado, sanidad, normativa, ferias y
  concursos de razas en España y Latinoamérica. No noticias industriales.
- **Sin inventar**: cada noticia cita sus fuentes en el campo `fuentes`.

## 1. La foto

Dos archivos propios, en formato webp:

| Uso de la imagen | Dimensiones (px) | Ruta del archivo |
| --- | --- | --- |
| La ficha y la noticia | 1200×675 | `img/blog/noticia-nombre.webp` |
| La imagen al compartir (og:image) | 1200×630 | `img/blog/noticia-nombre-og.webp` |

Opcional: `img/blog/noticia-nombre-800.webp` (800×450) para pantallas pequeñas;
si existe, el generador la usa sola. En el repositorio: **Add file → Upload
files**, carpeta `img/blog`. El nombre empieza por `noticia-`, va en
minúsculas, con guiones, sin espacios, y coincide con el de la noticia.

## 2. El texto

**Add file → Create new file.** La ruta es:

`_noticias/2026-12-19-titulo-corto-de-la-noticia.md`

La fecha va delante y tiene que ser la de la noticia. Lo de después es la
dirección (`/noticias/titulo-corto-de-la-noticia.html`). Copia este bloque,
cambia los datos y escribe debajo:

```markdown
---
titulo: "El pienso de ponedoras sube un 4 % esta semana"
descripcion: "Qué ha pasado con el precio del pienso, a quién afecta y qué puede hacer el pequeño criador esta semana."
fecha: 2026-12-19
borrador: true
imagen: img/blog/noticia-pienso-sube.webp
imagen_alt: "Sacos de pienso apilados junto al comedero de un gallinero pequeño"
imagen_og: img/blog/noticia-pienso-sube-og.webp
fuentes:
  - "Nombre de la fuente y, si hace falta, [su enlace](https://ejemplo.org/nota)"
---

Primer párrafo: lo que ha pasado, en dos o tres frases claras.

## Qué significa para tu gallinero

El desarrollo breve, con los datos que importan a un lote pequeño.

## Qué hacer esta semana

El consejo práctico que se lleva el lector.
```

Reglas, las mismas que en Artículos:

- El título (`titulo` y, si se pone, `titulo_seo`) puede tener como mucho
  **60 caracteres**. La descripción, **150**. Si te pasas, la acción falla y
  dice cuántos hay.
- `imagen_alt` tiene que describir la foto de verdad (más de unas palabras,
  nunca «pendiente»).
- Sin imagen no se publica: una noticia sin foto no sale.
- Nada de enlaces o menciones a eBay, Mercado Libre o `campid`, ni marcas con
  dos arrobas (`@@`), ni HTML pegado (se muestra como texto).
- `fuentes` es opcional pero recomendado: la lista de textos o enlaces de
  donde sale la noticia. Sale al final de la página como «Fuentes:».

## 3. Publicar

Cambia `borrador: true` por `borrador: false` y guarda (commit a `main` o
fusiona la rama). La acción genera la página, actualiza el índice, la portada
y el sitemap, y publica. Si sale en rojo, el detalle dice qué falló; corrige
el Markdown y vuelve a guardar.

Para corregir una noticia ya publicada, edita su Markdown. Si cambia la
fecha de la última revisión, añade `actualizado: AAAA-MM-DD`.
