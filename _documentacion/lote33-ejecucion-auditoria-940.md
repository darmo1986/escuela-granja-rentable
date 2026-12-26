# Auditoría #940 — ejecución del lote 33

| Campo | Detalle |
|---|---|
| Fecha | 24 de diciembre de 2026 |
| Hallazgo | Fila 46 del inventario #940, severidad media |
| Página | [`blog/botiquin-gallinero-que-tener.html`](../blog/botiquin-gallinero-que-tener.html) |
| Acción | Mejorar y sincronizar el HTML con el manuscrito revisado, sustituyendo consejos antiguos sin fuentes por preparación para la consulta veterinaria e higiene respaldada. |

## Alcance y cambios

El HTML publicado describía materiales de curación y aislamiento, sugería esperar uno o dos días en ciertos casos e incluía enlaces a productos, tienda y un banner de ebook. La corrección se limita al manuscrito y al HTML de esa página. Se actualizó `actualizado` a `2026-12-24` y se añadió `sin_promociones: true`.

La página queda orientada a la preparación y comunicación con el veterinario: tarjeta de contactos locales, antecedentes del lote, ficha para comunicar observaciones y seguimiento entre cuidadores. Se añadió una lista acotada de higiene —calzado dedicado, guantes para limpiar, agua y jabón y cepillo destinado al equipo del corral— apoyada en las recomendaciones oficiales citadas abajo. El texto aclara que las guías de CDC y CFIA corresponden a sus jurisdicciones y no son requisitos universales.

Las señales de urgencia remiten a atención veterinaria. No se ofrecen medicamentos, dosis, curas, diagnósticos ni protocolos clínicos; las decisiones sobre medicación, curación o traslado quedan en manos del profesional. Se conservaron los enlaces internos relacionados, la imagen WebP local, el aviso editorial y el vídeo de Granja Rentable.

El HTML de blog se planificó en memoria y solo se escribió `blog/botiquin-gallinero-que-tener.html`; no se guardaron las otras rutas planificadas ni se modificó la navegación global. `sin_promociones` elimina los módulos promocionales específicos del artículo.

## Fuentes citadas

1. **CDC — Backyard Poultry.** Higiene de manos tras tocar aves o equipo, calzado dedicado y guantes al limpiar; recomienda consultar a un veterinario o agente local ante aves enfermas. Son recomendaciones del CDC de Estados Unidos. [Fuente](https://www.cdc.gov/healthy-pets/about/backyard-poultry.html).
2. **Canadian Food Inspection Agency — Keep your small flock healthy in 5 steps.** Higiene, limpieza de herramientas y no compartir equipo; se cita como guía canadiense, no como regla universal. [Fuente](https://inspection.canada.ca/en/animal-health/terrestrial-animals/diseases/backyard-flocks-pet-birds).
3. **MSD Veterinary Manual — Exploración física de las aves de traspatio.** Señales enumeradas como emergencias que justifican atención veterinaria inmediata. No se usa para prescribir ni diagnosticar. [Fuente en español](https://www.msdvetmanual.com/es/animales-ex%C3%B3ticos-y-de-laboratorio/aves-de-traspatio/exploraci%C3%B3n-f%C3%ADsica-de-las-aves-de-traspatio).
4. **Mississippi State University Extension — Poultry Disease Diagnosis.** Referencia para organizar antecedentes del lote y observaciones para la llamada; no se reproducen procedimientos de diagnóstico o tratamiento. [Fuente](https://extension.msstate.edu/publications/poultry-disease-diagnosis).
5. **SENASA Argentina — Prevención de influenza aviar en aves de traspatio.** Ejemplo específico argentino para orientar al lector hacia los canales oficiales de su localidad; no se presenta como autoridad fuera de Argentina. [Fuente](https://www.argentina.gob.ar/node/503333).

## Validaciones y límites

La rama parte de `origin/main` en `88690890`; no se modificó ni rebasó ninguna PR anterior. `blog.generar.planificar()` terminó con **0 errores**: sus 499 rutas se mantuvieron en memoria y solo se extrajo el HTML de esta página. El HTML actualiza `dateModified` a `2026-12-24`, conserva los bloques JSON-LD de artículo y migas de pan, la imagen WebP local y el enlace al vídeo. Se validaron los enlaces locales del cuerpo y la presencia de las cinco fuentes citadas.

El cuerpo ya no incluye enlaces a productos, banners de ebook ni espacio publicitario de mitad del texto; tampoco conserva la lista antigua de curas ni la espera de uno o dos días. La suite unitaria tuvo este resultado:

| Prueba | Resultado |
|---|---|
| `blog.pruebas.test_generar` | 42 pruebas ejecutadas: 40 pasaron y 2 fallaron por comprobaciones globales ajenas al lote. |
| `test_ofertas_arriba_persisten_y_respetan_destinos` | Falla porque una imagen referenciada por una oferta no existe. |
| `test_premium_real_conserva_whatsapp` | Falla porque la prueba espera una versión de `js/config.js` distinta a la referencia incluida en `premium.html`. |

`data/ofertas.json`, `js/config.js`, `premium.html` y el archivo de pruebas coinciden con `origin/main`; no se tocaron. La auditoría #940 **no se declara cerrada**: quedan hallazgos pendientes y la posible fusión editorial de los artículos de ácaros continúa diferida.
