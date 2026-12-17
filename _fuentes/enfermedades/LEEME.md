# Guía de enfermedades

Las fichas se escriben en `_fuentes/enfermedades/articulos.json`. Luego:

```bash
node _fuentes/enfermedades/construir.js
```

Eso regenera la portada `enfermedades.html`, la página de cada categoría en `enfermedades/categoria/`, las fichas que salen de `articulos.json` y el atajo `enfermedades/index.html`. No publica el sitio y no toca `sitemap.xml`: la indexación se decide aparte.

Ojo con `FICHAS_MANUALES` en `construir.js`: esas fichas llevan texto manual que no está en `articulos.json`, así que el generador las deja tal cual y avisa por consola. Para volver a generar una hay que pasar antes su texto revisado a `articulos.json` y quitarla de la lista. Los borradores de `REDIRECCIONES` salen como redirección, no como ficha vacía.

Esta carpeta no se publica. Pages compila con Jekyll (no hay `.nojekyll`) y `_config.yml` excluye `_fuentes`, `supabase`, los README y los LEEME. Las notas `todo` se quedan aquí. El HTML generado sí se publica, y las categorías sin fichas salen con `noindex` y fuera del sitemap.

La portada es la entrada de la zona: buscador por síntoma y las categorías con fichas completas. Al cambiar las categorías, revisa también los menús de las fichas manuales y del parte. En el móvil ese menú se pliega.

## Forma de una ficha

- `id`: sin tildes ni espacios. Sale en la URL.
- `estado`: `completo` o `borrador`. El borrador tiene que llevar `todo`.
- `titulo`, `resumen`, `metaTitulo`, `metaDescripcion` (menos de 170 letras).
- `reconocer`, `contagio`, `prevenir`, `natural`, `veterinario`: listas de frases.
- `etiquetas`: `sintomas`, `prevencion`, `natural`.
- `imagenes`: campo opcional con notas internas de ilustración. El generador no las publica. No incluyas `src` ni una URL.
- `relacionados`: otros `id`.
- `declaracion`: `true` solo en gripe aviar y Newcastle. Esas fichas no pueden llevar `natural` ni la etiqueta `natural`.
- `minutos`: opcional. Si no está, se calcula a unas 200 palabras por minuto.

La lectura, el título SEO, la descripción y el marcado Article (schema.org) salen solos al construir.

## Seguridad

El constructor se detiene si encuentra una dosis (`mg`, `ml`…) o un fármaco concreto, si una ficha de declaración trae remedios, o si una imagen trae enlace. El aviso de veterinario va en todas las páginas.

El texto está para que lo revise el dueño. No es un consejo veterinario.
