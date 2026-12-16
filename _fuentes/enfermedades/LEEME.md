# Enfermedades de gallinas y pollos

Revisión documental del 16 de diciembre de 2026. Borrador para el jefe maestro. Juan es creador educativo de avicultura. No es veterinario ni avicultor en activo. El cotejo de fuentes por IA no constituye revisión clínica. No hay un veterinario firmante.

## Reconstrucción

Editar `articulos.json` y el constructor, evitando cambios manuales en los HTML generados. Desde la raíz de la rama y en una copia de trabajo limpia, ejecutar lo siguiente.

```sh
node blog/pruebas/validar_salud.js
node _fuentes/enfermedades/construir.js
python3 blog/generar.py
python3 blog/pruebas/comprobar_enfermedades.py
```

El constructor toma la navegación de calculadora.html. Produce la portada, ocho índices y diecinueve fichas. Sincroniza solo las rutas de salud del XML. Volver a ejecutar los dos generadores y comprobar que la segunda ejecución deja los mismos HTML de salud y el mismo XML. Si el responsable del sitemap ha actualizado su rama, partir de esa versión y repetir en ella. Conservar su trabajo fuera de enfermedades. El XML del repositorio y el que se obtiene después de generar el blog pueden diferir. Ver también el inventario de esta revisión.

## Lectura del inventario

- A identifica la ficha principal. C identifica una ficha principal que resuelve una necesidad distinta de una guía del blog. Ambas tienen canonical propio, pueden entrar en el XML de esta propuesta y figuran como `publicada` en los datos del generador. El estado describe el HTML de la rama. Solo el responsable editorial aprueba la publicación.
- B conserva la lectura íntegra para contrastarla con un artículo previo. Lleva aviso de revisión y `noindex,follow`, sin marcado de artículo, sin alta en el XML ni enlaces desde el blog. Antes de promoverla, auditar las dos versiones, resolver solapamientos, conservar enlaces históricos y aprobar cualquier redirección. Las categorías siguen fuera del XML mientras sean listas breves.
- La portada conserva un aviso estático antes del buscador. Los catorce signos tienen varias posibilidades y una nota que indica qué puede faltar. La alerta, cuando corresponde, antecede a los resultados. El orden de las fichas no estima probabilidades. El usuario puede leer los índices y el aviso aunque falle el JavaScript.
- `nivelOficial` separa la alarma inmediata, la lista internacional cuya aplicación se verifica en cada país y los casos sin mención específica en la lista consultada. Un brote o mortalidad súbita exige priorizar el aviso en cualquier especie. Una lista internacional no acredita por sí sola el procedimiento nacional.
- Se identifica la población cubierta en cada tarjeta y ficha. La orientación para codorniz japonesa separa destinos y no incorpora fichas clínicas de gallinas. Falta cobertura propia para esa especie y por fase de engorde. Patos y pavos quedan para otra revisión. Las imágenes de lesiones requerirán una fotografía real con autorización, especie, contexto y crédito.

## Control editorial

Cada entrada lleva alcance, urgencia, riesgo para personas, fuentes y fecha, orientación sobre prevención y aviso, y una nota editorial con la próxima revisión. Solo usar fecha de publicación documentada. Cada fuente identifica qué respalda y el día en que se consultó. Revisar también el documento o capítulo referido y su alcance geográfico.

El validador protege las fichas, las tarjetas y los signos frente a omisiones y expresiones de riesgo. No autoriza a dar pautas veterinarias. No incorporar dosis, productos, vías, calendarios, tiempos de retirada, cirugía ni promesas de curación. Los cuidados de apoyo no se admiten en las fichas de aviso inmediato. El material académico y la revisión profesional son tareas separadas.

Cada ficha cuenta con, al menos, dos referencias específicas tras el segundo cotejo de las nueve que solo tenían una. El alcance de las nueve incorporaciones se limita a signos o aspectos observables en la población descrita. La fuente común sobre la lista de la OMSA se contabiliza aparte. No presentar el conjunto como un catálogo exhaustivo. Quedan fuera, entre otras, laringotraqueítis, cólera aviar, viruela y colibacilosis.

En esta revisión se pudieron consultar los directorios de España y Colombia. Se omitieron las vías propuestas de México y Perú al no poder verificarlas. Para ponedoras se usa el dictamen de la EFSA 7789, ya que el resumen divulgativo no se pudo abrir de forma constante. La foto de coriza en el blog identifica a una gallina y lleva crédito a Confidence24 y licencia CC BY-SA 4.0. No representa signos clínicos.

## Bloqueo de indexación clínica del 16 de diciembre

Las decisiones A, B y C anteriores clasifican la navegación editorial. No son permisos de publicación ni evidencias de revisión clínica. Las 19 fichas base y los 8 anexos orientativos permanecen sin indexar y fuera del sitemap, al igual que los 8 índices de categorías. Solo se conserva en el XML la portada de navegación dentro de esta sección. El generador rechaza intentos de activar el indicador clínico, incluso cuando viene acompañado de un nombre o de un supuesto visto bueno dentro de los datos. El desbloqueo requiere una revisión externa nominativa y verificable por ficha y un cambio auditado en el código. No se inventan nombres.

La guía reescrita de coriza en el blog conserva URL, fuente y HTML, con `noindex` en la fuente y el aviso en pantalla. El resto de guías preexistentes del blog queda como en la base de este borrador; no implica que se hayan revisado ni que deban seguir indexándose en una auditoría posterior. Las bajas en el XML se limitan a rutas clínicas previstas; al integrar, ejecutar y comparar el XML sin restaurar esas entradas.

No se encontró el paquete original de 29 fichas. Las 19 fichas base más 8 anexos suman 27 páginas orientativas de este lote; eso no sustituye el paquete original ni acredita que fueran las fichas pedidas.
