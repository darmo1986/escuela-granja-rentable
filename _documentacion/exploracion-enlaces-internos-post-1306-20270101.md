# Exploración de enlazado interno tras la PR #1306

**Dictamen:** no se añade un enlace en este tramo. Las parejas más pertinentes encontradas chocan con la regla de no enlazar a páginas con referencias comerciales, con PR abiertas en uno de los extremos o con un enlace ya presente. La entrega es solo documental.

## Corte y alcance

Corte de `origin/main`: `ee21c73c649142b54ac658d31abb0fb4b03914ab`, consultado el 1 de enero de 2027 a las 03:54 UTC. El mapa completo paginado contiene 399 PR abiertas y 5.018 rutas de archivo. No se modificaron artículos, guías, HTML ni sitemap. [14]

La exploración se centró en salud y manejo de codornices, equipamiento e incubación. Se excluyeron los pares ya ejecutados en #1300, #1304 y #1306, así como las propuestas agotadas o bloqueadas de #1265, #1267 y #1298. [11] [12] [13]

## Parejas revisadas

| Fuente → destino | Estado comprobado | Dictamen |
|---|---|---|
| `_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md` → `blog/codornices-limpieza-cama.html` | La fuente está publicada y ya trata de cama seca, humedad y amoniaco. No contiene un enlace directo al destino. Ambos archivos están libres de PR abiertas. El destino contiene cuatro enlaces a productos de tienda en su cuerpo. [1] [2] | No enlazar mientras el destino conserve esa sección comercial. |
| `_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md` → `blog/codornices-senales-enfermedad.html` | No hay enlace directo desde la fuente. El destino está incluido en la PR #874 y contiene dos enlaces a productos de tienda. [3] [4] | Bloqueado por solape y por contenido comercial del destino. |
| `_articulos/2026-12-21-cuanto-cuesta-montar-granja-gallinas.md` → `blog/gastos-gallinero-registro-simple.html` | Ambos archivos están libres y no hay enlace directo. El destino incluye tres enlaces a productos de tienda en su cuerpo. [5] [6] | No enlazar bajo la regla vigente de no comercial. |
| `_articulos/2026-11-24-volteo-huevos-incubadora.md` → `blog/limpiar-desinfectar-incubadora-tandas.html` | La fuente está incluida en la PR #899 y recomienda una incubadora de marca en la línea 47. El destino no tiene solape abierto. [7] [8] | No elegible por solape en la fuente y por referencia comercial existente. |
| `_articulos/2026-11-25-huevos-fertiles-guardar-antes-incubar.md` → `blog/limpiar-desinfectar-incubadora-tandas.html` | La fuente está incluida en #876 y #973. También menciona una incubadora de marca en la línea 77. [9] [10] [15] | No elegible por solape y referencia comercial existente. |

Los pares de #1300, #1304 y #1306 siguen excluidos de este tramo. No se modifica ninguno de los archivos de esas PR. [11] [12] [13]

## Siguiente propuesta concreta

Si una revisión futura retira del destino sus cuatro enlaces de tienda y ambos extremos siguen sin solape, volver a evaluar el enlace desde `_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md` hacia `blog/codornices-limpieza-cama.html`. El texto existente «cama seca y libre de mohos» (línea 76) ofrece un ancla contextual; no se propone aplicarlo antes de que el destino cumpla la regla no comercial y se actualice el mapa de PR abiertas. [1] [2]

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/_articulos/2026-12-21-codornices-enfermedades-respiratorias-coriza-amoniaco.md#L72-L76 "Artículo sobre signos respiratorios y manejo de humedad en codornices"
[2]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/blog/codornices-limpieza-cama.html#L187-L190 "Guía de limpieza de codornices y enlaces de tienda"
[3]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/blog/codornices-senales-enfermedad.html#L193-L194 "Guía de señales de enfermedad y enlaces de tienda"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/874/files "Archivos modificados por la PR #874"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/_articulos/2026-12-21-cuanto-cuesta-montar-granja-gallinas.md#L127-L140 "Artículo de presupuesto de una granja de gallinas"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/blog/gastos-gallinero-registro-simple.html#L175-L177 "Guía de registro de gastos con enlaces de tienda"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/_articulos/2026-11-24-volteo-huevos-incubadora.md#L47 "Artículo sobre volteo manual y automático"
[8]: https://github.com/darmo1986/escuela-granja-rentable/pull/899/files "Archivos modificados por la PR #899"
[9]: https://github.com/darmo1986/escuela-granja-rentable/blob/ee21c73c649142b54ac658d31abb0fb4b03914ab/_articulos/2026-11-25-huevos-fertiles-guardar-antes-incubar.md#L77 "Artículo sobre guarda de huevos fértiles"
[10]: https://github.com/darmo1986/escuela-granja-rentable/pull/876/files "Archivos modificados por la PR #876"
[11]: https://github.com/darmo1986/escuela-granja-rentable/pull/1300/files "PR #1300"
[12]: https://github.com/darmo1986/escuela-granja-rentable/pull/1304/files "PR #1304"
[13]: https://github.com/darmo1986/escuela-granja-rentable/pull/1306/files "PR #1306"
[14]: https://github.com/darmo1986/escuela-granja-rentable/pulls "Pull requests abiertas en el repositorio"
[15]: https://github.com/darmo1986/escuela-granja-rentable/pull/973/files "Archivos modificados por la PR #973"
