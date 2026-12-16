> Histórico. El [acta de umbrales](umbrales-20261216.md) contiene el cotejo actual. Las cuatro guías permanecen en borrador con noindex.

# Cotejo de los originales 7 a 10 del paquete de Juan · 16 de diciembre de 2026

Segunda revisión editorial sobre la cabeza `ded6cdac16d8e5de21e921d2ce486a07dc4209d8` de #655. Complementa las dos notas anteriores. El pilar y las tres guías ya existían. Se han contrastado con el listado del bloque 02 y los originales del bloque 03, incluidos los cálculos y el plano.

- ZIP recibido, SHA-256 `2791f591671114f8b57e6ae5c27f75a874e5d9f001c44658ecf01b3a2cb21806`.
- El SVG del paquete y el del PR coinciden byte a byte, SHA-256 `b07b16248d04c622c000cde076176f95046be1bdcd8ea9eaf200bdbe9a9864fa`. Se conserva, con enlace para ampliarlo. La tabla mantiene el redondeo por exceso de 20.000 ÷ 9 a 2.222,23 m².
- La ruta de engorde sigue siendo `granja-avicola-escalas/pollos-engorde.html`. El nombre provisional del paquete no genera una segunda página.
- El pilar compara jornadas y partidas de obra. Sus tiempos son ficticios. Los tamaños de las cuatro guías son casos editoriales. Las referencias legales se circunscriben a España y su marco europeo. Las preguntas por canal sirven para consultar a la autoridad. No se resuelven trámites de carne o de codorniz a partir de normas del huevo de gallina.

## Documentos y alcance del cotejo

| Texto consultado | Comprobación concreta |
| --- | --- |
| [BOE · RD 3/2002](https://www.boe.es/buscar/act.php?id=BOE-A-2002-831#aniv) y [Directiva 1999/74/CE](https://eur-lex.europa.eu/eli/dir/1999/74/2019-12-14/eng/pdf#page=1) | Arts. 1–2 y anexo IV del real decreto, art. 4 de la directiva. Superficie utilizable en sistemas alternativos, varios niveles, nidos, posaderos, yacija, comederos y bebederos. Para 5.000 ponedoras con salida, 10 m de apertura equivalen a 25 trampillas si todas miden 0,40 m de ancho útil. También cuentan la altura, la distribución y el acceso. |
| [Reglamento Delegado (UE) 2023/2465](https://eur-lex.europa.eu/eli/reg_del/2023/2465/2024-10-14/spa/pdf#page=15) | Anexo II.1 del consolidado de 14/10/2024. Variante campera sin rotación. Radio ordinario de 150 m desde la salida más cercana. El de hasta 350 m requiere refugios suficientes, bien distribuidos y al menos cuatro por hectárea. |
| [BOE · RD 637/2021](https://www.boe.es/eli/es/rd/2021/07/27/637/con) | Arts. 1–3, 6–9, 12, 17 y 18 y anexos I y X. Las UGM se calculan sobre la capacidad máxima por especie y actividad. 500, 5.000 y 20.000 plazas de puesta de gallina representan 2,50, 25 y 100 UGM. El art. 12 remite al anexo IX para emisiones y no se extrapola a codorniz. El libro incluye recogida diaria por manada en puesta. La situación local y los requisitos adicionales quedan para técnico y autoridad. |
| [BOE · RD 348/2000](https://www.boe.es/eli/es/rd/2000/03/10/348/con) y [RD 692/2010](https://www.boe.es/eli/es/rd/2010/05/20/692/con) | Anexo I, puntos 5 y 7 del primero. En el segundo, arts. 2, 3 y 5 y anexos I, II y V. Se distinguen el régimen general, la autorización adicional y el aviso anticipado, que por sí solo no autoriza el aumento. Se mantienen los m² de engorde redondeados al entero superior. |
| [Aviagen · Ross 2025, manual de engorde](https://lir.aviagen.com/assets/Tech_Center/BB_Foreign_Language_Docs/Spanish_TechDocs/Aviagen-ROSS-Broiler-Handbook-ES.pdf#page=5) | Secciones 2, 5 y 6. Hoja propia de seguimiento por fases. El caso de 1.500 kg de pienso es ficticio. La relación 1,6–1,8 L/kg a 21 °C de la sección 5, pp. 56–57, solo ilustra ese caso. No dimensiona la instalación ni limita el acceso a agua. |
| [EFSA · Engorde 7788](https://www.efsa.europa.eu/en/efsajournal/pub/7788) y [codorniz japonesa 7992](https://www.efsa.europa.eu/en/efsajournal/pub/7992) | Sección 4.2.1.1 en engorde y 3.8.1 a 3.8.5 en codorniz. Se mantienen supuestos e incertidumbre. Para 20 recintos de 25 codornices cada uno, el mínimo de referencia del baño de polvo por recinto da 2,31 m² en total. El ejercicio de reparto no fija tamaños de grupo. |

Se han abierto los documentos y consultado los apartados pertinentes. Se trata de un cotejo documental, pendiente de auditoría editorial y validación técnica y jurídica. El servicio de consulta abrió los PDF oficiales de EUR-Lex y Aviagen desde los resultados de búsqueda. En una segunda comprobación directa, EUR-Lex pidió JavaScript y la herramienta no consiguió reabrir el PDF de Aviagen. Antes de publicar, comprobar de nuevo en navegador la disponibilidad directa y vigencia de esas fuentes.

## Integración y pruebas

- `python3 blog/pruebas/comprobar_escalas.py -v` y `python3 blog/pruebas/comprobar_pilar_ponedoras.py -v` comprueban los ejemplos numéricos, la navegación y el SVG.
- La portada enlaza a `/material-profesional/alimentacion-automatica.html` de #653 y `/material-profesional/maquinaria-de-nave.html` de #660. Confirmar ambos destinos en la compilación conjunta antes de integrar. Conservar los cuatro documentos juntos. Las guías de especie enlazan de vuelta a Escalas.
- Los cuatro documentos conservan `noindex,follow` mientras son borradores. El parche no edita Guías, el generador ni el sitemap. Cuando se autorice publicar, coordinar la retirada de esa directiva y la actualización de las pruebas de aislamiento, una tarjeta de acceso y una sola vía de inclusión de cada URL en el sitemap con el responsable de la integración. Mientras tanto, no anunciar las URL ni solicitar su indexación.
