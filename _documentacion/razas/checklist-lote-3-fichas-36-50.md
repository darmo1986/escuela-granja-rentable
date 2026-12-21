# Checklist de integración: lote 3, fichas 36–50

**Estado:** rama de lote preparada para revisión; no fusionada.
**Fecha de integración/revisión editorial:** 2026-12-20.
**Alcance:** solo fichas 36–50, enlaces editoriales desde `razas.html` y sus entradas de sitemap. No modifica otros lotes, navegación global, pie, ni ramas/PR anteriores.

## Criterios comunes aplicados

- [x] Se localizaron y leyeron los quince borradores recuperados; el contenido de cada ficha procede del borrador, sin reconstruir datos.
- [x] Rutas, títulos y metadescripciones se cotejaron con las filas 79–98 de la matriz del plan del PR #843.
- [x] Fuentes visibles enlazadas, referencias numéricas internas, canonical propia, metadatos sociales, JSON-LD Article y aviso educativo con el rol de Juan.
- [x] Las páginas nuevas no incluyen tienda, afiliados, ebooks, precios, botones comerciales ni llamadas a compra.
- [x] Los enlaces editoriales se limitan al directorio y, cuando corresponde, a guías presentes en `origin/main`; no se inventan clusters nuevos ni se atribuyen impresiones de Search Console.
- [x] Las 15 URL se añaden una sola vez a `sitemap.xml` con `lastmod` 2026-12-20; el XML se valida.
- [x] Imágenes solo cuando la página original de Commons permite verificar autoría y licencia; atribución y cambios declarados junto a cada imagen. Las fichas 46–48 y 50 quedan sin imagen.
- [x] Las respuestas HTTP 429 de bytes de Wikimedia se documentan por ficha; se mantienen las imágenes cuya licencia sí quedó verificada en metadatos/página original. No se bloquea el lote por 429.

> Alcance editorial: que una fuente aparezca visible no equivale a una auditoría independiente de cada afirmación ni a certificación de toda la ficha. Se conservaron las cautelas y los límites expresos del borrador.

## Revisión individual

| Ficha | Archivo | Imagen / derechos / HTTP |
|---:|---|---|
| 36 | `janze.html` | Usada: Trizek; Coq de Janzé-5.jpg; CC BY-SA 4.0; <a href="https://commons.wikimedia.org/wiki/File:Coq_de_Janz%C3%A9-5.jpg">página original de Commons</a>. HTTP original: 429. |
| 37 | `barbuda-de-uccle.html` | Usada: Abrahami; Poule Barbue d’Uccle.jpg; CC BY-SA 4.0; <a href="https://commons.wikimedia.org/wiki/File:Poule_Barbue_d%27Uccle.jpg">página original de Commons</a>. HTTP original: 429. |
| 38 | `sulmtaler.html` | Usada: Krapfengut; Sulmtaler.png; CC BY-SA 3.0 Alemania; <a href="https://commons.wikimedia.org/wiki/File:Sulmtaler.png">página original de Commons</a>. HTTP original: 429. |
| 39 | `dong-tao.html` | Usada: Computer0001; Pouletdong.jpg; CC BY-SA 4.0; <a href="https://commons.wikimedia.org/wiki/File:Pouletdong.jpg">página original de Commons</a>. HTTP original: 200. |
| 40 | `khaki-campbell.html` | Usada: Partonez; Khaki Campbell Duck.jpg; CC BY-SA 4.0; <a href="https://commons.wikimedia.org/wiki/File:Khaki_Campbell_Duck.jpg">página original de Commons</a>. HTTP original: 200. |
| 41 | `corredor-indio.html` | Usada: Alan Rockefeller; Indian_runner_ducks.JPG; CC BY-SA 4.0; <a href="https://commons.wikimedia.org/wiki/File:Indian_runner_ducks.JPG">página original de Commons</a>. HTTP original: 200. El JPG adjunto en el ZIP (1280×1038; SHA-1 cfc3aced09ccdd2b17af3d1fed586ab329d9519c) no coincide byte a byte con el original de Commons (1868×1515; SHA-1 e5af181d11504c416caf603b313f5482ddaff0e2); por prudencia no se reutiliza el adjunto: la ficha enlaza el archivo original verificado. |
| 42 | `pato-pekin.html` | Usada: Katie Chodil; recorte y giro acreditados a Iridescent; Pekin Ducks cropped.jpg; CC BY 2.0; <a href="https://commons.wikimedia.org/wiki/File:Pekin_Ducks_cropped.jpg">página original de Commons</a>. HTTP original: 200. |
| 43 | `pato-moscovita.html` | Usada: Gerard Hogervorst (Gmhogervorst); MuscovyDuck.jpg; CC BY-SA 3.0; <a href="https://commons.wikimedia.org/wiki/File:MuscovyDuck.jpg">página original de Commons</a>. HTTP original: 200. El JPG adjunto en el ZIP coincide exactamente (SHA-1 1faa13ac9f2620b21a8c54bd14b0d700178fef9b) con el archivo original de Commons; en el HTML se enlaza la URL original. |
| 44 | `rouen.html` | Usada: valtercirillo; Rouen duck.jpg; CC0 1.0; <a href="https://commons.wikimedia.org/wiki/File:Rouen_duck.jpg">página original de Commons</a>. HTTP original: 429. |
| 45 | `cayuga.html` | Usada: Gzen92; Canard (Cayuga duck).jpg; CC BY-SA 4.0; <a href="https://commons.wikimedia.org/wiki/File:Canard_%28Cayuga_duck%29.jpg">página original de Commons</a>. HTTP original: 429. |
| 46 | `euskal-antzara.html` | Sin imagen: la fuente del borrador no concede derechos de reutilización verificables para una fotografía inequívoca; no se incorpora. |
| 47 | `oca-empordanesa.html` | Sin imagen: la fuente del borrador no concede derechos de reutilización verificables para una fotografía inequívoca; no se incorpora. |
| 48 | `pavo-oscense.html` | Sin imagen: la fuente del borrador no concede derechos de reutilización verificables para una fotografía inequívoca; no se incorpora. |
| 49 | `pavo-mallorquin.html` | Usada: Andreu Adrover; Indiot mallorquí.JPG; CC BY-SA 3.0; <a href="https://commons.wikimedia.org/wiki/File:Indiot_mallorqu%C3%AD.JPG">página original de Commons</a>. HTTP original: 429. La consulta a la API de Commons respondió HTTP 429 una vez; la página original del archivo se obtuvo correctamente y confirma autoría y licencia. La comprobación directa de los bytes también respondió HTTP 429 desde este entorno. |
| 50 | `gall-d-indies-menorqui.html` | Sin imagen: la fuente del borrador no concede derechos de reutilización verificables para una fotografía inequívoca; no se incorpora. |

## Cautelas y excluidos

- **Ficha 41:** el JPG adjunto del ZIP no coincide byte a byte con el original de Commons; se descarta el adjunto y se enlaza directamente la copia original verificada. No se afirma que sean el mismo archivo.
- **Ficha 43:** el adjunto sí coincide exactamente con el original de Commons (SHA-1 documentado en la fila individual); la página de Commons confirma autoría de Gerard Hogervorst y CC BY-SA 3.0, además de GFDL 1.2 o posterior.
- **Ficha 49:** la API de Commons y los bytes devolvieron HTTP 429 durante una comprobación; la página original del archivo sí se obtuvo y confirma a Andreu Adrover y CC BY-SA 3.0. Se conserva la imagen original con su enlace y atribución; el 429 no bloqueó el tramo.
- **Fichas 1–5:** fuera del lote y pendientes de integración final, según instrucción; no se reconstruyen ni se modifican.
- **Ficha 8:** sigue excluida por la duda Cántabra/Pedresa; no se crea ni se enlaza aquí.

## Comprobaciones previas a revisión/fusión

- [x] Título, descripción, canonical, robots y JSON-LD revisados por página contra la matriz.
- [x] Fuentes visibles, atribución/licencia de fotos verificadas y notas de 429 registradas.
- [x] Enlaces internos y el bloque editorial se contrastan con las rutas existentes en `origin/main`.
- [x] Sitemap con 15 URL únicas y fechas correctas; validar XML y detectar duplicados.
- [x] `git diff --check` y revisión de alcance sin cambios fuera de fichas 36–50, directorio, sitemap y este checklist.
- [ ] Revisión y fusión por jefe maestro. No fusionar ni publicar desde esta tarea.
