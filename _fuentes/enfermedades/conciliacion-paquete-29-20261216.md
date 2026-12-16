# Conciliación de las 29 fichas del paquete del 16 de diciembre

Entrada comprobada mediante SHA-256 `2791f591671114f8b57e6ae5c27f75a874e5d9f001c44658ecf01b3a2cb21806`. Base de comparación del #638: `e03a3e0`. Se cotejaron solo el inventario de salud y su nota; el archivo y sus textos clínicos no se incluyeron en Git. No se ejecutó código del paquete.

## Resultado

- 29 identificadores originales y únicos: 19 ya presentes con el mismo código de población y la misma lista de URLs de fuentes; entre ellos, 10 fichas idénticas como objetos JSON y 9 con diferencias de redacción. No se sobrescribió ninguna. Las señales de que una versión estaba editorialmente disponible no constituyen aprobación veterinaria.
- Los otros 10 identificadores no son 10 altas: 2 equivalencias de tema con anexos existentes; 1 solape de arranque que se mejora en su ruta actual; 1 queda cubierto como aviso por señal inespecífica, no como diagnóstico; 6 temas se retienen sin importar. Cuatro de estos últimos tienen guías previas fuera de este PR, sin aval implícito.
- El inventario de la rama sigue siendo 19 fichas base y 8 anexos orientativos, 27 destinos. Todos permanecen `noindex` y fuera del XML, al igual que los 8 índices de categorías. Solo la portada de navegación sigue dentro del XML en esta sección. La reescritura de coriza en el blog sigue excluida. No se crea ninguna URL nueva ni se activa ninguna condición de indexación clínica.

## Reconciliación de las 19 fichas coincidentes

«Fuentes coincidentes» compara URLs del inventario y no equivale a aprobación del uso de cada fuente.

| ID original | Población del inventario | Ruta en el borrador | Fuentes coincidentes | Decisión |
| --- | --- | --- | --- | --- |
| coriza | gallinas | `/enfermedades/coriza.html` | 3/3 | Idéntico |
| micoplasma | gallinas | `/enfermedades/micoplasma.html` | 3/3 | Prevención: conservar versión de la rama |
| bronquitis | gallinas | `/enfermedades/bronquitis.html` | 3/3 | Idéntico |
| gripe-aviar | alerta | `/enfermedades/gripe-aviar.html` | 3/3 | Idéntico |
| newcastle | alerta | `/enfermedades/newcastle.html` | 4/4 | Idéntico |
| marek | gallinas | `/enfermedades/marek.html` | 3/3 | Idéntico |
| coccidiosis | cria-crecimiento | `/enfermedades/coccidiosis.html` | 3/3 | Texto de contexto: conservar versión de la rama |
| acaro-rojo | gallinas | `/enfermedades/acaro-rojo.html` | 3/3 | Idéntico |
| piojos | gallinas | `/enfermedades/piojos.html` | 3/3 | Observación: conservar versión de la rama |
| lombrices | gallinas | `/enfermedades/lombrices.html` | 3/3 | Idéntico |
| digestivas | gallinas | `/enfermedades/digestivas.html` | 3/3 | Observación: conservar versión de la rama |
| carencias | mixta | `/enfermedades/carencias.html` | 3/3 | Prevención: conservar versión de la rama |
| huevo-retenido | puesta | `/enfermedades/huevo-retenido.html` | 3/3 | Idéntico |
| prolapso | puesta | `/enfermedades/prolapso.html` | 3/3 | Consulta: conservar versión de la rama |
| pododermatitis | gallinas | `/enfermedades/pododermatitis.html` | 3/3 | Idéntico |
| sarna-patas | gallinas | `/enfermedades/sarna-patas.html` | 3/3 | Texto de contexto: conservar versión de la rama |
| pollitos | cria | `/enfermedades/pollitos.html` | 4/4 | Consulta: conservar versión de la rama |
| gumboro | cria-crecimiento | `/enfermedades/gumboro.html` | 4/4 | Consulta: conservar versión de la rama |
| salmonela-ponedoras | huevos | `/enfermedades/salmonela-ponedoras.html` | 6/6 | Idéntico |

## Decisión individual para los 10 identificadores adicionales

| ID original · población | Referencia localizada | Cobertura y decisión |
| --- | --- | --- |
| laringotraqueitis · gallinas | Manual veterinario MSD, entrada de laringotraqueítis infecciosa (HEAD 200) | `/blog/laringotraqueitis-gallinas.html` preexistente. No duplicar ni derivar una ficha clínica sin revisión real. |
| colera-aviar · gallinas | Manual veterinario MSD, entrada de cólera aviar (200) | `/blog/colera-aviar-gallinas.html` preexistente. No duplicar ni importar. |
| viruela-aviar · gallinas | Manual veterinario MSD, entrada de viruela de pollos y pavos (200) | `/blog/viruela-aviar-gallinas.html` preexistente. No es autorización para extrapolar a otras especies. |
| colibacilosis · gallinas | Manual veterinario MSD, entrada de colibacilosis en aves de producción (200) | `/blog/colibacilosis-aves.html` preexistente. No duplicar ni convertir sus indicaciones en una ficha nueva. |
| enteritis-necrotica · engorde | Manual veterinario MSD, entrada de enteritis necrótica (200) | Pendiente sin ruta clínica específica en este borrador. No completar por asociación con otras fichas digestivas. |
| coccidiosis-codorniz-japonesa · codorniz | Estudio original de campo [PMID 38232616](https://pubmed.ncbi.nlm.nih.gov/38232616/), población `Coturnix japonica` corroborada por el registro; PMC devolvió desafío 203. | No importa métodos ni cifras del estudio ni extiende `/enfermedades/coccidiosis.html` a codornices. Falta revisión profesional específica. |
| lesiones-codorniz-japonesa · codorniz | [EFSA, opinión 7992](https://doi.org/10.2903/j.efsa.2023.7992) | Equivalencia temática con `/enfermedades/bienestar-codorniz-japonesa-golpes-recinto.html`. No duplicar. |
| primera-semana-engorde · engorde inicial | [Aviagen, guía de bolsillo Ross, recepción](https://aa-na.aviagen.com/assets/Tech_Center/Ross_Broiler/Aviagen-ROSS-Broiler-PocketGuide-EN.pdf#page=15); Manual veterinario Merck, entrada de onfalitis, para separar observación de diagnóstico. | Se mejora `/enfermedades/bienestar-pollo-engorde-arranque-agua.html` con anotación a partir de observación espontánea y llamada si afecta al grupo; no se importa la ficha diagnóstica. |
| muerte-subita-engorde · engorde, crecimiento | Manual veterinario Merck, síndrome de muerte súbita en pollos de engorde, revisión de 2024; lectura web corroborada en el dominio del mismo editor ([Merck](https://www.merckvetmanual.com/poultry/sudden-death-syndrome-of-broiler-chickens/sudden-death-syndrome-of-broiler-chickens)). | `/enfermedades.html#aviso-urgente`: se conserva el aviso general. Las muertes súbitas no equivalen al síndrome ni se diagnostican por una edad. No importar. |
| ascitis-engorde · engorde, acabado | Manual veterinario Merck, síndrome ascítico (200), y [estudio original](https://pubmed.ncbi.nlm.nih.gov/18670953/). | Equivalencia temática con `/enfermedades/bienestar-pollo-engorde-sindrome-ascitico.html`. No duplicar. |

## Alcance de las referencias

49 URL distintas en el original; prueba automatizada HEAD tras redirección: 42 HTTP 200, 4 HTTP 403 (OMSA: no equivale a enlace roto), 2 sin respuesta en el tiempo límite y 1 desafío 203. Se pudo corroborar en lectura web la página española de influenza aviar de la OMSA, la guía MAPA de higiene de ponedoras, el registro PubMed del estudio de codorniz y la referencia de Merck para muerte súbita, por vías alternativas de los mismos organismos/editor. Un código de respuesta no acredita pertinencia clínica, validez territorial o permiso de indexar. La lista general de enfermedades de la OMSA no sustituye la notificación de un país ni una firma. No se reinterpretó ninguna obligación nacional ni se reprodujo el contenido descartado.

Para revisar seis temas pendientes, hace falta valoración nominativa y verificable por población y página, referencias pertinentes al alcance y revisión explícita del bloqueo. No se publicaron ni se enviaron a indexación.
