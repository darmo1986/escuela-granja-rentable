# Guía de enfermedades

Las fichas se escriben en `_fuentes/enfermedades/articulos.json`. Luego:

```bash
node _fuentes/enfermedades/construir.js
```

Eso regenera la portada `enfermedades.html`, la página de cada categoría en `enfermedades/categoria/`, cada ficha `enfermedades/<id>.html`, el atajo `enfermedades/index.html` y las URLs del sitemap. No publica el sitio.

Esta carpeta no se publica. Pages compila con Jekyll (no hay `.nojekyll`) y `_config.yml` excluye `_fuentes`, `supabase`, los README y los LEEME. Las notas `todo` se quedan aquí. El constructor elimina comentarios HTML de trabajo editorial y conserva los marcadores técnicos de menú, pie y correo. El HTML generado sí se publica, y las categorías sin fichas salen con `noindex` y fuera del sitemap.

La portada es la entrada de la zona: buscador por síntoma y las ocho categorías. Dentro, el menú lateral repite esas categorías. En el móvil ese menú se pliega.

## Forma de una ficha

- `id`: sin tildes ni espacios. Sale en la URL.
- `estado`: `completo` o `borrador`. El borrador tiene que llevar `todo`.
- `titulo`, `resumen`, `metaTitulo`, `metaDescripcion` (menos de 170 letras).
- `reconocer`, `contagio`, `prevenir`, `natural`, `veterinario`: listas de frases.
- `etiquetas`: `sintomas`, `prevencion`, `natural`.
- `imagenes`: solo `alt`. El crédito vacío usa el texto común. No pongas `src` ni una URL: no se enlazan fotos ajenas.
- `relacionados`: otros `id`.
- `declaracion`: `true` solo en gripe aviar y Newcastle. Esas fichas no pueden llevar `natural` ni la etiqueta `natural`.
- `minutos`: opcional. Si no está, se calcula a unas 200 palabras por minuto.

La lectura, el título SEO, la descripción y el marcado Article (schema.org) salen solos al construir.

## Seguridad

El constructor se detiene si encuentra una dosis (`mg`, `ml`…) o un fármaco concreto, si una ficha de declaración trae remedios, o si una imagen trae enlace. El aviso de veterinario va en todas las páginas.

El texto está para que lo revise el dueño. No es un consejo veterinario.

## Inventario de revisión del 14 de diciembre de 2026

**17 fichas completas; ninguna breve ni en borrador.** El campo `estado` solo distingue `completo` y `borrador`, y las ocho categorías agrupan por asunto, no por longitud. El constructor usa la misma plantilla para las 17 y exige al menos una fuente concreta por ficha completa. El tiempo de lectura es orientativo y no define otro tipo editorial.

Las 17 tienen fuente y fecha de revisión editorial (14 de diciembre de 2026). Tres conservan fecha verificable de publicación como fichas completas (coriza, coccidiosis y ácaro rojo: 18 de octubre de 2026). En las 14 restantes no se atribuye una fecha de publicación a partir de un mero marcador. El detalle está en la tabla.

| Ficha | Fuente concreta enlazada | Publicación original | Revisión |
|---|---|---|---|
| coriza | [Manual veterinario Merck: coriza infecciosa en aves](https://www.merckvetmanual.com/poultry/infectious-coryza/infectious-coryza) | 2026-10-18 | 2026-12-14 |
| micoplasma | [Universidad Estatal de Iowa, ficha clínica en Manual MSD](https://www.msdvetmanual.com/poultry/mycoplasmosis/mycoplasma-gallisepticum-infection-in-poultry?ruleredirectid=445) | No verificable para la ficha completa | 2026-12-14 |
| bronquitis | [Manual MSD: bronquitis infecciosa en gallinas](https://www.msdvetmanual.com/poultry/infectious-bronchitis/infectious-bronchitis-in-chickens) | No verificable para la ficha completa | 2026-12-14 |
| gripe-aviar | [OMSA: influenza aviar](https://www.woah.org/es/enfermedad/influenza-aviar/); [MAPA: influenza aviar y medidas en España](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/influenza-aviar/influenza_aviar) | No verificable para la ficha completa | 2026-12-14 |
| newcastle | [MAPA: enfermedad de Newcastle](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/newcastle/enf_newcastle); [USDA APHIS: Newcastle virulenta y notificación](https://www.aphis.usda.gov/livestock-poultry-disease/avian/virulent-newcastle) | No verificable para la ficha completa | 2026-12-14 |
| marek | [Manual MSD: enfermedad de Marek en aves de corral](https://www.msdvetmanual.com/poultry/neoplasms-in-poultry/marek-s-disease-in-poultry) | No verificable para la ficha completa | 2026-12-14 |
| coccidiosis | [Manual veterinario MSD: coccidiosis aviar](https://www.msdvetmanual.com/poultry/coccidiosis-in-poultry/coccidiosis-in-poultry) | 2026-10-18 | 2026-12-14 |
| acaro-rojo | [University of Kentucky Extension: ácaros y piojos de las gallinas](https://entomology.mgcafe.uky.edu/ef516) | 2026-10-18 | 2026-12-14 |
| piojos | [University of Kentucky Extension: ácaros y piojos de las gallinas](https://entomology.mgcafe.uky.edu/ef516) | No verificable para la ficha completa | 2026-12-14 |
| lombrices | [Manual MSD: helmintiasis en aves de corral](https://www.msdvetmanual.com/poultry/helminthiasis/helminthiasis-in-poultry) | No verificable para la ficha completa | 2026-12-14 |
| digestivas | [Laboratorio de Salud Animal, Universidad de Guelph: signos digestivos en gallinas](https://www.uoguelph.ca/ahl/content/diagnosing-enteric-disease-backyard-chickens) | No verificable para la ficha completa | 2026-12-14 |
| carencias | [Manual veterinario Merck: carencias nutricionales en aves](https://www.merckvetmanual.com/poultry/nutrition-and-management-poultry/nutritional-deficiencies-in-poultry) | No verificable para la ficha completa | 2026-12-14 |
| huevo-retenido | [Manual veterinario Merck: problemas de manejo en aves de traspatio](https://www.merckvetmanual.com/exotic-and-laboratory-animals/backyard-poultry/common-management-related-problems-in-backyard-poultry) | No verificable para la ficha completa | 2026-12-14 |
| prolapso | [Cooperative Extension: prolapso en gallinas ponedoras](https://poultry.extension.org/articles/poultry-health/common-poultry-diseases/prolapse-in-laying-hens/) | No verificable para la ficha completa | 2026-12-14 |
| pododermatitis | [Manual veterinario Merck: problemas de manejo en aves de traspatio](https://www.merckvetmanual.com/exotic-and-laboratory-animals/backyard-poultry/common-management-related-problems-in-backyard-poultry) | No verificable para la ficha completa | 2026-12-14 |
| sarna-patas | [University of Kentucky Extension: ácaros y piojos de las gallinas](https://entomology.mgcafe.uky.edu/ef516) | No verificable para la ficha completa | 2026-12-14 |
| pollitos | [Penn State Extension: manejo de la criadora](https://extension.psu.edu/brooding-of-domestic-fowl); [Laboratorio de Salud Animal, Universidad de Guelph: signos digestivos en gallinas](https://www.uoguelph.ca/ahl/content/diagnosing-enteric-disease-backyard-chickens) | No verificable para la ficha completa | 2026-12-14 |

### Comprobación de enlaces externos

Un GET normal con redirecciones para las 19 fuentes y vías únicas de #609 devolvió 200 en las 19. No se reprodujeron cuatro fallos HTTP. Las cuatro vías del aviso de Newcastle sí remitían a influenza aviar. Se cambiaron a referencias de Newcastle (MAPA, SENASICA, ICA) y al contacto oficial de SENASA Perú. Resultado final por GET:

| URL final | Código | Título |
|---|---|---|
| [Enlace](https://entomology.mgcafe.uky.edu/ef516) | 200 | External Mite and Insect Parasites of Backyard Chickens · Entomology |
| [Enlace](https://extension.psu.edu/brooding-of-domestic-fowl) | 200 | Brooding of Domestic Fowl |
| [Enlace](https://poultry.extension.org/articles/poultry-health/common-poultry-diseases/prolapse-in-laying-hens/) | 200 | PROLAPSE IN LAYING HENS – Small and backyard poultry |
| [Enlace](https://www.aphis.usda.gov/livestock-poultry-disease/avian/virulent-newcastle) | 200 | Disease Alert: Virulent Newcastle Disease |
| [Enlace](https://www.gob.mx/senasica/acciones-y-programas/campana-nacional-para-la-prevencion-control-y-erradicacion-de-la-influenza-aviar-notificable) | 200 | Influenza Aviar Notificable · Servicio Nacional de Sanidad, Inocuidad y Calidad Agroalimentaria · Gobierno · gob.mx |
| [Enlace](https://www.gob.mx/senasica/documentos/enfermedad-de-newcastle-velogenico) | 200 | Enfermedad de Newcastle Velogénico · Servicio Nacional de Sanidad, Inocuidad y Calidad Agroalimentaria · Gobierno · gob.mx |
| [Enlace](https://www.gob.pe/institucion/senasa/campa%C3%B1as/18061-influenza-aviar) | 200 | Influenza aviar - Campañas - Servicio Nacional de Sanidad Agraria del Perú - Plataforma del Estado Peruano |
| [Enlace](https://www.gob.pe/institucion/senasa/contacto-y-numeros-de-emergencias) | 200 | Contacto - Servicio Nacional de Sanidad Agraria del Perú - Plataforma del Estado Peruano |
| [Enlace](https://www.ica.gov.co/micrositios/newcastle) | 200 | Instituto Colombiano Agropecuario - ICA |
| [Enlace](https://www.ica.gov.co/noticias/ica-medidas-prevencion-influenza-aviar) | 200 | Instituto Colombiano Agropecuario - ICA |
| [Enlace](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/influenza-aviar/influenza_aviar) | 200 | Influenza Aviar |
| [Enlace](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/newcastle/enf_newcastle) | 200 | Enfermedad de Newcastle |
| [Enlace](https://www.merckvetmanual.com/exotic-and-laboratory-animals/backyard-poultry/common-management-related-problems-in-backyard-poultry) | 200 | Common Management-Related Problems in Backyard Poultry - Exotic and Laboratory Animals - Merck Veterinary Manual |
| [Enlace](https://www.merckvetmanual.com/poultry/infectious-coryza/infectious-coryza) | 200 | Infectious Coryza - Poultry - Merck Veterinary Manual |
| [Enlace](https://www.merckvetmanual.com/poultry/nutrition-and-management-poultry/nutritional-deficiencies-in-poultry) | 200 | Nutritional Deficiencies in Poultry - Poultry - Merck Veterinary Manual |
| [Enlace](https://www.msdvetmanual.com/poultry/coccidiosis-in-poultry/coccidiosis-in-poultry) | 200 | Coccidiosis in Poultry - Poultry - MSD Veterinary Manual |
| [Enlace](https://www.msdvetmanual.com/poultry/helminthiasis/helminthiasis-in-poultry) | 200 | Helminthiasis in Poultry - Poultry - MSD Veterinary Manual |
| [Enlace](https://www.msdvetmanual.com/poultry/infectious-bronchitis/infectious-bronchitis-in-chickens) | 200 | Infectious Bronchitis in Chickens - Poultry - MSD Veterinary Manual |
| [Enlace](https://www.msdvetmanual.com/poultry/mycoplasmosis/mycoplasma-gallisepticum-infection-in-poultry?ruleredirectid=445) | 200 | Mycoplasma gallisepticum Infection in Poultry - Poultry - MSD Veterinary Manual |
| [Enlace](https://www.msdvetmanual.com/poultry/neoplasms-in-poultry/marek-s-disease-in-poultry) | 200 | Marek's Disease in Poultry - Poultry - MSD Veterinary Manual |
| [Enlace](https://www.uoguelph.ca/ahl/content/diagnosing-enteric-disease-backyard-chickens) | 200 | Diagnosing enteric disease in backyard chickens · Animal Health Laboratory |
| [Enlace](https://www.woah.org/es/enfermedad/influenza-aviar/) | 200 | Influenza aviar - OMSA - Organización Mundial de Sanidad Animal |

ICA usa un título HTML genérico; el cuerpo de cada página identifica la enfermedad correspondiente.
