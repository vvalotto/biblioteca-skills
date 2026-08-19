# Catálogo de preguntas de calibración

Cada bloque incluye la pregunta a plantear, por qué importa, y qué cambia en el plan
de CM según la respuesta. Usar como guía de conversación, no leer literalmente al
usuario — adaptar el lenguaje al contexto del proyecto.

Antes de preguntar cualquier cosa de este catálogo, revisar si RF_v1.md / RNF_v1.md /
ARQ_v1.md / PLAN_v1.md ya la responden. Preguntar solo lo que falta.

---

## 1. Metodología y unidad de trabajo

**Preguntar:** "¿Qué metodología de trabajo usa (o va a usar) este proyecto — Scrum,
Kanban, un método propio, algo híbrido? ¿Cómo se llama la unidad de planificación
(Sprint, Incremento, Iteración, otra)? ¿Existe un nivel intermedio entre esa unidad y
la tarea individual (por ejemplo, un Incremento dividido en Iteraciones), o es un solo
nivel?"

**Por qué importa:** todo el documento — desde el nombre de las baselines hasta la
tabla de convenciones de nomenclatura — usa esta terminología de forma consistente. Un
plan que dice "Sprint" en una sección y "Incremento" en otra genera confusión real, no
cosmética.

**Qué cambia:** el nombre de la jerarquía de trabajo (§13 de la plantilla), el patrón
de nombres de branches y baselines, y si existe o no un nivel "Subproyecto" separado.

---

## 2. Estilo arquitectónico y capas

**Preguntar (solo si ARQ_v1.md no lo resuelve):** "¿Qué estilo arquitectónico tiene el
proyecto — hexagonal, Clean Architecture, layered clásico (domain/application/
infrastructure), microservicios, otro? ¿Cómo se llaman las capas internas?"

**Por qué importa:** el plan de CM incluye reglas de import entre capas y el mapeo de
nombres para herramientas de análisis estático (linters de arquitectura, si existen).
Los nombres genéricos de una herramienta rara vez coinciden con los nombres reales del
proyecto — hay que declararlos explícitamente o la herramienta no los reconoce.

**Qué cambia:** la sección de estructura de `src/` (o equivalente) y, si el proyecto
usa alguna herramienta de análisis arquitectónico, su configuración de capas.

---

## 3. Stack de herramientas de calidad y CI

**Preguntar:** "¿Qué herramientas de calidad usa o piensa usar el proyecto — linters,
formateadores, análisis estático, frameworks de test, algo propio? ¿Ya tiene CI
configurado (GitHub Actions, GitLab CI, otro), o todavía no?"

**Por qué importa:** no asumir que existe un stack de calidad propio. Muchos proyectos
arrancan sin nada de esto — el plan debe reflejar el estado real, no aspiracional,
y dejar explícito qué se instala antes de empezar (ver checklist).

**Qué cambia:** la tabla de Quality Gates por nivel — qué herramienta corre en cada
momento y si bloquea o solo advierte. Si no hay CI todavía, esta sección debe incluir
la decisión de crearlo (o no) como parte del checklist de instalación.

---

## 4. ¿Hay frontend con UI relevante?

**Preguntar:** "¿El producto tiene una interfaz de usuario que un humano va a operar
directamente, o es un servicio/API sin interfaz propia?"

**Por qué importa:** el gate de diseño UX (prototipo navegable aprobado antes de
escribir código de interfaz) solo tiene sentido si hay una interfaz que diseñar. Forzar
esta sección en un proyecto backend-only es ruido.

**Qué cambia:** si la respuesta es sí, incluir la sección de gate UX (proceso de
prototipo → validación → spec formal → implementación) y los Configuration Items de
frontend con su propio prefijo. Si es no, omitir toda la sección.

---

## 5. ¿Hay infraestructura desplegable?

**Preguntar:** "¿El proyecto se va a desplegar en algún entorno (cloud, on-premise,
contenedores), o por ahora es solo desarrollo local / una librería / un script?"

**Por qué importa:** la sección de CI/CD, empaquetado (Docker u otro) y "incrementos de
infraestructura con su propio DoD" solo aplica si hay algo que desplegar. Incluirla
sin destino real es documentación muerta.

**Qué cambia:** si la respuesta es sí, preguntar además la plataforma de destino
(orienta la convención de empaquetado) y si el deploy va a ser automático o manual —
ambas decisiones válidas, pero deben ser explícitas, no implícitas.

---

## 6. Versionado

**Preguntar:** "¿Usamos Semantic Versioning estándar? Si es así, ¿qué dispara cada
componente en este proyecto en particular — por ejemplo, ¿qué significa pasar a
versión 1.0.0 acá?"

**Por qué importa:** SemVer es un default razonable, pero "qué dispara un MAJOR" es
una decisión del proyecto (¿paso a producción con usuarios reales? ¿ruptura de
compatibilidad de API?), no algo que se pueda asumir.

**Qué cambia:** la tabla de semántica de versionado y su relación con el cierre de
baselines.

---

## 7. Gestión de trabajo externa

**Preguntar:** "¿Dónde se trackea el trabajo — GitHub Issues, Jira, Trello, un tablero
propio, nada todavía?"

**Por qué importa:** afecta directamente el workflow de construcción (plantilla de
Issue/ticket, labels, milestones) y qué vive en el repositorio vs. en la herramienta
externa.

**Qué cambia:** la sección de gestión administrativa del workflow de construcción.

---

## 8. Registro de aprendizajes

**Preguntar:** "¿Quieren un registro separado de aprendizajes o fricciones del proceso
— hallazgos puntuales que alguien necesitaría leer meses después para entender por qué
algo se hizo de una manera— o alcanza con la retrospectiva de cierre de cada baseline?"

**Por qué importa:** es valioso pero no gratis — mantenerlo tiene costo de disciplina.
Preguntarlo evita imponer una carpeta que después queda vacía o sin uso real (el mismo
error que ya se documentó para `.cm/changes/` en el proyecto de referencia: no crear
estructura "por si acaso").

**Qué cambia:** si la respuesta es sí, incluir la sección de registro de aprendizajes
con su plantilla. Si es no, omitirla — no dejarla "por si acaso".

---

## 9. UAT como procedimiento separado

**Preguntar:** "¿Los quality gates de código (linters, tests automáticos) alcanzan para
dar por cerrado un incremento, o el proyecto necesita además un procedimiento explícito
de pruebas de aceptación de punta a punta — con entornos separados, capas de
verificación manual, clasificación de severidad de hallazgos?"

**Por qué importa:** un procedimiento de UAT formal tiene sentido cuando hay flujos
completos que cruzan varias capas o componentes y que ningún test unitario cubre por sí
solo. Para proyectos chicos o de un solo desarrollador, a veces alcanza con los gates
normales y este documento es sobre-ingeniería.

**Qué cambia:** si la respuesta es sí, generar (o dejar pendiente para después)
`PROCEDIMIENTO-UAT_v1.md` como documento satélite adicional, con la estrategia de
entornos y capas de verificación que correspondan al proyecto.
