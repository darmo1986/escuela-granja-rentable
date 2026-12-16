# Zona académica avícola · comprobación del 16 de diciembre de 2026

Base del borrador #661 en cf9e623e. La página conserva un H1, la atribución educativa de Juan y `index,follow` en la rama educativa. Se añaden tarjeta de Guías y entrada en el XML sin activar contenido clínico ni publicar. La revisión es documental y de software, con ayuda de IA. Falta revisión veterinaria nominal. El enlace a la calculadora de nutrientes requiere la ruta `/datos-del-lote/#calcular` del borrador #648. Comprobar la disponibilidad de ambas rutas en la integración.

## Alcance de las referencias

- La [lista de comprobación STROBE-Vet](https://strobevetstatement.wordpress.com/wp-content/uploads/2016/09/strobe-vet-checklist.pdf), apartados de métodos estadísticos y datos descriptivos, pide comunicar datos ausentes y su tratamiento. Los límites mostrados son aritmética editorial derivada para una observación binaria por ave, suponiendo correctos los registros existentes. No permiten inferir el riesgo de las aves no evaluadas. Se conservan por separado la proporción entre observadas y la cobertura.
- En la [ficha de REFLECT de EQUATOR](https://equator-network.org/reporting-guidelines/reflect/index.html) figura el PMID 20002546. Se reemplaza la ficha directa de PubMed que presentó una comprobación de navegador en esta consulta. REFLECT trata de comunicar ensayos aleatorizados.
- En pollos, [Macelline y colaboradores, 2022](https://www.sciencedirect.com/science/article/pii/S2405654522000191), métodos y tabla 5, documentan la corrección por el peso de las bajas. Se explica por qué hace falta identificar el criterio de cada serie.
- Para huevos de gallina, [Sousa y colaboradores, 2024](https://www.mdpi.com/2076-2615/14/4/625), sección 2.3.4, indican cuándo pesaron los huevos y cómo obtuvieron la masa. Los cuatro días pertenecen al estudio y no fijan una pauta de muestreo.
- En codorniz japonesa, [Arunrao y colaboradores, 2023](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1128944/full), métodos, distinguen 180 aves por línea durante crecimiento y 90 hembras por línea para puesta. La diferencia entre los tamaños de grupo no mide mortalidad.

## Controles reproducibles

Desde la raíz del proyecto, ejecutar `node blog/pruebas/comprobar_zona_academica.cjs`. En el ensayo local pasaron 67 casos de cálculos, incluidas las dos semanas simuladas, coberturas parciales que se redondearían al 100 %, ausencia de medición, denominadores nulos, censos diarios variables y formatos ambiguos. También se ensayan las tres búsquedas por especie, el borrado, las anclas, las referencias de accesibilidad y la etiqueta de robots. El control de sitemap y del destino del enlace cruzado se aplica solo si los archivos correspondientes existen en la copia de prueba.

El análisis estático del HTML encontró 33 identificadores distintos, controles etiquetados dentro del contenido y 21 URL externas distintas en el cuerpo. Abrir la fuente durante la consulta no certifica disponibilidad desde todos los países. La simulación con Node no reproduce la interfaz de un móvil, la impresión o un lector de pantalla. No se incorporaron indicaciones clínicas ni datos para patos o pavos.
