# Datos del lote avícola · cotejo para el PR #648

**Responsable y firma de este cotejo documental y aritmético**  
ChatGPT (OpenAI), 16 de diciembre de 2026.

He contrastado los pasajes y las tablas indicados a continuación con las fuentes enlazadas y he recalculado los ejemplos. Esta atribución identifica a la herramienta de IA que hizo el cotejo. Falta la revisión humana de jefe maestro y no hay firma veterinaria. Juan es creador educativo de avicultura. No es veterinario ni avicultor en activo.

**Alcance del borrador.** La ruta propuesta es `/datos-del-lote/`, con canonical propio y `index,follow` en la rama. Su tarjeta de Guías y la entrada del XML forman parte del mismo borrador. Falta aprobación editorial para publicar. El documento separa pollo de engorde, gallina de puesta o reproducción y codorniz japonesa de puesta, carne o reproducción. No se asignan las cifras a otras líneas, patos o pavos. La herramienta estima medias de consumo y aportes de un solo pienso. Los demás indicadores se calculan a mano. La ficha es independiente y carece de historial.

## Cifras de investigación

| Fuente primaria y ubicación | Cifras cotejadas y alcance |
|---|---|
| [Macelline y cols., Animal Nutrition, 2022](https://www.sciencedirect.com/science/article/pii/S2405654522000191), métodos 2.3 y 2.4 y tabla 5. DOI 10.1016/j.aninu.2022.01.003. | 360 machos Ross 308 de línea parental. Ensayo de los días 14 a 35 tras la eclosión. Usaron el peso de las aves muertas o retiradas para ajustar consumo y conversión. El denominador de conversión es la ganancia de peso vivo. AMEn corresponde a energía metabolizable aparente corregida por balance de nitrógeno. El ajuste pertenece a ese estudio. |
| [Arunrao y cols., Frontiers in Genetics, 2023](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1128944/full), métodos de selección y de producción y tabla 1. DOI 10.3389/fgene.2023.1128944. | Cuatro líneas de codorniz japonesa de Tamil Nadu. Crecimiento con 180 aves por línea hasta la semana 5, seguidas de 90 hembras por línea para puesta de las semanas 6 a 16. Medias de peso vivo a la semana 5 de 235,31 g en L3 y 203,62 g en L4. L3 se seleccionó por peso a la semana 6 y L4 por número de huevos. La eficiencia se midió por docena producida. La variante por docena vendible es una adaptación contable de la guía. |
| [Ton y cols., Tropical Animal Health and Production, 2026](https://link.springer.com/article/10.1007/s11250-026-05412-z), métodos y tabla 2. DOI 10.1007/s11250-026-05412-z. | 540 hembras de codorniz japonesa Fujikura, en condiciones termoneutras. Fases de 60 a 172 y de 173 a 285 días. En la segunda fase, fila de consumo de pienso, la interacción energía × lisina digestible tiene p = 0,001. La tabla identifica la energía como ME. No se presupone que sea EMAn. |
| [Scappaticcio y cols., Poultry Science, 2022, 101(12), 102197](https://www.sciencedirect.com/science/article/pii/S0032579122004862), métodos y tabla 2. DOI 10.1016/j.psj.2022.102197. | 1.000 Lohmann Brown Classic. Diseño de 2 concentraciones de EMAn por 5 relaciones de lisina digestible ileal estandarizada a EMAn. La web muestra exclusivamente el período de las semanas 18 a 21. Desglose de las medias debajo. |
| [Makanjuola y cols., Poultry Science, 2021, 100(5), 101062](https://www.pure.ed.ac.uk/ws/portalfiles/portal/202550193/1_s2.0_S0032579121000961_main.pdf), resumen, «Data Collection» y «Data Editing». DOI 10.1016/j.psj.2021.101062. | **11.729 gallinas con 188.099 registros semanales tras la depuración.** El resumen identifica **38.260 registros de pedigrí**. La descripción de la recogida inicial alude a las 38.260 hembras del conjunto de partida. Para la población analizada se toma el recuento explícito de «Data Editing». Se estudió la incubabilidad sobre fértiles de una línea pura de reproductoras de engorde. |
| [Próchniak y cols., BMC Veterinary Research, 2025](https://link.springer.com/article/10.1186/s12917-025-04575-5), métodos y [tabla 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11863567/), columna de 0 días de almacenamiento. DOI 10.1186/s12917-025-04575-5. | Diseño de 756 huevos de codorniz japonesa, 14 grupos de 54 huevos con 6 repeticiones por grupo. El número de grupos del diseño se obtuvo de los métodos. En la columna indicada, 81,48 % de nacidos por colocados y 95,14 % por fértiles. Se reproducen las medias publicadas sin reconstruir recuentos a partir de porcentajes redondeados. |

### Tabla de ponedoras de Scappaticcio

Los valores de p proceden de la columna del efecto principal de la EMAn de la tabla 2. Cada media reúne los tratamientos de ese nivel de energía. Se leen de la fuente los consumos diarios publicados, sin recalcular la energía o la lisina con medias ya redondeadas.

| Variable por gallina y día | 2.750 kcal/kg | 2.800 kcal/kg | p para EMAn |
|---|---:|---:|---:|
| Pienso, g | 87,1 | 84,4 | 0,003 |
| Energía, kcal | 239 | 236 | 0,210 |
| Lisina digestible, mg | 627 | 617 | 0,093 |

La diferencia en pienso es 87,1 − 84,4 = 2,7 g. Al comparar con 0,05 (5 %), solo el valor de p del consumo de pienso queda por debajo entre esas tres filas. La falta de significación en las otras dos no prueba equivalencia. Se evita presentar estos consumos como objetivos.

## Fórmulas y fuentes técnicas

- La [Universidad Agrícola de Tamil Nadu, Layer Production Indices](https://agritech.tnau.ac.in/expert_system/poultry/Layer%20Production%20Indices.html) distingue HDEP de HHEP. La primera tasa usa los huevos producidos y la suma de hembras vivas de cada día del mismo período, multiplicando el cociente por 100. Para la acumulada por gallina alojada se usa el censo inicial y se expresa el cociente en huevos por gallina. Los machos quedan fuera de ambos denominadores de puesta.
- El balance de pienso es una identidad de inventario. A las existencias iniciales se suman entradas y se restan existencias finales, devoluciones y mermas registradas una sola vez. Si comparten pienso varios grupos inseparables, el promedio de consumo usa todas las aves consumidoras. Con pérdidas desconocidas queda una estimación de desaparición. Para una docena, kg consumidos × 12 ÷ huevos del período. Si se usan huevos vendibles se debe identificar la exclusión de descartes.
- Para un porcentaje en masa, 1 % = 10 g/kg = 10.000 mg/kg. El aporte en mg/ave-día es kg de pienso por ave-día × porcentaje numérico × 10.000. El aporte energético es kg por ave-día × kcal/kg. Si el análisis está en materia seca hay que aplicar la fracción de materia seca al peso consumido para calcular a mano. Solo se suman aportes de la misma base, grupo y período.
- La [guía comercial Hy-Line Brown de diciembre de 2025, pp. 14–15](https://www.hyline.com/filesimages/Hy-Line-Products/Hy-Line-Product-PDFs/Brown/BRN%20STD%20SPN.pdf#page=14) muestra cantidades diarias y concentraciones según consumo. Se distinguen totales y digestibles y la metionina del conjunto metionina + cistina. Se cita para interpretar columnas. La [revisión de Macelline y cols. de 2021](https://www.sciencedirect.com/science/article/pii/S0032579121000705), DOI 10.1016/j.psj.2021.101036, describe variación de las estimaciones con edad, estirpe, dieta y método. Es una fuente secundaria, sin cifras trasladadas al ejemplo.
- En incubación, las razones por colocados y por fértiles se apoyan en los trabajos de Próchniak y Makanjuola. Las definiciones de cobertura (evaluables ÷ colocados) y fertilidad aparente (clasificados como fértiles ÷ evaluables) son convenciones de registro de esta ficha. Se multiplican por 100 para expresarlas como porcentaje. Se exige correspondencia entre numerador y denominador. Si falta, o el divisor es cero, el indicador queda sin calcular.
- La [lista STROBE-Vet](https://strobevetstatement.wordpress.com/wp-content/uploads/2016/09/strobe-vet-checklist.pdf), apartados 6, 9 y 12, y la [explicación de O’Connor y cols., 2016, Journal of Veterinary Internal Medicine 30, 1896–1928](https://onlinelibrary.wiley.com/doi/10.1111/jvim.14592) orientan sobre selección, sesgos, agrupación y datos faltantes en estudios observacionales. [REFLECT, Sargeant y cols., 2010, Zoonoses and Public Health 57, 105–136](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1863-2378.2009.01312.x) orienta sobre asignación, medición, análisis e incertidumbre en ensayos. El ejemplo de una nave por dieta ilustra confusión entre nave y dieta. Ninguna lista certifica la validez de un estudio.
- La EFSA (2023) trata los daños del plumaje en [ponedoras](https://www.efsa.europa.eu/en/efsajournal/pub/7789) y la marcha en [pollos de engorde](https://www.efsa.europa.eu/en/efsajournal/pub/7788). Se identifican indicadores por población, sin derivar umbrales clínicos ni obligaciones legales.

## Cálculos independientes de los ejemplos simulados

Todos los recuentos, consumos, porcentajes de composición y energías de este apartado son datos pedagógicos de Granja Rentable. No proceden de los lotes de investigación ni de mediciones de Juan.

- Censo variable durante cuatro días. 30 + 30 + 29 + 29 = 118 gallinas-día. Con el censo de apertura constante se obtendrían 30 × 4 = 120 y la puesta calculada sería menor para la misma producción positiva.
- Caso de dos lotes. Durante cuatro días se mide solo el pienso de las hembras. Se descuentan las mermas. Las tandas de incubación proceden de otro período y comparten fechas de colocación y cierre.

| Comprobación | Lote A | Lote B |
|---|---|---|
| Exposición | 30 × 4 = 120 gallinas-día | 40 × 4 = 160 gallinas-día |
| Puesta | 96 ÷ 120 × 100 = 80 % | 112 ÷ 160 × 100 = 70 % |
| Pienso | 12 kg = 12.000 g. 12.000 ÷ 120 = 100 g/ave-día | 14,4 kg = 14.400 g. 14.400 ÷ 160 = 90 g/ave-día |
| Lisina digestible | 0,79 % = 7.900 mg/kg. 7.900 × 0,100 = 790 mg/ave-día | 0,84 % = 8.400 mg/kg. 8.400 × 0,090 = 756 mg/ave-día |
| Metionina digestible | 0,39 % = 3.900 mg/kg. 3.900 × 0,100 = 390 mg/ave-día | 0,41 % = 4.100 mg/kg. 4.100 × 0,090 = 369 mg/ave-día |
| EMAn | 2.700 × 0,100 = 270 kcal/ave-día | 2.800 × 0,090 = 252 kcal/ave-día |
| Fertilidad aparente | A-1, 95 ÷ 100 = 95 %, 0 desconocidos | B-1, 90 ÷ 100 = 90 %, 0 desconocidos |
| Nacidos por colocados | 88 ÷ 100 = 88 % | 84 ÷ 100 = 84 % |
| Nacidos por fértiles aparentes | 88 ÷ 95 × 100 ≈ 92,63 % | 84 ÷ 90 × 100 ≈ 93,33 % |

Las diferencias B menos A son +16 huevos, +40 gallinas-día, −10 puntos porcentuales de puesta, −10 g de pienso y −34 mg de lisina por ave-día. En incubación hay 4 nacidos menos por 100 colocados y una diferencia de (84 ÷ 90 − 88 ÷ 95) × 100 ≈ +0,70 puntos porcentuales sobre fértiles aparentes. Se supone que todos los nacimientos ocurrieron dentro de ese subconjunto. Una sola tanda por lote impide adjudicar el resultado a la alimentación.

- Tanda con cobertura parcial. 84 ÷ 100 = 84 % de nacidos por colocados, 60 ÷ 100 = 60 % de cobertura y 54 ÷ 60 = 90 % de fertilidad aparente. Sin identificación de los nacidos entre los 54, el 155,6 % de 84 ÷ 54 × 100 es un error deliberado que ilustra la mezcla de denominadores.
- Observación de plumaje. 12 ÷ 80 = 15 % y 8 ÷ 25 = 32 % en las respectivas muestras. No se generaliza a la nave ni se atribuye causa.

## Límites de la calculadora y controles locales

Los siguientes son **límites de software elegidos para detectar errores de unidad**, sin respaldo como rangos biológicos, necesidades nutricionales o criterios de aceptación de un pienso. El censo exige un entero positivo y el pienso una cantidad positiva. Se admiten medias entre 1 y 500 g/ave-día en pollos y gallinas y entre 1 y 100 en codorniz japonesa, una suma de lisina y metionina entre 0 y 5 % y EMAn entre 1.000 y 5.000 kcal/kg. Un dato dentro de estos límites puede seguir siendo incorrecto. Se muestran las fórmulas para revisar casos fuera del intervalo.

El analizador admite hasta 18 caracteres y 6 decimales. Se presentan hasta 3 decimales y se distingue un valor positivo inferior a 0,001 del cero. En energía y censo, `2.700` significa 2700. En kg y porcentajes se rechaza un punto que también pueda separar miles, como `1.200`. La coma expresa decimales. Las entradas `0.79` y `0,79` se interpretan igual. En el lote A, `2.700,50` kcal/kg × 0,100 kg = 270,05 kcal por ave y día.

- Ejecutar `node blog/pruebas/comprobar_aportes.js` desde la raíz. Se comprobaron 72 casos de entrada más las aserciones de selección, borrado, errores, ausencia frente a cero y restricciones del ejemplo. La prueba comprueba el sitemap cuando está presente. Los seis destinos reinician los campos al cambiar. Solo la reproducción de gallinas habilita el ejemplo.
- En Qt WebEngine, con CSS y logo locales, se probaron anchos de 320, 390, 768 y 1366 píxeles sin desbordamiento horizontal del documento. Se verificaron el ejemplo, la entrada española de energía con decimales, el rechazo de un valor de escala incorrecta y el reinicio al cambiar de grupo.
- Comprobadas las anclas, los identificadores y las referencias de accesibilidad del HTML. Los enlaces a otras páginas del sitio figuran en el sitemap de la copia base. Las rutas de datos del lote y veterinaria avícola están fuera de ese mapa. Verificar de nuevo tras integrar la rama de trabajo y antes de cualquier publicación.
- Estas pruebas locales no acreditan el funcionamiento de la impresión en todos los navegadores ni la disponibilidad futura de enlaces externos. El visto bueno editorial y la revisión profesional siguen pendientes.


## Segunda comprobación documental · 16 de diciembre de 2026

Se cotejó la tabla 2 de Scappaticcio en la [página del editor](https://www.sciencedirect.com/science/article/pii/S0032579122004862) y en el PDF, al encontrar una comprobación de navegador en PubMed. Coinciden las tres parejas de medias y los tres valores de p de la columna de energía. Se enlaza también la [revisión de aminoácidos de Macelline](https://www.sciencedirect.com/science/article/pii/S0032579121000705) en la editorial y su [trabajo de 2022 sobre pollos](https://www.sciencedirect.com/science/article/pii/S2405654522000191) en la editorial. La cifra de gallinas reproductoras y los registros de pedigrí se contrastaron con el PDF de la Universidad de Edimburgo. Las referencias de la EFSA incluyen el dictamen de ponedoras de Wiley, su resumen en PDF y el resumen oficial de pollos en español.

Se conserva el cálculo nutricional únicamente en esta página. La biblioteca de consulta del PR #661 enlaza al formulario desde otra ruta. Ambas propuestas continúan fuera del sitemap en espera de revisión. No se asigna a un veterinario la comprobación realizada por la herramienta.

## Reauditoría del borrador #648 · 16 de diciembre de 2026

Base c1987ede. Los PDF directos de PubMed Central para Macelline (2022) y Scappaticcio (2022) interpusieron pantallas de descarga o comprobación de navegador en esta consulta. Se sustituyeron por las páginas de los editores. Se cotejaron las seis medias y tres valores de p en la tabla 2 de Scappaticcio, las fases de Ton, el diseño y los pesos de codorniz de Arunrao, la distinción de aminoácidos en Hy-Line y los recuentos de Makanjuola en el PDF institucional. Para las medias de Próchniak se consultó la tabla 1 del texto indexado en PubMed Central. La primera vista del editor no mostraba esas celdas. La lectura documental no garantiza acceso permanente.

En `/datos-del-lote/#tanda` se pueden comprobar los denominadores y la procedencia de los nacimientos para una tanda cerrada. Se asume un nacimiento como máximo por huevo y un único criterio de cierre. La comprobación de consistencia es propia. Si hay 100 colocados, 84 nacimientos y 54 fértiles aparentes, solo 46 huevos quedan fuera del subconjunto. Declarar 30 nacimientos vinculados dejaría 54 para esos 46 huevos. La herramienta pide comprobar el registro. Si falta el vínculo, no calcula la tasa por fértiles. El ejemplo de gallina no se traslada a codorniz japonesa.

En la copia de trabajo `node blog/pruebas/comprobar_aportes.js` superó 72 pruebas de aportes y 23 de cierre de tanda, incluidas coberturas parciales, datos ausentes, cero, extremos de redondeo, cambios de especie y rechazo de combinaciones imposibles. Se revisó estáticamente un H1, 43 identificadores únicos, referencias internas y etiquetas de los controles del contenido. Hay 16 destinos externos distintos en el cuerpo. En la nueva rama la prueba exige una tarjeta en Guías y la canónica sin alias en el XML. Las pruebas de navegador de apartados anteriores corresponden a versiones anteriores al nuevo formulario. Quedan la auditoría de la integración y la revisión profesional.
