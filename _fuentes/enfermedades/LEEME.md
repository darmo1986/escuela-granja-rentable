# Salud de gallinas, pollos de engorde y codornices japonesas

Borrador del 16 de diciembre de 2026 para revisión de jefe maestro. Juan es creador educativo de avicultura. El cotejo documental no es revisión clínica. No hay un veterinario firmante.

## Reconstrucción

Editar `articulos.json` y `bienestar.json`. La navegación y la versión de la hoja de estilo se leen de `calculadora.html`. Desde la raíz de la rama, en una copia de trabajo, ejecutar lo siguiente.

```sh
node blog/pruebas/validar_salud.js
node _fuentes/enfermedades/construir.js
python3 blog/generar.py
node blog/pruebas/validar_salud.js --html
python3 blog/pruebas/comprobar_enfermedades.py
```

Repetir la generación en la copia y comparar tanto HTML como sitemap. Al conciliar ramas, usar el XML más reciente de jefe maestro, ejecutar el constructor y comparar las rutas y las fechas del resto del sitio. El constructor de salud solo retira sus destinos bloqueados. El generador del blog puede actualizar por su cuenta artículos, portada y fechas.

## Alcance

- La portada, las 29 fichas y los 10 índices activos suman 40 páginas. Se conservan ocho anexos de bienestar en sus rutas previas. En las 48 páginas se exige `noindex,follow`, canonical propio y exclusión del XML. La ruta histórica de coriza en el blog conserva también su bloqueo independiente. La redirección de `enfermedades/index.html` es anterior y queda aparte.
- La portada tiene un aviso urgente estático antes del buscador. Las 27 fichas de gallinas y pollos alimentan las búsquedas. Los 14 signos tienen varias posibilidades y una nota. El orden no estima probabilidades. Las dos fichas de codorniz japonesa aparecen aparte. Los índices, la orientación y las vías de aviso siguen siendo accesibles sin JavaScript.
- Poner y producir carne requieren lecturas distintas. En pollo de engorde se distinguen la llegada y primera semana, el crecimiento y la fase final. En codorniz japonesa se separan observaciones de puesta, carne y reproducción. No se trasladan datos del colín a la codorniz japonesa ni cifras de gallinas a otras especies. Patos y pavos esperan su propia revisión.
- El campo `nivelOficial` distingue avisos inmediatos y menciones de la lista internacional consultada. El capítulo de la OMSA citado en los datos es la edición 2024. No acredita vigencia normativa ni obligaciones en un país. La sospecha urgente tiene prioridad sobre cualquier formulario o búsqueda. Se diferencian el directorio autonómico español y los canales generales del ICA de las referencias específicas de influenza aviar de Argentina, Chile, Colombia y Perú. Se comprobó el contenido de esas páginas el 16 de diciembre de 2026. Para Perú se usa la comunicación directa de SENASA que recoge la vía de aviso para productores. La página anterior de campaña no se pudo abrir en el nuevo cotejo. No se hicieron llamadas ni se enviaron avisos. México queda fuera de esta lista porque la página de reporte de SENASICA respondió HTTP 403 desde el navegador de revisión.
- La prevención general se apoya en el cartel en español de la OMSA, en los apartados de acceso y protección de agua y pienso. Para ponedoras se enlaza la página 2 del resumen de EFSA de 2023 sobre plumaje y heridas, accesible en PDF. La plantilla de observación y seguimiento es un recurso editorial propio, sin formularios ni almacenamiento. No acredita requisitos oficiales ni evaluación clínica.
- Para reproducir la prueba sin JavaScript, abrir la portada, acceder a las diez categorías y seguir el enlace al parte desde una ficha y desde un anexo. Elegir el enlace que termina en #hoja-recinto y abrir la vista previa de impresión. En navegadores compatibles con el selector CSS :has() se aísla la hoja. Sin esa función se puede copiar el texto en un cuaderno. Comprobar también la impresión fuera de esa ancla para no ocultar el resto de la portada.

## Límites de la revisión educativa

En seis fichas se conservan las claves internas `cuidadosDeApoyo` y `cuidados-de-apoyo` para el filtro. Su rótulo visible es «Registro del entorno». Solo se recoge lo observado, sin indicaciones de manejo del ave enferma. La sección de prevención se refiere a la rutina del alojamiento fuera de una alarma. Las fichas y la guía de coriza del blog continúan pendientes de revisión veterinaria. No se han vuelto a verificar una por una las fuentes externas al revisar esta redacción.

## Controles antes de considerar una publicación

Las letras A, B y C y el valor técnico `publicada` se conservan para respetar la navegación histórica del generador. Ningún estado habilita la indexación. Las diez altas son B en borrador. Comparar primero cada ficha con cualquier artículo previo del blog, documentar la intención de lectura y resolver posibles solapamientos sin romper enlaces.

`indexacionClinica` e `indexacionVerificada` han de ser booleanos falsos. Si faltan o se cambian, la construcción se detiene antes de escribir. El HTML se genera sin marcado de artículo o colección y sin indexación. Una firma incluida en los datos no levanta el bloqueo. Se exige revisión profesional real, identificada y verificable por ficha, resolución de observaciones, aprobación de jefe maestro y cambio de código auditado aparte.

Los controles revisan alcance, grupos de edad, avisos, títulos, fuentes, registro, límites de texto y algunas expresiones de riesgo. No garantizan seguridad clínica. No incorporar instrucciones de diagnóstico, toma de muestras, medicación, dosis, vías, calendarios, retiros, procedimientos clínicos ni promesas de recuperación. No usar fotos de lesiones sin derechos, crédito y contexto de especie verificados. El material académico se gestiona por separado.
