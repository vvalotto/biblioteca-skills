---
name: "despacho-comision-ensenanza"
description: "Redacta borradores de despacho de la Comisión de Enseñanza de la FIUNER a partir de un expediente (Drive o adjunto): Visto / Considerando / Esta comisión propone / Consejeros firmantes, con alertas para el revisor."
---

# Despacho de la Comisión de Enseñanza (FIUNER)

Genera el **borrador** de un despacho de la CE a partir de un expediente. El borrador es insumo para la deliberación de la Comisión: no reemplaza su criterio ni lo anticipa. Redactá siempre en español rioplatense formal-administrativo.

## 1. Principios

1. **El expediente es la única fuente.** Cada hecho del Considerando debe poder rastrearse a un documento del expediente (nota del solicitante, informe de Secretaría Académica, aval departamental, informe de Secretaría Administrativa y Económico Financiera, resolución previa). No completes datos de memoria ni de despachos anteriores.
2. **No inventar.** Nombres, DNI, números de resolución, fechas, puntos presupuestarios, cargos, dedicaciones y planes de estudio se copian del expediente. Si falta un dato, dejá `[VERIFICAR: qué falta]` en el texto y listalo en las notas para el revisor. No cierres el texto como definitivo con huecos sin marcar.
3. **Reflejá la posición de cada actor, no la tuya.** En los Considerandos se atribuye cada opinión a quien la emite ("Que el Secretario Académico sugiere...", "Que el Dpto. avala..."). La recomendación de la Comisión (Esta comisión propone) se arma con base en esas posiciones, pero si hay conflicto entre ellas o con el presupuesto, **no resuelvas en silencio**: presentá la opción más sustentada y marcá la alternativa como punto de decisión en las notas.
4. **Tono formal, claro y conciso.** Una idea por considerando. Sin adjetivos valorativos que no estén en el expediente.

## 2. Fuentes y dónde están

- **Despachos modelo 2026:** carpeta de Drive "Despachos CE 2026" (id `1wIBV7UtrWGEwMf3bquUphyI4_MUF5KyU`). Contiene carpetas/documentos por reunión del CD (#1 a #8), el despacho 38_26 y borradores .docx. Leé 1 o 2 del mismo tipo de asunto antes de redactar.
- **Despachos históricos 2023-2024:** archivos "Despachos CE - reunión ..." (referencia de estilo, ver sección 8).
- **Expedientes:** `[PENDIENTE: carpeta de Drive con los expedientes; completar con el enlace que indique el usuario]`. Si el usuario nombra un expediente (CUDAP o título), buscalo primero en Drive. Si el conector de Drive falla, probá el navegador del usuario; si tampoco, pedí que adjunte los archivos.
- Formatos de entrada: PDF, Word, Excel, Google Docs. Si el expediente es largo, extraé primero una ficha (sección 3, paso 2) antes de redactar.

## 3. Flujo de trabajo

1. **Ubicar y leer el expediente completo**, en orden cronológico (nota inicial → informes → avales → informe presupuestario → anexos). Leé también los anexos: muchas veces el despacho los referencia ("ANEXO ÚNICO forma parte del presente despacho").
2. **Armar la ficha del caso** (mostrala al usuario en forma resumida): CUDAP/Nº de expediente; título textual de la carátula; solicitante y cargo; qué se pide (pedido principal y pedidos accesorios); actores que opinan y qué dicen (docente, Dpto., Secretaría Académica, SAEF, otros); antecedentes normativos citados; fechas y vigencias; implicancias presupuestarias; tipo de asunto (sección 6).
3. **Detectar vacíos y conflictos** (sección 9). Si falta algo esencial para redactar la parte resolutiva (por ejemplo, no hay informe presupuestario en un pedido de cargos), preguntá antes de cerrar el texto; si el usuario no está disponible, redactá con `[VERIFICAR]` y decilo al inicio.
4. **Pedir los datos de gestión que el expediente no trae:** número correlativo del despacho (último usado en el año) y lista de consejeros firmantes de la reunión (ver sección 7).
5. **Redactar** con la plantilla de la sección 4 y el patrón del tipo de asunto (sección 6).
6. **Revisar con el checklist** de la sección 9 y entregar el despacho + el bloque de hallazgos y aspectos a revisar (sección 10).
7. **Exportar** a Word o Google Doc solo cuando el usuario lo pida. Si pide varios despachos de la misma reunión, se entregan en un solo documento, en orden, uno tras otro.

## 4. Plantilla oficial

```
DESPACHO NN/AA: CUDAP: EXP_FING-UER:NNNNNNN/AAAA - TÍTULO TEXTUAL DE LA CARÁTULA DEL EXPEDIENTE

Visto, [síntesis de la solicitud principal: quién pide qué, en qué carácter y respecto de qué asignatura/carrera/cargo].

Considerando:

1. Que [antecedente].
2. Que [antecedente].
...

Esta comisión propone:

1. [Resolución en infinitivo: Autorizar / Designar / Crear / Llamar a concurso / Otorgar / Aprobar / Disponer ...].
2. ...

Consejeros firmantes: [lista de la reunión].
```

Reglas de forma:

- **Encabezado:** `DESPACHO NN/AA` (dos dígitos y año de dos dígitos: 03/24, 44/24). Luego `CUDAP: EXP_FING-UER:` + número de 7 dígitos con ceros a la izquierda + `/año`. Si el documento de origen es una nota y no un expediente, el prefijo es `DOCU_FING-UER` (se respeta el del expediente). **El título es el de la carátula del expediente, textual**: copialo tal como figura (palabras, mayúsculas/minúsculas, abreviaturas y apellido si lo trae). No lo reescribas, no lo corrijas, no agregues ni quites apellidos. Si detectás errores de tipeo, abreviaturas dudosas o un título que no coincide con el contenido del pedido, dejalo igual y avisalo en las notas para el revisor. Si no encontrás la carátula en el expediente, escribí `[VERIFICAR: título de la carátula]` y pedísela al usuario.
- **Visto / Considerando / Esta comisión propone** como títulos de sección. Se usa `Esta comisión propone:` (no "recomienda") como fórmula única.
- **Considerandos:** lista numerada "1." donde cada ítem empieza con "Que". Subordinados con a., b., c. y luego i., ii. Cada ítem termina en punto. Orden: (1) pedido y fundamentos del solicitante; (2) antecedentes y situación vigente; (3) avales y opiniones (docente, Dpto. Académico, Secretaría Académica); (4) informe presupuestario / Secretaría Administrativa y Económico Financiera; (5) criterio de la Comisión, solo si corresponde ("Que esta comisión acuerda / considera / analizó...").
- **Propone:** lista numerada "1." de resoluciones accionables, una por ítem, en infinitivo, con fechas y vigencias explícitas. Cuando la propuesta tiene varias partes, el orden es lógico: crear → designar → licenciar → financiar → disposiciones complementarias.
- **Primera mención de una persona:** título/grado + nombre + APELLIDO EN MAYÚSCULAS; DNI con formato `DNI N° 40.990.633` cuando se designa, se otorga una equivalencia o se autoriza algo a un estudiante. Después, solo cargo o apellido ("la Prof. Pagani").
- **Cargos:** `Profesor [Titular|Asociado|Adjunto|Jefe de Trabajos Prácticos|Ayudante|Ayudante Estudiante a la Docencia] con dedicación [Simple|Parcial|Exclusiva] y carácter [Ordinario|Interino|Suplente]`, con funciones en la asignatura "X" (Plan de Estudios AAAA de la carrera Y), Departamento Académico Z. Siempre completo, nunca abreviado. Respetá la denominación que usa el expediente o la resolución de origen: los despachos de 2023 hablan de "Auxiliar de Primera" y "Docente Auxiliar Alumno", los de 2024 de "Profesor Ayudante" y "Ayudante Estudiante a la Docencia"; no normalices sin avisar en las notas.
- **Vigencias:** `desde el 1ro de abril de 2024 y hasta el 31 de marzo de 2025, o hasta el cubrimiento del cargo por concurso ordinario` / `mientras dure la licencia de ...`. Toda designación transitoria lleva fecha de inicio y condición de fin.
- **Anexos:** se mencionan por nombre exacto ("ANEXO I.1 - BIOINGENIERÍA") y se aclara si "forma parte del presente despacho".
- **Cierre:** `Consejeros firmantes:` seguido de la lista. No agregar "APROBADO" ni resultados: lo anota la secretaría después de la sesión del CD.

## 5. Estilo: lo que NO hay que hacer

- No usar viñetas con guiones en considerandos ni propuestas (solo lista numerada; los guiones aparecen en pocos despachos de calendario, evitalos).
- No resumir en el Considerando lo que se resuelve en el Propone ni repetir el texto completo del cargo en cada ítem si se puede remitir ("en el cargo creado en 1)").
- No mezclar tiempos ("solicita" / "solicitó"): en Considerando se usa presente para lo que consta en el expediente.
- No citar normativa que no esté en el expediente o en los modelos verificados (sección 8). Si creés que corresponde una norma, escribila como `[VERIFICAR norma]`.

## 6. Patrones por tipo de asunto

Identificá el tipo (puede haber más de uno) y seguí su patrón de Considerandos y Propone.

**A. Designaciones, creación de cargos, unificación, extensión de funciones o de dedicación**
Considerandos: pedido y fundamento académico; situación actual de los cargos (resolución de origen, carácter, dedicación); propuesta de Secretaría Académica (cuando existe, detallada en a., b., c.); aval del docente involucrado y del Dpto.; **informe presupuestario de la SAEF** (crédito disponible o puntos adicionales requeridos y de dónde provienen). Si el cargo se financia con cargos licenciados o liberados por cese/jubilación, decirlo. Propone: crear → designar (con vigencia) → licenciar los cargos reemplazados → dar de baja lo que corresponda → financiamiento ("con los puntos de ... y el aporte de N puntos").

**B. Licencias** (por cargo de mayor jerarquía, sin goce, etc.)
Considerandos: cargos que posee la persona; causal invocada; **encuadre legal** informado por el Departamento Personal (por ejemplo, Convenio Colectivo Decreto 1246/15, Art. 49); si el encuadre no es directo (docentes interinos), el criterio de Secretaría Académica y de la Comisión. Propone: otorgar licencia indicando cargo completo, régimen (con/sin goce), plazo y condición de fin; medidas complementarias (reorganizar dictado, pedir reglamentación).

**C. Llamado a concurso y declaración de vacancias** (ayudantes estudiantes, JTP, ordinarios)
Considerandos: quién solicita; origen de la vacante (renuncia, promoción, jubilación, con la resolución); si el cargo está previsto en la estructura vigente (no implica crear cargo nuevo); aval del Dpto.; crédito presupuestario informado por la SAEF. Propone: "Llamar a concurso N cargo(s) de ... para la asignatura ... (Plan ...), Departamento Académico ...". Para vacancias masivas: remitir al Anexo único y listar por separado los cargos que quedan fuera con motivo (a., b.).

**D. Modalidad de dictado (híbrida, remota, mixta)**
Considerandos: propuesta concreta de alternancia (cuántas clases presenciales por período); fundamento del solicitante; aval del Dpto.; posición de Secretaría Académica (resguardo del reconocimiento académico del cursado, presencialidad); cantidad de inscriptos si consta; docente de apoyo presencial. Propone: autorizar con esquema y alcance temporal exactos; **"Disponer que las mesas de exámenes se conformarán de forma presencial"**; designaciones de apoyo si corresponde.

**E. Equivalencias y reconocimiento de materias** (PILA, Escala, otras instituciones)
Considerandos: aval de la postulación y resolución que la sustenta; institución, carrera y período; materias aprobadas con certificación; solicitud del estudiante; informe del profesor responsable de la asignatura y de Secretaría Académica o Relaciones Internacionales. Propone: "Otorgar al estudiante NOMBRE APELLIDO, DNI N° ..., equivalencia total/parcial entre [materia origen, institución, carrera] por [materia destino, carrera y plan]". Una línea por materia con correspondencia explícita. Si el docente solo avala parcialmente, la propuesta es parcial y se indica qué falta.

**F. Planificaciones, correlatividades, materias electivas, cursos de formación**
Considerandos: origen de la propuesta (Secretaría Académica, Dpto., Asesoría Pedagógica); análisis realizado y por quién; estructura del informe y sus anexos; efectos (desde qué cuatrimestre rige); costo ("no requiere erogación presupuestaria extra" solo si el expediente lo dice). Para electivas: carga horaria frente a lo previsto para tópicos especiales del plan, equipo docente por extensión de funciones. Propone: aprobar (con anexos y fecha de implementación) y, si hay observaciones pendientes, plazo para corregirlas.

**G. Planes de estudio, carreras nuevas y calendario académico**
Planes: la propuesta se eleva al Consejo Superior de la UNER ("Proponer al Consejo Superior de la UNER la aprobación de..."). Considerandos: quién eleva; resolución que designó la Comisión de Seguimiento Curricular; instancias de consulta (Dptos., jornadas institucionales, colegios profesionales); adecuaciones de forma realizadas por la CE con Secretaría Académica; **cumplimiento punto por punto de los requisitos formales (Ordenanza 502 de la UNER)**; titulación intermedia. Propone: aprobar con referencia exacta al Anexo, título de grado y título de pregrado intermedio. **Verificá que el nombre de la carrera en el Propone coincida con el de la carrera del Visto y del Anexo.** Calendario: describir las propuestas comparadas, cuál recomienda la CE y por qué, y las reglas de semanas sin clases y evaluaciones.

**H. Casos de estudiantes** (inscripción fuera de término, excepciones)
Considerandos: quién solicita, motivo manifestado, intervención de Secretaría Académica, fecha desde la cual pretende cursar. Propone: autorizar identificando al estudiante con DNI y la carrera.

**I. Planta docente anual e informes con anexos**
Considerandos: qué se tramita; quién elaboró el informe (Secretaría Académica, Departamento Personal); revisión de licencias en curso; lista de anexos. Propone: un ítem por anexo, con vigencia ("a partir del 1ro de abril ... y hasta el 31 de marzo ...").

## 7. Firmantes y abstenciones

- **La lista de consejeros firmantes cambia entre reuniones.** No la copies de un despacho anterior. Pedí la lista vigente de la reunión; si el usuario no la da, dejá `Consejeros firmantes: [COMPLETAR: lista de la reunión]` y avisalo en las notas. No copies ni propongas por defecto la lista de otra reunión.
- Miembros actuales según las instrucciones previas de Víctor: Giorgio, Mántaras, Nicolini, Paravani, Querubin, Taborda, Valotto. Antes de la reunión de mayo de 2024 firmaban otros consejeros (Cavaille, Dorella, Gamboa, Levrino); en el segundo semestre de 2024 también figuran Cavaille y Gualpa. No usar estas listas como valor por defecto: pedir siempre la lista de la reunión.
- **Abstención por interés directo:** si un consejero es parte del asunto (solicitante, docente involucrado, responsable de la asignatura), figura como `Apellido (se abstiene)`, en su lugar del orden alfabético (no al final de la lista). Ya ocurrió con Valotto en su propia solicitud (24/23, Gestión de Proyectos como electiva), con Mántaras (35/24) y con Paravani en 2023. Detectalo al leer el expediente y avisalo en las notas.

## 8. Normativa y antecedentes que aparecen en los despachos históricos

Solo como pistas; verificá en el expediente antes de citar.

- Convenio Colectivo para Docentes Universitarios (Decreto 1246/15), Art. 49: licencias extraordinarias (por cargo de mayor jerarquía, sin goce, razones particulares).
- Res. CD 007/2018: reglamento de cobertura de vacancias de cargos docentes en FIUNER.
- Res. CD 232/15: distribución de cargos de Ayudante Estudiante a la Docencia.
- Ordenanza UNER 326: docente primero en orden de mérito con cargo ordinario de inferior categoría y mayor dedicación.
- Ordenanza UNER 502: requisitos formales de planes de estudio.
- Res. CD 137/24: Comisión de Seguimiento Curricular.
- Estatuto UNER, arts. 53 y 54: funciones de profesores (planificar y coordinar la enseñanza).
- Otras comisiones citan despachos propios (por ejemplo, Interpretación y Reglamentos): se citan con su número y comisión tal como figuran en el expediente.

## 9. Controles de calidad y alertas

Antes de entregar, verificá y reportá:

1. **Consistencia interna:** nombre de la persona, cargo, asignatura, carrera, plan y Dpto. idénticos en Visto, Considerando y Propone.
2. **Consistencia con el expediente:** cada dato duro (DNI, fechas, resoluciones, puntos) coincide con el documento fuente.
3. **Cada ítem del Propone tiene sustento** en algún considerando, y todo lo que se pide en el Visto se resuelve (o se deja explícitamente fuera).
4. **Aval y presupuesto:** hay aval del Dpto. y del interesado cuando corresponde; hay informe de la SAEF cuando hay cargos, dedicaciones o puntos.
5. **Hallazgos y alertas para el revisor** (se vuelcan en el bloque de la sección 10, fuera del despacho): datos faltantes; contradicciones entre documentos; propuesta de Secretaría Académica que difiere del pedido original; falta de crédito presupuestario; incompatibilidad de cargos o superposición de funciones; plazos vencidos o por vencer; necesidad de reglamentación de fondo (por ejemplo, vacío normativo para interinos); abstenciones; remisión a otra comisión.
6. **Errores recurrentes en despachos históricos, que no deben replicarse:** nombre de carrera distinto en el Propone respecto del Visto (caso Despacho 48/24, Ingeniería en Transporte vs. Bioingeniería); nombres escritos de dos formas (SOTTO/SOTO) ; numeración de ítems mezclada ("1." y "1)"); fórmula final variable ("Propone" / "Recomienda", "Firman" / "Consejeros firmantes"); "APROBADO" pegado al texto; referencias a ítems que no existen ("según 7" cuando es 6); encabezados con línea "ASUNTO:" aparte y sin título (14/23, 15/23, 18/23), año con cuatro dígitos ("57/2023") o sin año ("Despacho 59"); abstención escrita de tres maneras ("se abstiene", "(se abstiene).", "de abstiene"). Criterios fijados con Víctor: `DESPACHO NN/AA: CUDAP: EXP_FING-UER:...` siempre, `DNI N° 99.999.999`, y ` - APELLIDO` al final del título solo en casos individuales.

## 10. Entrega

Para cada despacho entregá, en este orden:

1. **Texto del despacho** listo para revisión, en la plantilla de la sección 4.
2. **Hallazgos y aspectos a revisar del expediente** (en este skill también llamado "notas para el revisor"). Es un bloque aparte, con título propio y claramente fuera de la forma del despacho: nada de esto va dentro del texto del despacho. Ordená los ítems por relevancia (Alto / Medio / Bajo), con viñetas cortas y la referencia al documento y folio de origen. Contenido:
   - **Inconsistencias:** entre documentos del expediente (fechas, nombres, cargos, dedicaciones, planes de estudio, números de resolución), entre lo pedido y lo que propone Secretaría Académica, y entre el título de la carátula y el contenido real del pedido.
   - **Faltantes:** avales, informes, firmas, anexos o resoluciones citadas que no obran en el expediente.
   - **Riesgos y condicionantes:** crédito presupuestario, incompatibilidades o superposición de funciones, plazos vencidos o por vencer, normativa citada que pueda estar derogada o no aplicar, antecedentes contradictorios con despachos o resoluciones previas, abstenciones, remisión a otra comisión, impacto sobre otros docentes, cátedras o estudiantes.
   - **Hallazgos destacables:** hechos del expediente que la Comisión querrá conocer aunque no entren en el despacho (precedentes, opiniones divergentes, cantidad de inscriptos, consecuencias de aprobar o no).
   - **Trazabilidad:** fuentes usadas por considerando, datos marcados `[VERIFICAR]` y decisiones que quedan en manos de la Comisión, con la alternativa a cada una.
   Reglas del bloque: distinguí el hecho (consta en tal documento) de tu inferencia y marcá la inferencia como tal; no juzgues personas; no omitas un ítem por ser menor, ordenálo al final; si no hay nada que observar en una categoría, escribí "Sin observaciones"; y no cambies el texto del despacho para resolver un hallazgo sin consultarlo antes con el usuario.
3. Ofrecer exportar a Word (.docx) o Google Doc. Si hay varios despachos de la misma reunión, ofrecer un solo documento ordenado por número.

Si el usuario pide ajustes, editá sobre el mismo texto y marcá qué cambió; no reescribas todo.