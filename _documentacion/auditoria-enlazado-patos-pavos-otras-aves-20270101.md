# Enlazado de patos, pavos y otras aves: no hay pareja elegible

Al corte de `origin/main` `2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9`, no hay una pareja de enlazado entre artículos de estas aves que cumpla todos los filtros. La única fuente sin solape relevante es la comparativa de gansos y patos; ya enlaza a sus dos guías de gansos y su destino pendiente para patos sigue solapado.[1] [2]

## Censo y bloqueos

El mapa completo de PR abiertas se consultó a las 23:37 UTC y se revalidó a las 23:42 UTC. Contiene 422 PR abiertas, 5.371 cambios de archivo y 2.099 rutas únicas, incluida #1331. El `fetch` más reciente confirmó el mismo SHA de `main` y que #876, #924, #888, #993, #1315, #1324, #1320, #1274 y #1308 siguen abiertas.[2] [3]

| Grupo de artículos en `_articulos/` | Rutas | Rutas libres | Bloqueos principales |
|---|---:|---:|---|
| Patos | 21 | 1* | #876, #925, #973, #993, #1200, #1270, #1274, #1315, #1324 |
| Pavos | 20 | 0 | #876, #973, #993, #1319, #1322 |
| Gansos y ocas | 20 | 1* | #888, #924, #983, #1315, #1320, #1322, #1324 |
| Avestruces | 20 | 0 | #876, #924, #925, #983, #993, #1201, #1301, #1315, #1324, #1327 |

\* La ruta libre es la misma comparativa `_articulos/2026-12-21-gansos-vs-patos-comparativa-pastoreo-carne-manejo.md`, incluida en ambos grupos. En total, 80 de las 81 rutas de artículos están tocadas por alguna PR abierta. También hay una noticia sobre perdices y patos afectada por #1308.[2] [4] [5]

No hay páginas HTML estáticas de patos, pavos, gansos u otras especies de la lista fuera del directorio de tienda. Los artículos y guías relevantes se encuentran como Markdown en `_articulos/`.[1]

## Parejas comprobadas

| Fuente → destino | Estado de ambos extremos y enlace | Dictamen |
|---|---|---|
| `_articulos/2026-12-21-gansos-vs-patos-comparativa-pastoreo-carne-manejo.md` → `guia-completa-cria-gansos-ocas.html` | Fuente libre; el enlace ya existe. El destino está tocado por #888, #924 y #1324. | Descartado: enlace duplicado y destino solapado.[4] [5] |
| La misma comparativa → `gansos-guardianes-desbroce-herbicida-natural-limites.html` | Fuente libre; el enlace ya existe. El destino está tocado por #888, #924 y #1322. | Descartado: enlace duplicado y destino solapado.[4] [6] |
| La misma comparativa → `guia-completa-cria-patos.html` | Fuente libre; no tiene este enlace. El destino está tocado por #876, #993, #1315 y #1324. | Descartado por solape del destino.[4] [7] |
| `_articulos/2026-12-20-patos-espacio-refugio-cercados-depredadores.md` → `guia-completa-cria-patos.html` | Fuente tocada por #876; destino tocado por #876, #993, #1315 y #1324. | Descartado por solape en ambos extremos.[8] [7] |
| `_articulos/2026-12-21-pavos-estres-calor-verano-ventilacion-agua.md` → `guia-completa-cria-pavos.html` | Fuente tocada por #876; destino por #876 y #993. | Descartado por solape en ambos extremos.[9] [10] |
| `_articulos/2026-12-20-avestruces-manejo-fisico-seguro-capucha-corral.md` → `guia-completa-cria-avestruces.html` | Fuente tocada por #876 y #924; destino por #876, #924, #983, #993, #1315 y #1324. | Descartado por solape en ambos extremos.[11] [12] |
| `_noticias/2026-12-31-navarra-perdices-patos-newcastle.md` → guía relacionada | Fuente tocada por #1308; no hay una guía estática de perdices en el árbol de `main`. | No elegible: solape en la fuente y sin destino de guía equivalente verificado.[13] |

## Siguiente candidata condicional

Cuando se liberen el destino y su rama editorial, reevaluar primero la comparativa libre `_articulos/2026-12-21-gansos-vs-patos-comparativa-pastoreo-carne-manejo.md` → `guia-completa-cria-patos.html`. La comparativa trata de ambas especies y ya enlaza por separado a las guías de gansos; el enlace a la guía de patos no existe. La guía de patos no contiene marcadores de afiliados, Amazon, tienda, ebooks, banners ni productos en su texto fuente.[4] [7]

Antes de ejecutar esa pareja, volver a actualizar `origin/main`, revisar los dos extremos contra todas las PR abiertas y confirmar que no se añadió ya el enlace.[2]

## Referencias

[1]: https://github.com/darmo1986/escuela-granja-rentable/commit/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9 "origin/main al corte"
[2]: https://github.com/darmo1986/escuela-granja-rentable/pulls?q=is%3Aopen "PR abiertas del repositorio"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/1331 "PR #1331 incluida en el mapa"
[4]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-gansos-vs-patos-comparativa-pastoreo-carne-manejo.md "Comparativa de gansos y patos"
[5]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-guia-completa-cria-gansos-ocas.md "Guía completa de cría de gansos"
[6]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-gansos-guardianes-desbroce-herbicida-natural-limites.md "Gansos guardianes y desbroce"
[7]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-20-guia-completa-cria-patos.md "Guía completa de cría de patos"
[8]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-20-patos-espacio-refugio-cercados-depredadores.md "Espacio y refugio para patos"
[9]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-21-pavos-estres-calor-verano-ventilacion-agua.md "Calor, ventilación y agua en pavos"
[10]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-20-guia-completa-cria-pavos.md "Guía completa de cría de pavos"
[11]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-20-avestruces-manejo-fisico-seguro-capucha-corral.md "Manejo físico seguro de avestruces"
[12]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_articulos/2026-12-20-guia-completa-cria-avestruces.md "Guía completa de cría de avestruces"
[13]: https://github.com/darmo1986/escuela-granja-rentable/blob/2e9cff8f5a4386d0fd7d769aa397a10bfdb876f9/_noticias/2026-12-31-navarra-perdices-patos-newcastle.md "Noticia sobre Newcastle en Navarra"
