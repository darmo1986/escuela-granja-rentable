# Inventario sanitario del 16 de diciembre de 2026

Borrador del PR #638 sobre eca6b96. Las URL siguientes describen la rama y su HTML previsto. No acreditan publicación, rastreo ni indexación de Google.

La [portada](https://granjarentable.com/enfermedades.html) y las nueve fichas A y C forman las diez entradas sanitarias del XML de esta propuesta. Se conservan las diez fichas B con texto y aviso de revisión. Cuento las palabras del contenido específico de cada ficha con los campos que emplea el constructor para el tiempo de lectura. Se excluyen navegación, textos comunes, referencias y nota editorial. El recuento de fuentes específicas excluye la lista común de la OMSA.

| URL de la ficha | Decisión | Aviso | Palabras | Fuentes específicas |
| --- | :---: | --- | ---: | ---: |
| [Coriza infecciosa](https://granjarentable.com/enfermedades/coriza.html) | B | Sin mención específica | 494 | 2 |
| [Micoplasma (M. gallisepticum y M. synoviae)](https://granjarentable.com/enfermedades/micoplasma.html) | B | Verificar país | 501 | 2 |
| [Bronquitis infecciosa](https://granjarentable.com/enfermedades/bronquitis.html) | B | Verificar país | 492 | 2 |
| [Gripe aviar](https://granjarentable.com/enfermedades/gripe-aviar.html) | A | Inmediato | 461 | 2 |
| [Newcastle](https://granjarentable.com/enfermedades/newcastle.html) | A | Inmediato | 512 | 3 |
| [Marek](https://granjarentable.com/enfermedades/marek.html) | B | Sin mención específica | 532 | 2 |
| [Coccidiosis](https://granjarentable.com/enfermedades/coccidiosis.html) | B | Sin mención específica | 536 | 2 |
| [Ácaro rojo](https://granjarentable.com/enfermedades/acaro-rojo.html) | B | Sin mención específica | 412 | 2 |
| [Piojos y otros ácaros](https://granjarentable.com/enfermedades/piojos.html) | B | Sin mención específica | 488 | 2 |
| [Helmintos (lombrices y tenias)](https://granjarentable.com/enfermedades/lombrices.html) | B | Sin mención específica | 474 | 2 |
| [Problemas digestivos](https://granjarentable.com/enfermedades/digestivas.html) | C | Sin mención específica | 408 | 2 |
| [Carencias nutricionales](https://granjarentable.com/enfermedades/carencias.html) | C | Sin mención específica | 438 | 2 |
| [Huevo retenido](https://granjarentable.com/enfermedades/huevo-retenido.html) | A | Sin mención específica | 293 | 2 |
| [Prolapso](https://granjarentable.com/enfermedades/prolapso.html) | A | Sin mención específica | 359 | 2 |
| [Pododermatitis](https://granjarentable.com/enfermedades/pododermatitis.html) | C | Sin mención específica | 457 | 2 |
| [Sarna de las patas](https://granjarentable.com/enfermedades/sarna-patas.html) | A | Sin mención específica | 365 | 2 |
| [Problemas de los pollitos](https://granjarentable.com/enfermedades/pollitos.html) | C | Sin mención específica | 534 | 3 |
| [Gumboro en pollitos](https://granjarentable.com/enfermedades/gumboro.html) | B | Verificar país | 529 | 3 |
| [Salmonella en ponedoras](https://granjarentable.com/enfermedades/salmonela-ponedoras.html) | B | Sin mención específica | 609 | 5 |

## Categorías de navegación

Ocho índices con canonical individual y noindex,follow.

- [Respiratorias](https://granjarentable.com/enfermedades/categoria/respiratorias.html)
- [Enfermedades víricas graves](https://granjarentable.com/enfermedades/categoria/viricas.html)
- [Parásitos](https://granjarentable.com/enfermedades/categoria/parasitarias.html)
- [Digestivas](https://granjarentable.com/enfermedades/categoria/digestivas.html)
- [Carencias nutricionales](https://granjarentable.com/enfermedades/categoria/carencias.html)
- [Problemas de puesta](https://granjarentable.com/enfermedades/categoria/puesta.html)
- [Patas y piel](https://granjarentable.com/enfermedades/categoria/patas.html)
- [Pollitos](https://granjarentable.com/enfermedades/categoria/pollitos.html)

## Diferencias de sitemap

La copia de entrada contiene 607 URL únicas. El constructor de enfermedades conserva la portada, elimina las entradas antiguas de coriza, coccidiosis y ácaro rojo, y añade solo las nueve fichas A y C. Quedan 613 URL únicas en el XML de la rama. El generador del blog suma las dos guías HTML históricas en el ensayo. Se obtienen 615 en ambas ejecuciones locales. El ajuste general de normativa queda a cargo del jefe maestro.

## Pruebas y alcance

- Prueba del constructor y del generador del blog en dos pasadas locales. Se verifican las 28 páginas, los enlaces locales de cada una, las fechas, el alcance por población y los metadatos. Las 297 alteraciones de datos de la prueba negativa se rechazan.
- Se retiraron ocho enlaces del blog a fichas retenidas en seis guías, sin cambiar sus URL. El control de enlaces se repite sobre el HTML generado. Se mantiene la intención del artículo sobre coriza, su URL y la identificación de una gallina en lugar de la imagen de codorniz. La fotografía es ilustrativa.
- Portada y muestra de los tres niveles oficiales en Qt WebEngine a 320, 390, 768 y 1366 píxeles. Con el buscador, los catorce signos devuelven entre dos y cinco fichas cada uno y el aviso precede a los resultados cuando corresponde. Sin scripts sigue visible el aviso de portada. La prueba no equivale a imprimir en todos los dispositivos, compilar con Jekyll ni verificar un despliegue.
- Las fichas enlazan 40 direcciones técnicas distintas consultadas el 16 de diciembre. Los enlaces sanitarios de la portada se comprueban aparte. Se excluyen de la revisión técnica las redes sociales del pie común. La fecha es de consulta documental, no de validación veterinaria. La fuente y el alcance de cada afirmación están desglosados en la ficha. Las carencias se enumeran en LEEME.md.

## Referencias de las fichas

- [Manual veterinario Merck · Coriza infecciosa en aves (septiembre de 2024)](https://www.merckvetmanual.com/poultry/infectious-coryza/infectious-coryza)
- [University of Maryland Extension · Coriza infecciosa, FS-1131](https://extension.umd.edu/resource/infectious-coryza-ic-frequently-asked-questions-faqs-fs-1131)
- [OMSA, Código Sanitario para los Animales Terrestres, capítulo 1.3, artículo 1.3.3 (actualización adoptada en 2024)](https://www.woah.org/fileadmin/Home/eng/Health_standards/tahc/2024/en_chapitre_oie_listed_disease.htm)
- [Manual MSD: infección por Mycoplasma gallisepticum (septiembre de 2025)](https://www.msdvetmanual.com/poultry/mycoplasmosis/mycoplasma-gallisepticum-infection-in-poultry?ruleredirectid=445)
- [Manual MSD · Infección por Mycoplasma synoviae (septiembre de 2025)](https://www.msdvetmanual.com/poultry/mycoplasmosis/mycoplasma-synoviae-infection-in-poultry)
- [Manual veterinario MSD · Bronquitis infecciosa en gallinas y pollos (abril de 2025)](https://www.msdvetmanual.com/poultry/infectious-bronchitis/infectious-bronchitis-in-chickens)
- [University of Florida, IFAS Extension · Bronquitis infecciosa, VM127, p. 2](https://ask.ifas.ufl.edu/publication/PS039/pdf)
- [OMSA · Influenza aviar](https://www.woah.org/es/enfermedad/influenza-aviar/)
- [Ministerio de Agricultura, Pesca y Alimentación de España · Influenza aviar](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/influenza-aviar/influenza_aviar)
- [Manual veterinario MSD · Enfermedad de Newcastle en aves de corral (julio de 2026)](https://www.msdvetmanual.com/poultry/newcastle-disease-and-other-avian-paramyxovirus-infections/newcastle-disease-in-poultry)
- [Ministerio de Agricultura, Pesca y Alimentación de España · Enfermedad de Newcastle](https://www.mapa.gob.es/es/ganaderia/temas/sanidad-animal-higiene-ganadera/sanidad-animal/enfermedades/newcastle/enf_newcastle)
- [USDA APHIS · Enfermedad de Newcastle virulenta (30 de julio de 2025)](https://www.aphis.usda.gov/livestock-poultry-disease/avian/virulent-newcastle)
- [Manual veterinario MSD · Enfermedad de Marek (abril de 2025)](https://www.msdvetmanual.com/poultry/neoplasms-in-poultry/marek-s-disease-in-poultry)
- [University of Maryland Extension · Enfermedad de Marek en lotes pequeños, FS-1007, pp. 1 y 2](https://extension.umd.edu/sites/extension.umd.edu/files/publications/FS-1007%20Recognizing%20and%20Preventing%20Mareks%20Disease%20in%20Small%20Flocks.pdf)
- [Manual veterinario MSD · Coccidiosis en aves de corral (septiembre de 2024)](https://www.msdvetmanual.com/poultry/coccidiosis-in-poultry/coccidiosis-in-poultry)
- [UC Davis, School of Veterinary Medicine · Coccidiosis, p. 1](https://www.vetmed.ucdavis.edu/sites/g/files/dgvnsk491/files/inline-files/Coccidiosis-Coryza-ENG.pdf#page=1)
- [Universidad de California · UC ANR 8162, Common Lice and Mites of Poultry (2005)](https://ucanr.edu/sites/default/files/2020-09/335922.pdf)
- [Universidad de Kentucky · Entomología, ENTFACT-516 (julio de 2012)](https://entomology.mgcafe.uky.edu/ef516)
- [Manual veterinario MSD · Helmintiasis en aves de corral (mayo de 2025)](https://www.msdvetmanual.com/poultry/helminthiasis/helminthiasis-in-poultry)
- [University of New Hampshire Extension · Parásitos internos en gallinas](https://extension.unh.edu/resource/internal-parasites-chickens)
- [Universidad de Guelph · Animal Health Laboratory, AHL Newsletter (2019)](https://www.uoguelph.ca/ahl/content/diagnosing-enteric-disease-backyard-chickens)
- [University of Maryland Extension · Problemas de buche en gallinas de traspatio, EBR-60](https://extension.umd.edu/resource/common-crop-issues-backyard-chickens-ebr-60)
- [Manual veterinario Merck · Carencias nutricionales en aves de corral (septiembre de 2024)](https://www.merckvetmanual.com/poultry/nutrition-and-management-poultry/nutritional-deficiencies-in-poultry)
- [Oregon State University Extension · PNW 477, alimentación de ponedoras (revisado en 2024)](https://extension.oregonstate.edu/sites/default/files/catalog/auto/PNW477.pdf)
- [Manual veterinario Merck · Problemas de manejo en aves de traspatio (abril de 2025)](https://www.merckvetmanual.com/exotic-and-laboratory-animals/backyard-poultry/common-management-related-problems-in-backyard-poultry)
- [Maurice Pitesky, veterinario · Help! My Chicken Is Egg Bound!, UC ANR, p. 3](https://ucanr.edu/sites/default/files/2020-04/323188.pdf#page=3)
- [Cooperative Extension · Prolapso en gallinas ponedoras](https://poultry.extension.org/articles/poultry-health/common-poultry-diseases/prolapse-in-laying-hens/)
- [Manual veterinario MSD · Prolapso del oviducto en aves de producción](https://www.msdvetmanual.com/es/aves-de-corral/trastornos-del-aparato-reproductor-en-aves-de-producci%C3%B3n/prolapso-del-oviducto-en-aves-de-producci%C3%B3n)
- [Universidad de Maryland · FS-1179, Leg Health in Chickens (actualizado el 11 de marzo de 2022)](https://extension.umd.edu/resource/leg-health-chickens-fs-1179)
- [Manual veterinario MSD · Estafilococosis en aves de corral (enero de 2025)](https://www.msdvetmanual.com/poultry/staphylococcosis/staphylococcosis-in-poultry)
- [Manual veterinario MSD · Ácaros en aves de corral, apartado sobre las patas escamosas](https://www.msdvetmanual.com/es/aves-de-corral/artr%C3%B3podos-en-aves-de-corral/%C3%A1caros-en-aves-de-corral)
- [Universidad de New Hampshire Extension · Brooding and Caring for Chicks](https://extension.unh.edu/resource/brooding-and-caring-chicks)
- [OMSA · Bursitis infecciosa o enfermedad de Gumboro](https://www.woah.org/es/enfermedad/bursitis-infecciosa-enfermedad-de-gumboro/)
- [Manual veterinario MSD · Bursitis infecciosa en aves de producción (septiembre de 2024)](https://www.msdvetmanual.com/es/aves-de-corral/bursitis-infecciosa/bursitis-infecciosa-en-aves-de-producci%C3%B3n)
- [OMSA · Código Sanitario para los Animales Terrestres, capítulo 6.5 (2024)](https://www.woah.org/fileadmin/Home/esp/Health_standards/tahc/current/chapitre_biosecu_poul_production.pdf)
- [Manual veterinario MSD · Infecciones paratifoideas de las aves (abril de 2025)](https://www.msdvetmanual.com/es/aves-de-corral/salmonelosis-en-aves-de-producci%C3%B3n/infecciones-paratifoideas-en-aves-de-producci%C3%B3n)
- [Ministerio de Agricultura, Pesca y Alimentación de España · Buenas prácticas de higiene en granjas de puesta](https://www.mapa.gob.es/es/ganaderia/publicaciones/practicas-granjas-avicolas-puesta)
- [CDC de Estados Unidos · Salmonella y aves de corral domésticas (6 de mayo de 2025)](https://www.cdc.gov/media/es/releases/2025/2025-los-cdc-anuncian-un-brote-de-salmonella-vinculado-a-las-aves-de-corral-domesticas.html)
- [FDA de Estados Unidos · Seguridad con los huevos (mayo de 2022)](https://www.fda.gov/media/82236/download)
- [AESAN de España · Red de alertas alimentarias](https://www.aesan.gob.es/operadores-economicos/red-alertas)
