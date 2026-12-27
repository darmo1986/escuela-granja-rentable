# Cierre de ejecución de la auditoría de enlazado de razas #859

## Resultado

Se completó la revisión de las 57 recomendaciones del mapa del PR #859 en dos tramos: lote 1 (filas 1132–1161; PR #877) y lote 2 (filas 1162–1188; este cierre). **En esta ejecución no se aplicó ningún enlace HTML a `main`**: las fuentes siguen en PR de fichas abiertos. Las 56 recomendaciones pendientes de aplicación y la recomendación ya incluida en el borrador del PR #848 quedan relacionadas abajo, agrupadas por PR de origen y con las anclas exactas del mapa. Las seis recomendaciones entre fichas del PR #847 dependen tanto del origen como del destino en ese PR.

La comprobación se hizo contra `origin/main` en el commit base de esta rama. Los destinos de las recomendaciones 1132–1182 existen en `main`; las recomendaciones 1183–1188 apuntan a destinos que solo están en el PR #847. Ninguna fila tuvo simultáneamente fuente y destino publicados en `main`.

## Lote 2: resultado de las 27 recomendaciones restantes

No hay enlaces aplicables en `main`. Las filas 1162–1182 (21 recomendaciones) tienen fuentes en los PR #844, #846, #847 o #848 y destinos verificados en `main`. Las filas 1183–1188 (6 recomendaciones) tienen origen y destino en el PR #847. No se modificaron páginas, `razas.html`, `sitemap.xml` ni ramas/archivos de otros PR.

## Lista consolidada para aplicar tras las fusiones

Cada fila reproduce la ruta y el ancla propuesta en la auditoría #859. «Diferida» significa que no se añadió a `main`; una vez fusionado el PR indicado, comprobar de nuevo la presencia del texto ancla y la ausencia de enlace duplicado antes de aplicarla en un PR posterior. La fila 1161 se conserva aparte como enlace ya presente en el borrador #848: no volver a añadirlo; tras la fusión, validar que su texto deje clara la diferencia entre la codorniz china/pintada y la guía de codorniz japonesa, tal como advierte #859.


### Fuentes del PR #844 — 14 recomendaciones

| Fila #859 | Tema | Fuente → destino | Ancla exacta propuesta | Estado y dependencia |
|---:|---|---|---|---|
| 1132 | Ponedoras | `razas/alicantina.html` → `blog/gallinas-ponedoras.html` | «gallinas ponedoras» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1133 | Ponedoras | `razas/chabo.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «no se presenta como raza de alta producción de huevos» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1134 | Ponedoras | `razas/easter-egger.html` → `blog/empezar-con-10-gallinas-ponedoras.html` | «planificar un pequeño lote de ponedoras» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1135 | Ponedoras | `razas/easter-egger.html` → `blog/nidos-gallinas-ponedoras.html` | «mantener nidos limpios» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1136 | Ponedoras | `razas/fenix-phoenix.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas ponedoras» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1137 | Ponedoras | `razas/indio-de-leon.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «razas de ponedoras para comparar» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1138 | Ponedoras | `razas/lakenvelder.html` → `blog/empezar-con-10-gallinas-ponedoras.html` | «preparar el gallinero y la alimentación de ponedoras» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1139 | Ponedoras | `razas/olive-egger.html` → `blog/nidos-gallinas-ponedoras.html` | «nidos para ponedoras» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1140 | Ponedoras | `razas/serrana-de-teruel.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas ponedoras» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1141 | Ponedoras | `razas/yokohama.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «razas de ponedoras para comparar» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1168 | Trámites y registros generales | `razas/alicantina.html` → `blog/registros-granja-avicola.html` | «llevar registros individuales de nacimientos, parentesco y características observadas» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1169 | Trámites y registros generales | `razas/easter-egger.html` → `blog/registros-granja-avicola.html` | «llevar registros de puesta» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1170 | Trámites y registros generales | `razas/olive-egger.html` → `blog/registros-granja-avicola.html` | «registrar la puesta por gallina» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |
| 1171 | Trámites y registros generales | `razas/pardo-de-leon.html` → `blog/registros-granja-avicola.html` | «registros propios» | Diferida: la fuente solo está en PR #844; el destino está en `main`. Esperar fusión y revalidar. |

### Fuentes del PR #846 — 14 recomendaciones

| Fila #859 | Tema | Fuente → destino | Ancla exacta propuesta | Estado y dependencia |
|---:|---|---|---|---|
| 1142 | Ponedoras | `razas/asil-aseel.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1143 | Ponedoras | `razas/campine.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas de ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1144 | Ponedoras | `razas/cuclillo-de-rennes.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas seleccionadas para la puesta» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1145 | Ponedoras | `razas/fayoumi.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1146 | Ponedoras | `razas/fayoumi.html` → `blog/agua-gallinas-ponedoras-bebederos.html` | «manejo del agua y los bebederos» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1147 | Ponedoras | `razas/flor-d-ametller.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1148 | Ponedoras | `razas/golden-comet-red-star.html` → `blog/empezar-con-10-gallinas-ponedoras.html` | «cómo empezar con diez gallinas ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1149 | Ponedoras | `razas/paraiso.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas de ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1150 | Ponedoras | `razas/shamo.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «razas especializadas en huevos» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1151 | Ponedoras | `razas/siciliana-buttercup.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas de gallinas ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1152 | Ponedoras | `razas/sumatra.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas de gallinas ponedoras» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1158 | Engorde | `razas/cuclillo-de-rennes.html` → `blog/razas-pollos-engorde-cobb-ross-camperos.html` | «comparar con líneas de crecimiento rápido» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1162 | Enfermedades y bioseguridad | `razas/ayam-ketawa.html` → `blog/bioseguridad-10-puntos-granja.html` | «separar aves nuevas o enfermas» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |
| 1172 | Trámites y registros generales | `razas/pairal.html` → `blog/registros-granja-avicola.html` | «llevar registros separados de puesta, peso de los huevos, incubación y nacimientos» | Diferida: la fuente solo está en PR #846; el destino está en `main`. Esperar fusión y revalidar. |

### Fuentes del PR #847 — 26 recomendaciones

| Fila #859 | Tema | Fuente → destino | Ancla exacta propuesta | Estado y dependencia |
|---:|---|---|---|---|
| 1153 | Ponedoras | `razas/barbuda-de-uccle.html` → `blog/nidos-gallinas-ponedoras.html` | «revisar el nido» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1154 | Ponedoras | `razas/dong-tao.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «puesta modesta frente a ponedoras seleccionadas» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1155 | Ponedoras | `razas/janze.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas de ponedoras» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1156 | Ponedoras | `razas/sulmtaler.html` → `blog/mejores-razas-gallinas-ponedoras.html` | «comparar razas de gallinas ponedoras» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1159 | Engorde | `razas/dong-tao.html` → `blog/razas-pollos-engorde-cobb-ross-camperos.html` | «líneas comerciales intensivas» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1160 | Engorde | `razas/sulmtaler.html` → `blog/razas-pollos-engorde-cobb-ross-camperos.html` | «comparar líneas de engorde y camperos» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1163 | Enfermedades y bioseguridad | `razas/barbuda-de-uccle.html` → `blog/bioseguridad-10-puntos-granja.html` | «limite el contacto con aves silvestres y mantenga limpios el equipo y el alojamiento» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1164 | Enfermedades y bioseguridad | `razas/dong-tao.html` → `blog/bioseguridad-10-puntos-granja.html` | «Mantenga cuarentena para aves nuevas» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1165 | Enfermedades y bioseguridad | `razas/euskal-antzara.html` → `blog/bioseguridad-10-puntos-granja.html` | «medidas de bioseguridad para la granja» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1166 | Enfermedades y bioseguridad | `razas/gall-d-indies-menorqui.html` → `blog/bioseguridad-10-puntos-granja.html` | «La bioseguridad es importante en cualquier lote de pavos» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1167 | Enfermedades y bioseguridad | `razas/khaki-campbell.html` → `blog/bioseguridad-10-puntos-granja.html` | «Aplique bioseguridad aunque el grupo sea pequeño» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1173 | Trámites y registros generales | `razas/corredor-indio.html` → `normativa-avicola/index.html` | «normativa avícola por país y escala» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1174 | Trámites y registros generales | `razas/euskal-antzara.html` → `normativa-avicola/index.html` | «normativa avícola por país y escala» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1175 | Trámites y registros generales | `razas/gall-d-indies-menorqui.html` → `normativa-avicola/index.html` | «normativa de tenencia, identificación, movimiento o sacrificio» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1176 | Trámites y registros generales | `razas/khaki-campbell.html` → `normativa-avicola/index.html` | «compruebe los requisitos aplicables antes de adquirir animales» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1177 | Trámites y registros generales | `razas/khaki-campbell.html` → `blog/registros-granja-avicola.html` | «preguntar al criador por registros de puesta y procedencia» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1178 | Trámites y registros generales | `razas/oca-empordanesa.html` → `normativa-avicola/index.html` | «requisitos de registro, sanidad y tenencia» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1179 | Trámites y registros generales | `razas/pavo-mallorquin.html` → `normativa-avicola/index.html` | «requisitos vigentes de registro, sanidad, bienestar y uso del suelo» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1180 | Trámites y registros generales | `razas/pavo-oscense.html` → `normativa-avicola/index.html` | «requisitos que se apliquen en su municipio y comunidad autónoma» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1181 | Trámites y registros generales | `razas/sulmtaler.html` → `normativa-avicola/index.html` | «consultar la normativa avícola aplicable» | Diferida: la fuente solo está en PR #847; el destino está en `main`. Esperar fusión y revalidar. |
| 1183 | Enlaces entre fichas de razas | `razas/euskal-antzara.html` → `razas/oca-empordanesa.html` | «oca empordanesa» | Diferida: fuente y destino solo en PR #847; esperar fusión y revalidar. |
| 1184 | Enlaces entre fichas de razas | `razas/pato-moscovita.html` → `razas/corredor-indio.html` | «No es una línea especializada de alta puesta» | Diferida: fuente y destino solo en PR #847; esperar fusión y revalidar. |
| 1185 | Enlaces entre fichas de razas | `razas/pato-moscovita.html` → `razas/pato-pekin.html` | «Es un ave de carne» | Diferida: fuente y destino solo en PR #847; esperar fusión y revalidar. |
| 1186 | Enlaces entre fichas de razas | `razas/pato-pekin.html` → `razas/khaki-campbell.html` | «Pato Khaki Campbell» | Diferida: fuente y destino solo en PR #847; esperar fusión y revalidar. |
| 1187 | Enlaces entre fichas de razas | `razas/pato-pekin.html` → `razas/corredor-indio.html` | «Pato Corredor Indio» | Diferida: fuente y destino solo en PR #847; esperar fusión y revalidar. |
| 1188 | Enlaces entre fichas de razas | `razas/pato-pekin.html` → `razas/pato-moscovita.html` | «Pato moscovita» | Diferida: fuente y destino solo en PR #847; esperar fusión y revalidar. |

### Fuentes del PR #848 — 3 recomendaciones

| Fila #859 | Tema | Fuente → destino | Ancla exacta propuesta | Estado y dependencia |
|---:|---|---|---|---|
| 1157 | Ponedoras | `razas/colin-de-virginia.html` → `blog/gallinas-ponedoras.html` | «guías sobre gallinas ponedoras» | Diferida: la fuente solo está en PR #848; el destino está en `main`. Esperar fusión y revalidar. |
| 1161 | Codornices | `razas/codorniz-china-pintada.html` → `blog/codornices-ponedoras-cuidados.html` | «cuidados de codornices ponedoras» | Ya presente en el borrador del PR #848; no duplicar. Tras la fusión, revisar la claridad entre especies. |
| 1182 | Trámites y registros generales | `razas/colin-de-virginia.html` → `normativa-avicola/index.html` | «consulta la normativa avícola general de tu país y escala» | Diferida: la fuente solo está en PR #848; el destino está en `main`. Esperar fusión y revalidar. |

### Dependencias y conteo

| PR de origen | Recomendaciones que dependen de ese PR | Aplicadas a `main` | Nota |
|---:|---:|---:|---|
| #844 | 14 | 0 | 10 del lote 1 y 4 del lote 2; sus destinos están en `main`. |
| #846 | 14 | 0 | 12 del lote 1 y 2 del lote 2; sus destinos están en `main`. |
| #847 | 26 | 0 | 6 del lote 1 y 20 del lote 2; las filas 1183–1188 dependen también de destinos en el mismo PR. |
| #848 | 3 | 0 | Dos filas diferidas (1157 y 1182) y una ya presente en el borrador (1161); todo pendiente de publicación/revisión tras la fusión. |
| **Total** | **57** | **0** | **56 diferidas y 1 enlace ya presente en borrador de PR abierto, no en `main`.** |

El PR #851 no origina ninguna de las 57 recomendaciones del mapa; la ficha Pedresa no recibe ni necesita cambios en este cierre. Las fichas 1–5 pendientes de traslado tampoco aparecen como fuente o destino en estas 57 recomendaciones; no se reconstruyeron ni modificaron.

## Orden recomendado cuando los PR fuente se fusionen

1. Tras cada fusión de #844, #846, #847 o #848, actualizar `main` y comprobar cuáles páginas fuente quedaron publicadas. No asumir que todos los archivos de un PR se fusionaron si hubo resolución parcial.
2. Aplicar los enlaces por PR de origen, usando literalmente las anclas listadas y verificando contexto editorial, especialmente los destinos generales de normativa y las advertencias de especie.
3. Buscar cada `href` antes de editar para no duplicar enlaces ya existentes. Para la fila 1161, revisar el enlace que aporta #848 y no crear otro.
4. Crear PR separado por lote de aplicación; correr `git diff --check`, verificar que solo cambien las fichas previstas y revisar URLs y anclas en el diff. No modificar `razas.html` ni `sitemap.xml` salvo que un alcance posterior lo autorice.
5. No se consultó Search Console ni se inició sesión en Google. Este cierre no atribuye impresiones a URLs y no envía solicitud de AdSense.

## Comprobaciones de este cierre

- Se releó la matriz original del PR #859 y se conservaron las anclas de sus 57 filas tal como aparecen.
- Se comprobó en GitHub que los PR #844, #846, #847, #848, #851, #859 y #877 continúan abiertos al preparar este documento.
- Se contrastaron las 57 rutas fuente y destino con `origin/main`; resultado: 0 enlaces con ambos extremos publicados en `main`.
- Solo se añade este informe en una rama nueva basada en `main`; no se alteran fichas ni otros PR.
- `git diff --check` se ejecutará antes del commit y del PR.
