# Checklist de integración: lote 2, fichas 21–35

**Estado:** rama preparada para PR/revisión; no fusionada.
**Fecha de integración/revisión:** 20 de diciembre de 2026.
**Alcance:** exclusivamente las fichas 21–35 y su enlace editorial desde el directorio y sitemap.

## Criterios comunes aplicados

- [x] Se localizaron y leyeron los quince borradores indicados; el contenido editorial procede de ellos, sin reconstruir fichas ausentes.
- [x] Título, metadescripción y canonical se cotejaron con las filas 64–78 de la matriz de planificación del PR #843.
- [x] Se incluyen fuentes visibles enlazadas en cada ficha y referencias internas desde el texto a su lista de fuentes.
- [x] Las páginas tienen canonical propia, metadatos sociales, JSON-LD Article y aviso educativo que identifica a Juan como creador de contenido, no veterinario ni avicultor.
- [x] Las fichas enlazan solo a rutas presentes en `origin/main`; no se enlazan clusters #827/#829/#830 mientras sus canonicals no existan en main.
- [x] Solo se agregaron enlaces editoriales al directorio; no se regeneró el comparador/catálogo ni se alteró su tabla. El bloque nuevo no incluye promoción, tienda, afiliados ni ebooks.
- [x] Se añadieron al sitemap 15 URLs nuevas únicas, todas con `lastmod` 2026-12-20; XML bien formado.
- [x] Licencias, autorías y dimensiones declaradas para las diez imágenes contrastadas con metadatos de sus páginas originales de Commons.
- [ ] Respuesta directa HTTP/MIME: Onagadori respondió HTTP 200 `image/jpeg`; las nueve URLs originales restantes respondieron HTTP 429 desde este entorno. Un segundo intento con miniaturas respondió HTTP 400. No se marca esta verificación como aprobada; reintentar antes de fusionar/publicar.
- [x] Fayoumi: licencia corregida a CC BY-SA 3.0 de acuerdo con metadatos actuales de Commons, que difieren de CC BY-SA 2.0 citada en el borrador.

> Alcance editorial: que una referencia aparezca en la página no equivale a una auditoría independiente de cada afirmación ni a validación del borrador completo. Las afirmaciones se conservaron con sus límites expresos y atribuciones.

## Revisión individual

| Ficha | Ruta y borrador | Imagen/licencia o razón de omisión | Cautelas aplicadas |
|---|---|---|---|
| 21 Pairal | `/razas/pairal.html` · `21-pairal.md` | Sin foto: no se halló archivo original con autoría/licencia comercial verificables. | Estándar FESACOCUR no equivale a inclusión en catálogo oficial español. El artículo de 2017 estudió 43 huevos (40,3 g; DE 4,27), no puesta anual. |
| 22 Paraíso | `/razas/paraiso.html` · `22-paraiso.md` | Sin foto: la fotografía consultada no acredita licencia de reutilización comercial. | Separar estándar histórico Paraíso blanca (1927–1932) de testimonio 2018 sobre línea leonado. No inferir estatus MAPA desde una consulta bloqueada. |
| 23 Flor d’Ametller | `/razas/flor-d-ametller.html` · `23-flor-ametller.md` | Sin foto: candidata Commons es una fotografía de flores de almendro, no de un ave. | Mantener separado mínimo de estándar (35 g) y media de una muestra de 40 huevos (33,6 g); no inferir puesta anual. |
| 24 Golden Comet / Red Star | `/razas/golden-comet-red-star.html` · `24-golden-comet-red-star.md` | Sin foto: no se verificó una imagen identificada inequívocamente y con licencia comercial. | Son líneas/productos sex-link, no una raza uniforme; cada cifra se atribuye a su proveedor y no se convierte en garantía. |
| 25 Onagadori | `/razas/onagadori.html` · `25-onagadori.md` | Usada: Diandra Dills, Gold Onagadori.jpg, CC BY-SA 3.0; Commons: https://commons.wikimedia.org/wiki/File:Gold_Onagadori.jpg. HTTP 200, image/jpeg según comprobación inicial; original 480×611. | Historia tradicional diferenciada de evidencia; puesta anual secundaria y edad de madurez del estudio no son garantías generales. |
| 26 Ayam Ketawa | `/razas/ayam-ketawa.html` · `26-ayam-ketawa.md` | Sin foto: el archivo “The Laughing Chicken” no identifica inequívocamente la raza en Commons. | No generalizar muestras locales (incluidos 170 adultos de dos distritos) a toda población; datos de gallinas locales no se atribuyen a Ayam Ketawa. |
| 27 Sumatra | `/razas/sumatra.html` · `27-sumatra.md` | Usada: Dimas pramuditha, Ayam black sumatra.jpg, CC BY-SA 4.0; Commons: https://commons.wikimedia.org/wiki/File:Ayam_black_sumatra.jpg; original 602×448. | Pesos de estándar no son promedios; puesta aproximada de fuente de conservación no es garantía. No trasladar menciones históricas de combate como uso recomendado. |
| 28 Asil / Aseel | `/razas/asil-aseel.html` · `28-asil.md` | Usada: V. Thamaraiselvi, Asil chicken Chicken breed.jpg, CC BY-SA 4.0; Commons: https://commons.wikimedia.org/wiki/File:Asil_chicken_Chicken_breed.jpg; original 1080×1434. | Descripción histórica sin glorificar ni instruir peleas. Estándares/terminología varían; cifras de planteles o estudios no son universales. |
| 29 Shamo | `/razas/shamo.html` · `29-shamo.md` | Usada: Minseong Kim, Shamo chicken.jpg, CC BY-SA 4.0; Commons: https://commons.wikimedia.org/wiki/File:Shamo_chicken.jpg; original 2258×4009. | Mencionar historia de combate solo como contexto, sin instrucciones. Distinguir estándares; guía USU es referencia general. |
| 30 Croad Langshan | `/razas/croad-langshan.html` · `30-croad-langshan.md` | Usada: lámina histórica Langshan, Allen & Ginter / August Gast (1891), CC0 1.0; Commons: https://commons.wikimedia.org/wiki/File:Langshan,_from_the_Prize_and_Game_Chickens_series_(N20)_for_Allen_&_Ginter_Cigarettes_MET_DP835075.jpg; original 1572×2818. | Está etiquetada como ilustración genérica Langshan histórica; no foto de aves actuales ni prueba de Croad Langshan. Pesos discrepantes atribuidos a cada fuente. |
| 31 Coucou de Rennes | `/razas/cuclillo-de-rennes.html` · `31-cuclillo-rennes.md` | Usada: Thomon, Poule coucou de Rennes 2019.jpg, CC BY-SA 4.0; Commons: https://commons.wikimedia.org/wiki/File:Poule_coucou_de_Rennes_2019.jpg; original 3864×5152. | Condiciones (10 m²/ave, 130 días) limitadas al circuito regional descrito, no requisitos universales. |
| 32 Campine | `/razas/campine.html` · `32-campine.md` | Usada: Cirasa Giovanni, Campine Silver.jpg, CC BY-SA 3.0; Commons: https://commons.wikimedia.org/wiki/File:Campine_Silver.jpg; original 1024×768. | Rango de puesta de fuente de conservación sin contexto de población/edad/sistema; no añadir masa de huevo sin fuente. La guía sanitaria es general. |
| 33 Siciliana / Buttercup | `/razas/siciliana-buttercup.html` · `33-siciliana-buttercup.md` | Usada: Just chaos, Sicilian Buttercup Chicken.jpg, CC BY 2.0; Commons: https://commons.wikimedia.org/wiki/File:Sicilian_Buttercup_Chicken.jpg; original 799×655. | Mantener nombres atribuidos a las fuentes y discrepancia de pesos; no inventar mínimos de espacio o temperatura. |
| 34 La Flèche | `/razas/la-fleche.html` · `34-la-fleche.md` | Usada: Gord Webster, La Flèche close-up.jpg, CC BY-SA 2.0; Commons: https://commons.wikimedia.org/wiki/File:La_Fl%C3%A8che_close-up.jpg; original 2048×1536. | Alt y pie dicen “ejemplar”; no se asigna sexo sin comprobación. Separar estándares/estudios de pautas generales. |
| 35 Fayoumi | `/razas/fayoumi.html` · `35-fayoumi.md` | Usada: Joe Mabel, archivo Fayoumi recortado; Commons actual indica CC BY-SA 3.0: https://commons.wikimedia.org/wiki/File:Cory%27s_chickens_09_-_Egyptian_Fayoumi_pullet_(28488787120)_(cropped).jpg; original 2058×2255. | La licencia en la página se corrigió de CC BY-SA 2.0 indicada en borrador a CC BY-SA 3.0 conforme a Commons. Separar resultados experimentales de líneas de datos de campo; no atribuir resistencia universal ni estándar vigente no verificado. |

## Fuera de este lote

- **Fichas 1–4:** recuperadas en la tarea fuente, pero pendientes de traslado a esta tarea. No se crearon páginas ni se reconstruyó contenido.
- **Ficha 5 (Cobb 500):** el borrador no fue recuperable en esta integración y está en proceso de reconstrucción en la tarea fuente; permanece pendiente aquí. No se creó página.
- **Ficha 8:** sigue excluida hasta resolver sin dudas la denominación Cántabra/Pedresa. No se creó página ni se incluyó en el directorio o sitemap.

## Comprobaciones pendientes de revisión/fusión

- [x] 15 páginas creadas y rutas del lote presentes en el directorio y sitemap.
- [x] Metadatos/canonical/JSON-LD de las páginas alineados con la matriz.
- [ ] Completar comprobación directa HTTP 200 y MIME de las nueve imágenes bloqueadas/limitadas desde este entorno; no declarar como aprobada hasta repetirla con éxito.
- [ ] Revisión y fusión por jefe maestro. No fusionar esta rama ni publicar estas páginas desde este trabajo.
