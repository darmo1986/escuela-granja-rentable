# Inventario del sitemap público y discrepancias de `lastmod`

**Corte de verificación:** 2026-12-28 03:40 UTC.
**Base Git:** `origin/main` = `eae7db1d32a52c2f5a6ad16cbea26e455ce34f7b`.
**Alcance:** diagnóstico solamente. El sitemap y el contenido del sitio no se modifican.

Este corte amplía el dato de 152 URLs adicionales del Bloque 4 y añade la matriz por URL y la revisión de `lastmod` [3] [4]. También indica qué parte de las páginas públicas sin fuente identificadas en #1153 sigue sin reproducirse desde `main` [5].

## Resultado actual

El sitemap público respondió HTTP 200 y lista 456 URLs; el sitemap de `origin/main` contiene 303 [1] [2]. Todas las URLs de `main` están en el sitemap público; hay **153 adicionales**, una más que el corte anterior de 152 [3]. No hay URL de `main` ausente del sitemap público.

Las 153 URLs adicionales comprobadas respondieron HTTP 200 sin redirección [1]. Una tiene archivo en `main`, aunque no figura en su sitemap; otra aparece como archivo de una PR abierta; las 151 restantes no tienen fuente reproducible localizada en `main` ni entre las PR abiertas consultadas. El estado HTTP no permite decidir si esas 151 proceden de un despliegue antiguo o de otro artefacto. Su procedencia queda **sin identificar**.

La URL adicional con archivo en `main` es `/blog/cuantas-gallinas-necesito-vivir-huevos.html`; falta incluirla o justificar su exclusión en `sitemap.xml` de `main` [2]. La URL con fuente en una PR abierta es `/blog/gallinas-de-guinea-pintadas.html`, archivo propuesto por #1099; mientras esa PR siga abierta, la página pública no se reproduce desde `main` [6].

## URLs adicionales, una por una

El estado HTTP, destino final, `lastmod` público y fuente rastreable de cada URL se muestran al corte indicado [1] [2].

| URL pública | HTTP / destino final | `lastmod` público | Fuente comprobada |
|---|---|---|---|
| <https://granjarentable.com/blog/avestruces-alimentacion-por-fases-proteina-fibra-calcio.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-carne-piel-plumas-salidas-comerciales.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-cercados-altura-materiales-seguridad.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-clima-lluvia-barro-frio-refugios.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-conservacion-higiene-huevos-fertiles.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-cria-polluelos-primeros-90-dias.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-deformidades-patas-rotacion-tibiotarsal.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-enfermedades-infecciosas-polluelos-diarreas-onfalitis.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-espacio-por-etapa-criadora-engorde-reproductores.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-forraje-alfalfa-grit-errores-racion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-impactacion-gastrica-causas-prevencion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-incubacion-42-dias-temperatura-humedad-perdida-peso.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-inversion-inicial-costes-margen-real.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-limpieza-desinfeccion-objetos-extranos.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-manejo-fisico-seguro-capucha-corral.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-newcastle-gripe-aviar-protocolo-alerta.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-parasitos-internos-libyostrongylus-rotacion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-reproduccion-trios-celo-temporada-puesta.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/avestruces-requisitos-legales-registro-matadero-transporte.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/calendario-vacunacion-avicola-engorde-ponedoras-codornices.html> | 200; sin redirección | 2026-12-22 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-10-errores-principiantes-primer-lote.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-coccidiosis-enteritis-ulcerativa-prevencion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-codorniz-japonesa-vs-gallinas-ponedoras-comparativa.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-costes-reales-margen-huevos-estuche.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-enfermedades-respiratorias-coriza-amoniaco.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-engorde-carne-ciclo-6-semanas-sacrificio.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-fotoperiodo-iluminacion-14-16-horas-puesta.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-huevos-cascara-blanda-calcio-vitamina-d.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-incubacion-17-dias-temperatura-humedad-volteo.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-jaulas-bateria-vs-aviario-suelo-espacio.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-muda-estacional-envejecimiento-renovacion-lote.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-newcastle-gripe-aviar-protocolo-alerta.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-parasitos-externos-acaros-piojos-higiene.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-razas-lineas-ponedoras-carne-jumbo.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-reproduccion-proporcion-machos-huevos-fertiles.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-requisitos-legales-venta-huevos-envasado.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-sexaje-diferenciar-macho-hembra-plumaje-espuma.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-splay-leg-patas-abiertas-polluelos-arranque.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/codornices-vacio-sanitario-desinfeccion-jaulas-bandejas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-10-errores-principiantes-granja-conejos.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-agua-bebederos-chupete-higiene-tuberias.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-alimentacion-pienso-heno-fibra-agua-etapas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-coccidiosis-enteropatias-diarrea-prevencion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-costes-reales-margen-granja-cunicultura.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-destete-gazapos-30-35-dias-estres-digestivo.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-enfermedad-hemorragica-rhdv-mixomatosis-bioseguridad.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-engorde-cebo-conversion-peso-sacrificio.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-estres-calor-verano-ventilacion-enfriamiento.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-jaula-vs-suelo-parque-bienestar-comparativa.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-jaulas-conejeras-medidas-suelo-reposapatas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-limpieza-fosas-amoniaco-vacio-sanitario-nave.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-parto-nidal-cuidados-gazapos-primera-semana.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-pasteurelosis-respiratoria-rinitis-ventilacion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-razas-carne-neozelandes-californiano-hibridos.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-reproduccion-monta-gestacion-31-dias-palpacion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-requisitos-legales-registro-matadero-venta-carne.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-sarna-auricular-pododermatitis-tina-higiene.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/conejos-sexaje-identificacion-tatuaje-registro-madres.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/criar-gallinas-ponedoras-primer-huevo.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/cuantas-gallinas-necesito-vivir-huevos.html> | 200; sin redirección | 2026-12-21 | Archivo en main (fuera del sitemap de main): blog/cuantas-gallinas-necesito-vivir-huevos.html |
| <https://granjarentable.com/blog/cuanto-cuesta-montar-granja-gallinas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gallina-clueca-quitar-cluequez.html> | 200; sin redirección | 2026-12-17 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gallinas-de-guinea-pintadas.html> | 200; sin redirección | 2026-12-26 | Archivo en PR abierta (sin integrar): #1099 blog/gallinas-de-guinea-pintadas.html |
| <https://granjarentable.com/blog/gallinero-casero-medidas-plano-errores.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-10-errores-principiantes-primer-lote.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-agua-bebederos-estanques-higiene-sin-barro.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-alimentacion-pastoreo-hierba-pienso-por-etapas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-arranque-ansarones-primera-semana-temperatura-agua.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-botulismo-aspergilosis-pododermatitis-prevencion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-clima-frio-calor-sombra-proteccion-invierno.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-costes-reales-margen-carne-huevos-estacionales.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-deficiencia-niacina-ala-de-angel-prevencion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-enfermedad-derzsy-parvovirus-ansarones-bioseguridad.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-engorde-carne-desplumado-semana-optima-sacrificio.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-espacio-pradera-refugio-cercados-depredadores.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-gripe-aviar-newcastle-aves-silvestres-alerta.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-guardianes-desbroce-herbicida-natural-limites.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-incubacion-30-dias-temperatura-humedad-enfriamiento.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-limpieza-cama-ventilacion-vacio-sanitario.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-parasitos-internos-amidostomum-rotacion-pastos.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-razas-toulouse-embden-chino-romano-comparativa.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-reproduccion-proporcion-machos-temporada-nidales.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/gansos-vs-patos-comparativa-pastoreo-carne-manejo.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/guia-completa-codornices-rentabilidad-negocio.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/guia-completa-cria-avestruces.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/guia-completa-cria-conejos-cunicultura.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/guia-completa-cria-gansos-ocas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/guia-completa-cria-patos.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/guia-completa-cria-pavos.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/incubadora-casera-como-hacerla-y-que-funcione.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-15.html> | 200; sin redirección | 2026-12-25 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-16.html> | 200; sin redirección | 2026-12-26 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-17.html> | 200; sin redirección | 2026-11-13 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-18.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-19.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-20.html> | 200; sin redirección | 2026-12-19 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-21.html> | 200; sin redirección | 2026-12-19 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-22.html> | 200; sin redirección | 2026-12-19 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-23.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-24.html> | 200; sin redirección | 2026-12-17 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pagina-25.html> | 200; sin redirección | 2026-12-22 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-agua-bebederos-sin-encharcar-rejilla-drenaje.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-alimentacion-por-fases-niacina-pellet.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-arranque-criadora-temperatura-primeras-semanas.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-botulismo-aguas-estancadas-prevencion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-costes-margen-engorde-carne-desplumado.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-costes-margen-venta-huevos-pato.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-deficiencia-niacina-patitos-prevencion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-enteritis-viral-peste-pato-bioseguridad.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-errores-comunes-agua-pienso-cama.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-espacio-refugio-cercados-depredadores.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-forrajeo-huerta-estanques-sistemas-integrados.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-gripe-aviar-aves-silvestres-bioseguridad.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-incubacion-28-dias-vs-35-dias-muscovy.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-limpieza-cama-ventilacion-control-humedad.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-pododermatitis-bumblefoot-ala-de-angel.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-razas-carne-pekin-vs-muscovy-criollo.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-razas-ponedoras-khaki-campbell-corredor-indio.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-reproduccion-proporcion-machos-huevos-fertiles.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/patos-vs-gallinas-ponedoras-comparativa-real.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-alimentacion-por-fases-proteina-aminoacidos.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-arranque-primera-semana-temperatura-agua.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-cama-viruta-humedad-pododermatitis.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-coccidiosis-sintomas-cama-prevencion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-comederos-bebederos-altura-desperdicio.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-costes-reales-margen-lote-navidad.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-enfermedades-respiratorias-sinusitis-aspergilosis.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-errores-principiantes-primer-lote.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-espacio-por-ave-nave-parque-cercado.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-estres-calor-verano-ventilacion-agua.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-forraje-pasto-grit-alimentacion-mixta.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-hibridos-pecho-ancho-vs-razas-patrimoniales.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-histomoniasis-cabeza-negra-prevencion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-incubacion-28-dias-temperatura-humedad.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-limpieza-vacio-sanitario-desinfeccion-nave.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-peso-semanal-conversion-cuando-sacrificar.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-picaje-canibalismo-causas-prevencion.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-problemas-patas-splay-leg-cojeras.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pavos-reproduccion-natural-proporcion-machos-nidales.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pienso-casero-gallinas-ponedoras.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/pollo-engorde-semana-a-semana-peso-consumo-conversion.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/puedo-vender-huevos-gallinas-requisitos-paises.html> | 200; sin redirección | 2026-12-22 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/que-tiene-mi-gallina-guia-sintomas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/blog/ventilacion-amoniaco-gallinero.html> | 200; sin redirección | 2026-12-17 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/america-328-millones-aves-noviembre.html> | 200; sin redirección | 2026-12-27 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/ayudas-salmonela-andalucia.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/gripe-aviar-nuevas-zonas.html> | 200; sin redirección | 2026-12-21 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/gripe-aviar-santona.html> | 200; sin redirección | 2026-12-23 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/huevo-colombia-carton-barato.html> | 200; sin redirección | 2026-12-22 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/huevo-mexico-navidad.html> | 200; sin redirección | 2026-12-20 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/los-angeles-gripe-aviar-mercados.html> | 200; sin redirección | 2026-12-26 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/pollitas-record-minimo.html> | 200; sin redirección | 2026-12-24 | Sin fuente reproducible localizada en main ni en PR abierta consultada |
| <https://granjarentable.com/noticias/yucatan-fin-cuarentena-gripe-aviar.html> | 200; sin redirección | 2026-12-25 | Sin fuente reproducible localizada en main ni en PR abierta consultada |

## Discrepancias de `lastmod` en URLs comunes

Las 303 URLs comunes se compararon por `loc` exacto [1] [2]. 109 tienen valores distintos y 194 coinciden. De las 109 discrepancias, 102 son pares de fechas distintas; en 7 falta el campo en uno de los dos sitemaps. El público omite `lastmod` en 6 URLs y `main` lo omite en 7. Seis URLs no lo tienen en ninguno. La séptima es `/noticias/`, donde `main` lo omite y el público informa `2026-12-27`. La tabla recoge las 109 entradas discrepantes; los valores por sí solos no permiten decidir cuál fecha es correcta.

| URL | `lastmod` en `main` | `lastmod` público |
|---|---|---|
| <https://granjarentable.com/blog/> | 2026-12-16 | 2026-12-26 |
| <https://granjarentable.com/blog/acaros-piojos-cama-humeda.html> | 2026-10-05 | 2026-12-17 |
| <https://granjarentable.com/blog/agua-gallinas-ponedoras-bebederos.html> | 2026-11-09 | 2026-12-17 |
| <https://granjarentable.com/blog/agua-gallinas-ponedoras.html> | 2026-10-13 | 2026-12-17 |
| <https://granjarentable.com/blog/ajo-cebolla-gallinas-limites.html> | 2026-12-09 | 2026-12-17 |
| <https://granjarentable.com/blog/alimentacion-aves-edades-mezcladas.html> | 2026-11-07 | 2026-12-17 |
| <https://granjarentable.com/blog/alimentacion-gallinas-ponedoras.html> | 2026-12-03 | 2026-12-17 |
| <https://granjarentable.com/blog/alimentacion-gallinas-por-etapas.html> | 2026-11-09 | 2026-12-17 |
| <https://granjarentable.com/blog/alimentacion-gallos-adultos.html> | 2026-11-07 | 2026-12-17 |
| <https://granjarentable.com/blog/alimentacion-pollos-engorde-fases.html> | 2026-11-07 | 2026-12-17 |
| <https://granjarentable.com/blog/alimentacion.html> | 2026-12-16 | 2026-12-21 |
| <https://granjarentable.com/blog/alimento-casero-vs-balanceado.html> | 2026-10-06 | 2026-12-17 |
| <https://granjarentable.com/blog/almacenar-pienso-gallinas.html> | 2026-11-13 | 2026-12-18 |
| <https://granjarentable.com/blog/azolla-aves.html> | 2026-12-06 | 2026-12-17 |
| <https://granjarentable.com/blog/bioseguridad-10-puntos-granja.html> | 2026-10-10 | 2026-12-17 |
| <https://granjarentable.com/blog/botiquin-gallinero-que-tener.html> | 2026-12-03 | 2026-12-24 |
| <https://granjarentable.com/blog/brinsea-ecoglow-600-placa-calor-pollitos.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/buche-agrio-impactado-revisarlo.html> | 2026-12-14 | 2026-12-24 |
| <https://granjarentable.com/blog/calcio-grit-gallinas-diferencias.html> | 2026-11-07 | 2026-12-17 |
| <https://granjarentable.com/blog/calendario-vacunacion-gallinas.html> | 2026-11-01 | 2026-12-17 |
| <https://granjarentable.com/blog/calor-tropical-amoniaco-gallinero.html> | 2026-10-08 | 2026-12-17 |
| <https://granjarentable.com/blog/cascara-huevos-blandos-rotos.html> | 2026-10-07 | 2026-12-22 |
| <https://granjarentable.com/blog/coccidiosis-pollitos.html> | 2026-10-01 | 2026-12-17 |
| <https://granjarentable.com/blog/codornices-agua-bebederos.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/codornices-alimentacion-por-etapas.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/codornices-alojamiento-seguro.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/codornices-ponedoras-cuidados.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/codornices-primeros-siete-dias.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/cojera-gallinas-causas-revision.html> | 2026-11-26 | 2026-12-25 |
| <https://granjarentable.com/blog/comedero-para-pollitos-como-elegir.html> | 2026-11-12 | 2026-12-18 |
| <https://granjarentable.com/blog/conversion-alimenticia-pollos-engorde.html> | 2026-11-07 | 2026-12-17 |
| <https://granjarentable.com/blog/copas-lilclucker-bebedero-montaje-presion.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/coriza-infecciosa-moquillo-ojos.html> | 2026-12-08 | 2026-12-26 |
| <https://granjarentable.com/blog/corral-anti-depredadores.html> | 2026-11-25 | 2026-12-17 |
| <https://granjarentable.com/blog/coste-mantener-10-gallinas.html> | 2026-11-21 | 2026-12-17 |
| <https://granjarentable.com/blog/criar-codornices-desde-cero.html> | 2026-11-09 | 2026-12-19 |
| <https://granjarentable.com/blog/cuantas-gallinas-para-30-huevos.html> | 2026-10-03 | 2026-12-18 |
| <https://granjarentable.com/blog/cuanto-dura-un-saco-de-pienso.html> | 2026-11-30 | 2026-12-17 |
| <https://granjarentable.com/blog/cuarentena-gallinas-nuevas.html> | 2026-10-16 | 2026-12-17 |
| <https://granjarentable.com/blog/cucaracha-dubia.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/cuidados-codornices.html> | 2026-12-07 | 2026-12-21 |
| <https://granjarentable.com/blog/enfermedades-comunes-gallinas.html> | 2026-11-01 | 2026-12-17 |
| <https://granjarentable.com/blog/enriquecimiento-gallinero-aburrimiento.html> | 2026-11-25 | 2026-12-18 |
| <https://granjarentable.com/blog/farm-innovators-hb-60p-bebedero-calefactable.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/forraje-hidroponico-gallinas.html> | 2026-12-03 | 2026-12-18 |
| <https://granjarentable.com/blog/forraje-verde-hidroponico.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/fotoperiodo-gallinas-ponedoras.html> | 2026-11-13 | 2026-12-18 |
| <https://granjarentable.com/blog/gallinas-criollas.html> | 2026-10-11 | 2026-12-18 |
| <https://granjarentable.com/blog/gallinas-invierno-frio-luz-agua.html> | 2026-11-25 | 2026-12-18 |
| <https://granjarentable.com/blog/gallinas-ponedoras.html> | 2026-12-12 | 2026-12-26 |
| <https://granjarentable.com/blog/gallinas-solo-maiz.html> | 2026-11-07 | 2026-12-17 |
| <https://granjarentable.com/blog/govee-h5075-higrometro-bluetooth-limites.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/grillo-domestico-acheta.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/harris-farms-nurture-right-360-guia.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/huevos-azules-verdes-razas.html> | 2026-11-28 | 2026-12-18 |
| <https://granjarentable.com/blog/huevos-doble-yema-raros.html> | 2026-11-25 | 2026-12-18 |
| <https://granjarentable.com/blog/huevos-sucios-evitar-limpiar.html> | 2026-12-10 | 2026-12-17 |
| <https://granjarentable.com/blog/incubacion.html> | 2026-12-13 | 2026-12-25 |
| <https://granjarentable.com/blog/juntar-pollitas-gallinas-adultas.html> | 2026-12-12 | 2026-12-18 |
| <https://granjarentable.com/blog/larva-mosca-domestica.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/leer-etiqueta-pienso-aves.html> | 2026-11-13 | 2026-12-18 |
| <https://granjarentable.com/blog/lenteja-de-agua-lemna.html> | 2026-12-06 | 2026-12-17 |
| <https://granjarentable.com/blog/levante-pollitas-0-18-semanas.html> | 2026-11-08 | 2026-12-17 |
| <https://granjarentable.com/blog/lombrices-gallinas.html> | 2026-10-15 | 2026-12-17 |
| <https://granjarentable.com/blog/lombriz-roja-californiana.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/malla-land-guard-media-pulgada-gallinero.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/manna-pro-fresh-flakes-cama-pino-aves.html> | 2026-11-05 | 2026-12-19 |
| <https://granjarentable.com/blog/mejores-razas-gallinas-ponedoras.html> | 2026-10-26 | 2026-12-17 |
| <https://granjarentable.com/blog/mezclar-pienso-maiz-proporciones.html> | 2026-12-16 | 2026-12-17 |
| <https://granjarentable.com/blog/moringa-para-aves.html> | 2026-12-06 | 2026-12-17 |
| <https://granjarentable.com/blog/mosca-soldado-negra.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/muda-gallinas-otono.html> | 2026-10-30 | 2026-12-17 |
| <https://granjarentable.com/blog/negocios-con-gallinas.html> | 2026-12-10 | 2026-12-22 |
| <https://granjarentable.com/blog/nidos-gallinas-ponedoras.html> | 2026-12-03 | 2026-12-18 |
| <https://granjarentable.com/blog/pagina-10.html> | 2026-11-05 | 2026-12-20 |
| <https://granjarentable.com/blog/pagina-11.html> | 2026-11-13 | 2026-12-20 |
| <https://granjarentable.com/blog/pagina-12.html> | 2026-11-13 | 2026-12-26 |
| <https://granjarentable.com/blog/pagina-13.html> | 2026-12-03 | 2026-12-18 |
| <https://granjarentable.com/blog/pagina-14.html> | 2026-11-13 | 2026-12-25 |
| <https://granjarentable.com/blog/pagina-2.html> | 2026-12-06 | 2026-12-21 |
| <https://granjarentable.com/blog/pagina-3.html> | 2026-12-10 | 2026-12-21 |
| <https://granjarentable.com/blog/pagina-4.html> | 2026-12-03 | 2026-12-21 |
| <https://granjarentable.com/blog/pagina-5.html> | 2026-11-24 | 2026-12-21 |
| <https://granjarentable.com/blog/pagina-6.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/pagina-7.html> | 2026-11-13 | 2026-12-21 |
| <https://granjarentable.com/blog/pagina-8.html> | 2026-12-03 | 2026-12-22 |
| <https://granjarentable.com/blog/pagina-9.html> | 2026-11-13 | 2026-12-20 |
| <https://granjarentable.com/blog/picaje-ponedoras.html> | 2026-10-14 | 2026-12-17 |
| <https://granjarentable.com/blog/pienso-iniciador-pollitos.html> | 2026-11-12 | 2026-12-18 |
| <https://granjarentable.com/blog/piojos-acaro-rojo-tabla.html> | 2026-11-23 | 2026-12-26 |
| <https://granjarentable.com/blog/pollos-de-engorde.html> | 2026-12-12 | 2026-12-21 |
| <https://granjarentable.com/blog/por-que-mis-gallinas-no-ponen-huevos.html> | 2026-11-08 | 2026-12-21 |
| <https://granjarentable.com/blog/por-que-no-nacen-errores-incubacion.html> | 2026-10-04 | 2026-12-21 |
| <https://granjarentable.com/blog/precio-huevo-5-negocios.html> | 2026-10-24 | 2026-12-17 |
| <https://granjarentable.com/blog/primer-huevo-pollitas-que-esperar.html> | 2026-12-11 | 2026-12-17 |
| <https://granjarentable.com/blog/proteina.html> | 2026-12-06 | 2026-12-17 |
| <https://granjarentable.com/blog/ratas-gallinero-control-seguro.html> | 2026-11-25 | 2026-12-17 |
| <https://granjarentable.com/blog/reducir-desperdicio-pienso.html> | 2026-11-13 | 2026-12-18 |
| <https://granjarentable.com/blog/registros-granja-avicola.html> | 2026-11-08 | 2026-12-19 |
| <https://granjarentable.com/blog/renovar-lotes-ponedoras-pollos-engorde.html> | 2026-11-13 | 2026-12-18 |
| <https://granjarentable.com/blog/reposicion-descarte-tras-muda.html> | 2026-10-09 | 2026-12-18 |
| <https://granjarentable.com/blog/salud.html> | 2026-12-14 | 2026-12-26 |
| <https://granjarentable.com/blog/sobras-cocina-gallinas.html> | 2026-12-01 | 2026-12-17 |
| <https://granjarentable.com/blog/supergusano-zophobas.html> | 2026-12-06 | 2026-12-18 |
| <https://granjarentable.com/blog/ultimos-dias-incubacion-eclosion.html> | 2026-12-04 | 2026-12-25 |
| <https://granjarentable.com/blog/vacio-sanitario-gallinero.html> | 2026-11-28 | 2026-12-17 |
| <https://granjarentable.com/blog/vitaminas-suplementos-gallinas.html> | 2026-11-25 | 2026-12-17 |
| <https://granjarentable.com/blog/yema-naranja-que-darles.html> | 2026-11-22 | 2026-12-17 |
| <https://granjarentable.com/noticias/> | — | 2026-12-27 |

### Criterio seguro para corregir las fechas

Mantener `lastmod` únicamente si se puede asociar con una modificación real de la URL y con la misma fuente que genera el HTML publicado. Para cada discrepancia, cotejar el historial del archivo y el cambio editorial que llegó a producción. Emitir fechas ISO `YYYY-MM-DD` de forma consistente. No copiar en bloque las fechas públicas a `main`, ni sustituirlas por la fecha de ejecución o generación del sitemap.

No apliqué cambios mecánicos: el archivo `sitemap.xml` está en PR abiertas y la diferencia publicación–repositorio sigue sin fuente identificada. La fecha pública puede corresponder a contenido que no existe en `main`; editar el sitemap con esos valores sin cotejo produciría una afirmación de modificación no acreditada. Además, entre las PR abiertas consultadas figuran las siguientes propuestas que tocan el mismo archivo:

- [#1147 — SEO · Auditar fechas y autoría en 549 HTML y corregir las fechas de Engorde](https://github.com/darmo1986/escuela-granja-rentable/pull/1147).
- [#1141 — SEO · Ajustar cinco fechas del sitemap y revisar rastreo y canónicas de 456 URL](https://github.com/darmo1986/escuela-granja-rentable/pull/1141).
- [#1118 — SEO · Alinear 24 fechas del sitemap y 13 fichas con sus ediciones verificadas](https://github.com/darmo1986/escuela-granja-rentable/pull/1118).
- [#1099 — Punto 10: tres artículos nuevos — patos, pavos y pintadas (1.900-2.200 palabras)](https://github.com/darmo1986/escuela-granja-rentable/pull/1099).
- [#1020 — SEO · Alinear las fechas del sitemap con seis fichas de Engorde y la portada](https://github.com/darmo1986/escuela-granja-rentable/pull/1020).
- [#921 — SEO · Identificar las siete muestras de ebooks y facilitar el acceso a guías y fuentes](https://github.com/darmo1986/escuela-granja-rentable/pull/921).
- [#918 — SEO · Conectar las páginas de confianza y legales y aclarar el rol educativo de Juan](https://github.com/darmo1986/escuela-granja-rentable/pull/918).
- [#917 — SEO · Aclarar las calculadoras y conectar las apps con guías, fuentes y hojas de registro](https://github.com/darmo1986/escuela-granja-rentable/pull/917).
- [#900 — SEO · Qué gallina pone más huevos · Cinco razas, nueve líneas y casos prácticos](https://github.com/darmo1986/escuela-granja-rentable/pull/900).
- [#878 — SEO · Conectar el curso con Noticias y completar las fuentes y el sitemap](https://github.com/darmo1986/escuela-granja-rentable/pull/878).
- [#851 — Ficha 8: Gallina Pedresa y resolución de denominación](https://github.com/darmo1986/escuela-granja-rentable/pull/851).
- [#848 — Lote 4: fichas aviares 51–52](https://github.com/darmo1986/escuela-granja-rentable/pull/848).
- [#847 — Lote 3: fichas aviares 36-50](https://github.com/darmo1986/escuela-granja-rentable/pull/847).
- [#846 — Lote 2: integrar fichas de razas 21–35](https://github.com/darmo1986/escuela-granja-rentable/pull/846).
- [#844 — Integrar fichas de razas 6–7 y 9–20 con fuentes](https://github.com/darmo1986/escuela-granja-rentable/pull/844).
- [#836 — Equipamiento avícola: guía documentada de bebederos](https://github.com/darmo1986/escuela-granja-rentable/pull/836).
- [#834 — feat: mapa navegable de ayudas avícolas](https://github.com/darmo1986/escuela-granja-rentable/pull/834).
- [#826 — Encargo 29: anclas de nidales y enlaces de confianza](https://github.com/darmo1986/escuela-granja-rentable/pull/826).
- [#821 — Incluir guía de comedero antirratas en sitemap](https://github.com/darmo1986/escuela-granja-rentable/pull/821).
- [#804 — Guía de saltos de escala avícola](https://github.com/darmo1986/escuela-granja-rentable/pull/804).
- [#803 — Equipamiento avícola por sistema y escala](https://github.com/darmo1986/escuela-granja-rentable/pull/803).
- [#802 — Guía educativa de enfermedad aviar y notificación por país](https://github.com/darmo1986/escuela-granja-rentable/pull/802).
- [#680 — Encargo 23: relevo de las tres guías de manejo (#614)](https://github.com/darmo1986/escuela-granja-rentable/pull/680).
- [#653 — Material profesional · elegir silo, sinfín y líneas de alimentación](https://github.com/darmo1986/escuela-granja-rentable/pull/653).
- [#638 — Salud · 29 fichas educativas, diez categorías y ocho anexos con indexación bloqueada](https://github.com/darmo1986/escuela-granja-rentable/pull/638).
- [#580 — Encargo 13: completar las fichas de enfermedades y reparar enlaces](https://github.com/darmo1986/escuela-granja-rentable/pull/580).
- [#532 — Precios con equivalente USD/MXN y página del vídeo 10 errores](https://github.com/darmo1986/escuela-granja-rentable/pull/532).
- [#291 — Amplía el catálogo de razas de gallinas de 30 a 38 fichas](https://github.com/darmo1986/escuela-granja-rentable/pull/291).
- [#274 — SEO: qué revisar si la puerta automática del gallinero no cierra](https://github.com/darmo1986/escuela-granja-rentable/pull/274).
- [#257 — Ofertas más claras, prueba social real y acceso fijo](https://github.com/darmo1986/escuela-granja-rentable/pull/257).
- [#163 — Portada: cajita de correo + TikTok + sitemap](https://github.com/darmo1986/escuela-granja-rentable/pull/163).
- [#155 — Correcciones QA 18-nov: Adsterra, carrusel, desplegables, contacto, curso, país y SEO](https://github.com/darmo1986/escuela-granja-rentable/pull/155).
- [#145 — Añadir la lección L06D: Genética de ponedoras](https://github.com/darmo1986/escuela-granja-rentable/pull/145).
- [#80 — Borrador: 13 fichas de pollos de engorde](https://github.com/darmo1986/escuela-granja-rentable/pull/80).
- [#66 — Mejoras web: QC artículos ChatGPT, Amazon sponsored, fragmento PayPal 3 USD](https://github.com/darmo1986/escuela-granja-rentable/pull/66).
- [#30 — Tanda 1: calidad de bajo riesgo (borrador, sin fusionar)](https://github.com/darmo1986/escuela-granja-rentable/pull/30).
- [#28 — Blog de avicultura: QC v2, razas y Newcastle](https://github.com/darmo1986/escuela-granja-rentable/pull/28).
- [#24 — SEO técnico, 14 guías nuevas y medición de Lighthouse](https://github.com/darmo1986/escuela-granja-rentable/pull/24).
- [#22 — Auditoría de calidad: DEMO, pie, calculadora y consentimiento](https://github.com/darmo1986/escuela-granja-rentable/pull/22).
- [#21 — Registro de pollos en el navegador](https://github.com/darmo1986/escuela-granja-rentable/pull/21).
- [#8 — Pasada de calidad: tienda primero, SEO y Lighthouse](https://github.com/darmo1986/escuela-granja-rentable/pull/8).
- [#1 — Borrador del sitio unificado en granjarentable.net](https://github.com/darmo1986/escuela-granja-rentable/pull/1).

### Orden de reconciliación recomendado

1. Resolver primero la fuente de despliegue y la diferencia de contenido publicada, incluida la fuente de las siete páginas sin archivo que #1153 documenta. Revisar #1099 y decidir qué páginas se integran o quedan fuera de `main`.
2. Consolidar las propuestas que modifican `sitemap.xml` en una sola secuencia revisada: #918 (si se aprueba el alcance legal y de sitemap), #1099 (nuevos artículos), y las propuestas de fechas #1020, #1118, #1141 y #1147. No fusionarlas en bloque: comparar sus cambios exactos al archivo y preservar solo fechas respaldadas por el historial del contenido.
3. Con el `main` resultante congelado, regenerar/validar el sitemap y repetir el cotejo de URLs, estados HTTP y `lastmod` con el sitio público.

## Referencias

[1]: https://granjarentable.com/sitemap.xml "Sitemap público consultado el 28 de diciembre de 2026"
[2]: https://github.com/darmo1986/escuela-granja-rentable/blob/eae7db1d32a52c2f5a6ad16cbea26e455ce34f7b/sitemap.xml "Sitemap de origin/main en la base auditada"
[3]: https://github.com/darmo1986/escuela-granja-rentable/pull/1121 "Informe del Bloque 4: cotejo de sitemap, lastmod y metadatos"
[4]: https://github.com/darmo1986/escuela-granja-rentable/pull/1146 "Cierre de re-auditoría pre-AdSense y pendientes P1"
[5]: https://github.com/darmo1986/escuela-granja-rentable/pull/1153 "Diagnóstico de enlaces y páginas públicas sin fuente en main"
[6]: https://github.com/darmo1986/escuela-granja-rentable/pull/1099 "PR abierta que propone una página adicional sobre gallinas de Guinea"
