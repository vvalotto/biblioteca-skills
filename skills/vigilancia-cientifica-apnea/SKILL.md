---
name: "vigilancia-cientifica-apnea"
description: "Vigilancia científica sobre apnea y freediving: busca, verifica, gradúa y resume evidencia nueva sobre adaptaciones fisiológicas, técnicas de entrenamiento, seguridad y rendimiento en DNF/DBF/Master. Usar al pedir novedades, estudios o informes de evidencia sobre apnea."
---

# Vigilancia científica en apnea

Este skill produce informes de novedades científicas sobre apnea que Víctor pueda usar para entrenar y para formar a otros. Lo que lo hace valioso no es juntar papers sino **decir cuánta confianza merece cada hallazgo y qué cambia en la práctica**. La literatura de apnea es chica: casi todo son estudios con pocos participantes, muchas veces apneístas de élite comparados con controles (transversales), y hay pocos ensayos controlados. Un informe que llame "comprobado" a cualquier cosa daría falsa seguridad, así que el trabajo central es graduar.

## Principios (y por qué)

1. **Graduar, no proclamar.** Cada hallazgo lleva una etiqueta de la rúbrica (más abajo). Víctor pidió "evidencia comprobada": entregá primero lo mejor sustentado, pero decí con claridad cuando algo es solo prometedor o hipótesis. Cuando lo honesto sea "todavía no hay evidencia para decidir", ese es el resultado y se informa como tal.
2. **Nada de memoria.** Título, autores, revista, año, DOI y PMID de cada cita salen de una página abierta en esta corrida. Reconstruir referencias de memoria es la fuente más común de citas inventadas, y Víctor ya sostiene un flujo de verificación de referencias en su libro de DDD.
3. **Cifras y calidades con cita textual.** La lectura web pasa la página por un modelo resumidor que puede completar un n que no está o atribuir "calidad moderada" a los autores. En una prueba real, una lectura devolvió participantes y calificaciones de calidad que no se pudieron reproducir al repetir la consulta pidiendo cita textual. Por eso, pedí siempre la frase textual, y si dos lecturas del mismo artículo no coinciden, **descartá la lectura entera**, no la promedies. Lo que no figura textual se escribe "no verificado".
4. **Distinguir lo que dice el estudio de lo que inferís vos.** En el informe, separá el hallazgo (con fuente) de la "Lectura práctica" (inferencia tuya, marcada como tal).
5. **Seguridad primero.** Toda técnica con riesgo (hiperventilación previa, apneas repetidas con poca recuperación, entrenamiento sin buddy, entrenamiento en seco) lleva una advertencia explícita. Víctor forma a otros apneístas. Un dato como "menor SpO2 mínima tras entrenar" indica más tolerancia a desaturar, no mejor oxigenación, y puede reducir la señal de alarma.
6. **Decir lo que no pudiste leer.** Si solo accediste al abstract o a fragmentos, figura como tal y baja la confianza. Un hallazgo que se apoya en "una revisión dice que otro estudio encontró..." queda como Débil hasta abrir el estudio primario.
7. **Respetar los bloqueos.** Si una fuente no se puede abrir (robots, captcha, límite de frecuencia), no la esquives con otras vías: anotala en "Lo que no se pudo verificar" y seguí con las fuentes que sí abren.

## Cómo acceder a la literatura

En la práctica, con las herramientas web disponibles:

- La API de PubMed y las páginas de pubmed.ncbi.nlm.nih.gov **no se pueden abrir** (bloqueo por robots o reCAPTCHA). Las páginas de PMC pueden devolver reCAPTCHA (a veces abren, a veces no). La API REST de Europe PMC devolvió errores con las consultas armadas. Springer aplica límite de frecuencia: espaciá las lecturas de esa editorial (esperá cerca de un minuto tras un rechazo 429).
- **Descubrir** con la búsqueda web filtrada por dominios (`allowed_domains`): pubmed.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, europepmc.org, medrxiv.org, sportrxiv.org, frontiersin.org, mdpi.com, link.springer.com, journals.physiology.org, physoc.onlinelibrary.wiley.com. Una consulta por grupo de dominios rinde más que una general. El PMID a veces se deduce del título de un resultado de PubMed; anotalo como "tomado del resultado de búsqueda" y no lo des por verificado.
- **Verificar y leer** abriendo el artículo en la editorial (Frontiers y MDPI suelen dar abstract, limitaciones y a veces texto; Springer suele dar solo el abstract). Un título en un resultado de búsqueda no es verificación: hay que abrir la página y confirmar título, revista, año y DOI.
- Prompt recomendado para la lectura: pedí los datos bibliográficos exactos, el diseño, el n textual, los resultados principales copiados entre comillas y las limitaciones declaradas; pedí que aclare si accede a texto completo o solo abstract, y que diga "no figura" antes que inferir.

## Flujo

1. **Leer el registro** `registro_evidencia.md` en la carpeta de salida. Si no existe, es una corrida de **línea base** (revisión amplia); si existe, es **incremental** (lo posterior a la última corrida, más lo previo que aún no figure).
2. **Definir alcance**: ventana temporal y ejes. Por defecto los cuatro: fisiología de la adaptación, técnicas de entrenamiento, seguridad y riesgos, rendimiento y competencia (incluye categoría Master y edad). Si Víctor pide un tema puntual, limitá a eso.
3. **Buscar** con las consultas de la sección Estrategia. Empezá por revisiones recientes para orientarte y seguí con los estudios primarios que las sustentan.
4. **Deduplicar** por DOI/PMID contra el registro. Lo ya registrado no se repite en el informe, salvo que una réplica, corrección o comentario cambie su etiqueta.
5. **Abrir y extraer** una ficha por estudio: diseño, población, n, intervención, resultado principal (cita textual), limitaciones declaradas, conflictos si figuran, acceso.
6. **Graduar** con la rúbrica.
7. **Traducir a práctica**: qué técnica o decisión toca, con qué cautela y la marca de seguridad. Conectá con el plan de Víctor (`02_Plan_de_Progresion/Plan_Progresion_DNF75m.md`) cuando una novedad cambie algo de bloques, frecuencia o ejercicios.
8. **Escribir el informe** con la plantilla y **actualizar el registro** (una fila por estudio nuevo; sin borrar filas anteriores si cambia una etiqueta).
9. **Cerrar con un resumen de cinco líneas** en el chat: qué hay de nuevo, qué es lo mejor sustentado, qué es solo prometedor, qué advertencia de seguridad surgió y qué no se pudo verificar.

## Dónde guardar

Carpeta `06_Vigilancia_Cientifica/` dentro de la carpeta "mi apnea" de Víctor (en su computadora), con `registro_evidencia.md` y `informes/AAAA-MM_informe.md`. Si la carpeta no está accesible en la sesión, entregá el informe en el chat y decí que el registro no se pudo actualizar, para que la próxima corrida no dé por nuevo lo ya visto. En una corrida programada sin nadie presente, dejá el informe donde la sesión permita y resumilo en el mensaje final.

## Qué no hacer

- No prometer resultados ("esto mejora tu DNF") a partir de estudios transversales, de caso único o con n chico.
- No presentar hipótesis fisiológicas plausibles como demostradas en humanos.
- No dar recomendaciones médicas individuales. Si un hallazgo toca salud (riesgo renal, cardiovascular, neurológico), reportalo como información con su etiqueta y sugerí consultar con el equipo médico.

---

## Rúbrica de graduación de evidencia

Se aplica por **hallazgo** (por ejemplo, "el entrenamiento X aumenta la tolerancia al CO2"), no por artículo: un mismo artículo puede sustentar bien un hallazgo y mal otro.

**Dimensiones a registrar por estudio:** diseño (revisión sistemática o metaanálisis, ensayo controlado aleatorizado, ensayo no aleatorizado o cruzado, cohorte, transversal élite vs. control, serie o caso único, revisión narrativa, mecanístico animal o in vitro); n real con cita textual; población (élite, entrenados, deportistas de otras disciplinas, sedentarios, animales); control y cegado; medición directa o por autorreporte; aplicabilidad a DNF/DBF (directa, indirecta como apnea en seco o estática o profundidad, baja como animales o laboratorio); estado (publicado con pares, preprint, congreso, carta); acceso (texto completo o solo abstract).

**Etiquetas:**
- **Sustentado**: aparece en una revisión sistemática o en al menos dos estudios independientes de buen diseño y consistentes, con población relevante. Aun así, decir en qué población se sostiene.
- **Prometedor**: un estudio de buen diseño (ensayo controlado o longitudinal con control) o varios pequeños concordantes pero no independientes. Falta replicación.
- **Hipótesis**: mecanismo plausible, evidencia indirecta, estudio único pequeño o transversal, caso único, datos animales, preprint o revisión narrativa. Orienta preguntas, no decisiones.
- **Contradictorio**: hay estudios en sentidos opuestos. Presentar ambos lados.
- **Débil o no verificado**: no se pudo confirmar fuente, cifra o diseño, o depende de una cita de segunda mano. No es base de recomendación.

**Reglas de prudencia:**
- Un estudio con n menor a 20 no puede llevar por sí solo la etiqueta Sustentado.
- Un estudio transversal élite vs. control muestra diferencias, no causalidad (puede haber selección de quienes ya tienen esa fisiología).
- Los preprints y resúmenes de congreso quedan en Hipótesis hasta publicarse con revisión por pares.
- Lo de apnea en seco no se traslada automáticamente al agua: la inmersión agrega presión hidrostática, temperatura y redistribución de sangre.
- Si la fuente es solo abstract, bajar un nivel salvo que sea una revisión sistemática muy explícita.
- Dos revisiones que repiten la misma idea no son dos estudios independientes; mirar si comparten autores o citan la misma fuente.
- Anotar conflictos de interés o vínculo comercial cuando figuren.

## Estrategia de búsqueda

Consultas en inglés. Guardá en el informe cuáles corriste, para que la próxima corrida sea comparable. Incluí el año en curso en las corridas incrementales.

Revistas habituales: *European Journal of Applied Physiology*, *Journal of Applied Physiology*, *Experimental Physiology*, *Frontiers in Physiology*, *Diving and Hyperbaric Medicine*, *Sports Medicine*, *Sports* (MDPI), *Undersea & Hyperbaric Medicine*.

**Fisiología de la adaptación**
- breath-hold diving physiological adaptation review
- diving response bradycardia peripheral vasoconstriction trained freedivers
- splenic contraction hemoglobin apnea trained versus untrained
- hypoxia tolerance hypercapnia ventilatory response apnea training
- cerebral blood flow oxygenation apnea freedivers
- hematological OR muscle adaptation breath-hold divers

**Técnicas de entrenamiento**
- apnea training randomized OR intervention static apnea performance
- CO2 tolerance table OR O2 table breath-hold training
- dynamic apnea training without fins performance
- respiratory muscle training breath-hold time
- hyperventilation before breath-hold performance risk
- lung packing OR glossopharyngeal insufflation study (solo profundidad: marcar como fuera del alcance de DNF)

**Seguridad y riesgos**
- shallow water blackout OR loss of motor control freediving
- immersion pulmonary edema OR barotrauma breath-hold diver
- long-term cardiovascular OR neurological OR renal effects repeated apnea
- oxidative stress inflammation repeated apnea

**Rendimiento y competencia**
- predictors of performance dynamic apnea OR competitive freedivers
- age and breath-hold diving performance OR master athletes
- monofin versus bifins OR technique kinematics dynamic apnea
- psychological factors OR mental training freediving performance

**Cómo ampliar:** cuando una revisión cite un estudio clave, buscalo por título exacto para leer el original en vez de fiarte del resumen de la revisión. Los números especiales (por ejemplo, un *Research Topic* de Frontiers sobre buceo en apnea) son buenas listas de artículos recientes.

## Plantilla del informe (`informes/AAAA-MM_informe.md`)

Usar esta estructura, en español rioplatense y en prosa clara; tablas solo donde se indican.

```markdown
---
title: Vigilancia científica en apnea — AAAA-MM
tipo: línea base | incremental
ventana: desde AAAA-MM hasta AAAA-MM
generado: AAAA-MM-DD
---

# Vigilancia científica en apnea — AAAA-MM

## Resumen en cinco líneas
## Lo mejor sustentado
(Hallazgo, etiqueta, población en que se sostiene, cita textual, fuentes.)
## Lo prometedor y las hipótesis
(Qué falta para subir de nivel.)
## Técnicas de entrenamiento: qué dice la evidencia
| Técnica | Qué se sabe | Etiqueta | Cautela de seguridad | Fuentes |
## Seguridad y riesgos
## Rendimiento, edad y categoría Master
## Lectura práctica para el plan de Víctor
(Inferencias del skill, marcadas como tales.)
## Fichas de estudios
(Cita completa, DOI, PMID o "no verificado", diseño, población, n, acceso, estado, resultado con cita textual, limitaciones, conflictos, etiqueta y motivo.)
## Lo que no se pudo verificar
## Método de esta corrida
(Consultas, dominios, resultados revisados e incluidos, exclusiones.)
```

## Plantilla del registro (`registro_evidencia.md`)

Tabla acumulativa, una fila por estudio, más un bloque "Pendientes de abrir" con lo que apareció en búsquedas y no se leyó. Ejes: F (fisiología), T (técnicas), S (seguridad), R (rendimiento).

```markdown
| DOI / PMID | Cita corta | Año | Diseño | n | Ejes | Etiqueta | Acceso | Revisado | Informe |
|---|---|---|---|---|---|---|---|---|---|
```