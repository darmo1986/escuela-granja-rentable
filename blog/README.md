# Cómo publicar un artículo

Se hace desde la web de GitHub. No hace falta tocar código ni abrir el generador.

El artículo **no sale** mientras ponga `borrador: true`. Así queda al crearlo. Para publicarlo, cambia esa línea a `borrador: false` y guarda. Si el archivo está mal, la acción de GitHub falla y **deja la web como estaba** (no publica ese artículo ni el resto).

Mientras no haya ningún artículo publicado, `/blog/` lleva `noindex`, no entra en el sitemap y **Artículos** no sale en el menú. Vuelve en cuanto se publica el primero.

El título (`titulo` y `titulo_seo`) puede tener como mucho **60 caracteres**. La descripción, **150**. Si te pasas, la acción falla y dice cuántos hay.

En un artículo, `descripcion` es el resumen de las tarjetas y el buscador interno. Si necesitas otro texto para la metadescripción, las redes y los datos estructurados, añade `descripcion_seo` junto a `descripcion`. Es opcional y tiene el mismo límite de 150 caracteres. Si lo omites o lo dejas vacío, se usa `descripcion`.

## 1. La foto

Hacen falta dos archivos propios, en formato webp:

| Uso | Medida | Dónde |
| --- | --- | --- |
| La ficha y el artículo | 1200×675 | `img/blog/nombre.webp` |
| La imagen al compartir (og:image) | 1200×630 | `img/blog/nombre-og.webp` |

En el repositorio: **Add file → Upload files**. Elige la carpeta `img/blog`. El nombre va en minúsculas, con guiones, sin espacios.

### Crédito de la fotografía

El campo opcional `imagen_credito` coloca el autor, la licencia y la procedencia bajo la fotografía. Admite enlaces Markdown con HTTPS, incluidos nombres de archivo con paréntesis. Describe en el crédito las adaptaciones de tamaño o encuadre.

```yaml
imagen_credito: "Foto: Shadow Ayush, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Broiler_chicks_around_a_week_old.jpg). Imagen adaptada de tamaño y encuadre."
```

## 2. El texto

**Add file → Create new file.** La ruta es:

`_articulos/2026-11-02-ovoscopia-huevos-incubadora.md`

La fecha va delante. Lo de después es la dirección del artículo (`/blog/ovoscopia-huevos-incubadora.html`). Copia este bloque, cambia los datos y escribe debajo:

```markdown
---
titulo: "Ovoscopia: cómo revisar los huevos en la incubadora"
titulo_seo: "Ovoscopia: cómo revisar los huevos en la incubadora"
descripcion: "Cuándo mirar los huevos al trasluz, qué ver el día 7 y qué huevos sacar, con los datos de la lección L03."
categoria: incubacion
especies:
  - gallinas
temas:
  - incubacion
  - manejo
nivel: inicio
fecha: 2026-11-02
borrador: true
leccion: l03
producto: incubadora-24egg-dual
imagen: img/blog/ovoscopia-ejemplo.webp
imagen_alt: "Huevo al trasluz con una linterna: se ven venas alrededor de un punto oscuro"
imagen_og: img/blog/ovoscopia-ejemplo-og.webp
video: ""
red: ""
guia: incubadora
fuentes:
  - "Lección L03 de Granja Rentable (cita a la MSU y a Cobb)"
---

El texto va aquí, en párrafos.

## Un apartado

- Una idea por línea.
```

### Categorías y filtros

Elige una categoría principal. La URL sigue saliendo del nombre del fichero y no depende de la categoría, el nivel ni las etiquetas.

| Valor de `categoria` | Sección |
| --- | --- |
| `engorde` | Pollos de engorde |
| `ponedoras` | Gallinas ponedoras |
| `codornices` | Cuidados de codornices |
| `incubacion` | Incubación |
| `salud` | Salud |
| `alimentacion` | Alimentación |
| `negocios` | Negocios con gallinas |
| `gallos` | Gallos, cuidados y manejo |

Para publicar un artículo nuevo, completa también los tres campos del ejemplo. Un borrador puede dejarlos fuera mientras se prepara. Si los incluyes, el generador los valida también en borradores.

- `especies` es una lista de uno o más valores distintos entre `pollos`, `gallinas`, `codornices`, `patos`, `pavos` y `general`. Indica solo las aves a las que se aplica el contenido. Usa `general` cuando la fuente no distinga una especie.
- `temas` admite entre uno y tres valores distintos entre `empezar`, `alimentacion`, `incubacion`, `salud`, `instalaciones`, `manejo`, `negocio-profesional`, `normativa`, `material`, `calculadoras` y `razas-huevos`.
- `nivel` admite un único valor entre `inicio`, `pequena`, `mediana`, `grande-profesional` y `todos`. Es una orientación de lectura. Los umbrales legales dependen del territorio y de la actividad.

Escribe las listas con dos espacios y un guion por valor, como en el ejemplo. Los artículos anteriores conservan sus direcciones y heredan los campos de `blog/plantillas/clasificacion.json`, un inventario editorial excluido de la publicación. Los campos del Markdown tienen prioridad sobre la clasificación anterior. Un archivo antiguo sin ningún campo ni ficha aún se puede generar. Aparecerá en «Otras lecturas» sin atribuirle una especie ni un nivel. Si añades un campo, debes completar el resto antes de publicar. La prueba de cobertura exige una clasificación completa de todos los artículos públicos del repositorio.

El índice principal mantiene el orden de fecha. Cada categoría agrupa las publicaciones por nivel y ofrece enlaces sin JavaScript. El buscador local de los listados también encuentra recursos y guías con canónica propia. Las categorías vacías redirigen al blog y quedan fuera del menú y del sitemap. Los filtros tampoco generan páginas nuevas. Las guías antiguas de nidales y compra de huevos fértiles conservan sus dos HTML y se enlazan desde sus respectivas categorías. Antes de crear una sección nueva comprueba que al menos seis piezas sustanciales cubran una intención distinta.

Di siempre **pollos de engorde**. No uses «pollo de carne» ni «broiler».

`leccion` (l01, l03, l04a…) pone el botón de la lección. `producto` tiene que ser una ficha de `producto/`. El artículo no lleva precios. `guia` puede ser `empezar`, `espacio` o `incubadora`. `video` es solo el id de YouTube. `red` es el enlace https del post de Facebook o YouTube del que sale, si lo hay. `relacionados` es una lista opcional de hasta 3 direcciones de artículos ya publicados, sin `.html`. Esas tarjetas salen primero. `actualizado`, si es posterior a `fecha`, se muestra como fecha de revisión. `autor`, si se pone, sustituye la firma del artículo; si se omite, sigue siendo Juan Pablo González García. `noindex: true` publica el artículo con `noindex` y lo deja fuera del sitemap; no es un borrador.

`sin_promociones: true` omite banners editoriales y accesos a ebooks, tienda y afiliados solo en ese artículo. Se usa cuando una publicación debe mantenerse sin elementos comerciales; no cambia las plantillas ni el comportamiento de las demás páginas.

`imagen_alt` describe la foto. Sin imagen, o con una medida distinta, **no se publica**.

## 3. Guardar

Abajo, en **Commit changes**, escribe una frase («Artículo de ovoscopia») y pulsa **Commit changes** directo a `main`.

Ese commit solo guarda el Markdown. La acción de GitHub genera el HTML, lo compila y publica la web. No vuelve a guardar nada en `main`. Un borrador no genera página y no entra en el sitemap.

Si la acción sale en rojo, abre el detalle: el mensaje dice qué falló, sin pegar el texto del artículo. Corrige el Markdown y vuelve a guardar. La web sigue mostrando la versión anterior.

## Lo que no hay que poner

- Enlaces o menciones a eBay, Mercado Libre o `campid`, aunque no lleven punto. Solo la tienda propia, el curso y Amazon (permitido desde el 5-nov-2026 como tienda afiliada).
- Marcas con dos arrobas (`@@`). El generador las usa por dentro.
- Otro WhatsApp. El del pie y el botón verde son los de la web.
- HTML. Si pegas una etiqueta, se muestra como texto: no se ejecuta.
- Un precio. Sale en la ficha, según el país.

Una categoría con menos de 3 artículos publicados lleva `noindex` y no entra en el sitemap. Con 3 o más, sí.

## De dónde sale la web

La web no se copia de la rama. Al fusionar, en GitHub: **Settings → Pages → Build and deployment → Source = GitHub Actions**. La acción corre el generador, Jekyll escribe `_site/` y Pages publica solo esa carpeta. El Markdown de `_articulos/` y las plantillas no se pueden descargar.

Los huecos de anuncio del blog siguen el interruptor de `js/config.js`. Con false las páginas no llevan hueco.

## Noticias diarias

La sección [Noticias](/noticias/) usa el mismo flujo: Markdown en
`_noticias/` con fecha en el nombre, foto en `img/blog/` (`noticia-…`) y
`borrador: false` para publicar. El generador crea la página, la pone
primera en el índice, la muestra en el bloque «Noticias de hoy» de la
portada y la añade al sitemap. La guía completa está en
[blog/NOTICIAS.md](NOTICIAS.md).
