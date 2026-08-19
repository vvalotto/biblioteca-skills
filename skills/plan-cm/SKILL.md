---
name: plan-cm
description: >
  Genera un Plan de Gestión de Configuración (CM) para un producto de software a partir
  de RF_v1.md, RNF_v1.md, ARQ_v1.md y PLAN_v1.md ya elaborados. Activar SIEMPRE que el
  usuario quiera definir baselines, Configuration Items, jerarquía de fuentes de verdad,
  quality gates, versionado, changelog, checklist de instalación o workflow de
  construcción de un proyecto de software. También con frases como "armemos el plan de
  CM", "necesito el plan de gestión de configuración", "cómo organizamos las baselines",
  "definamos el workflow de desarrollo", "tengo el RF/RNF/ARQ y quiero seguir con CM".
  Produce PLAN_CM_v1.md (+ CHECKLIST-INSTALACION_v1.md y WORKFLOW-CONSTRUCCION_v1.md si
  corresponde) mediante conversación socrática de calibración — nunca asume metodología
  o stack de herramientas por defecto.
---

# Plan de Gestión de Configuración (CM)

## Por qué este skill es socrático, no un formulario

Un plan de CM copiado de otro proyecto sin adaptar es peor que no tener plan: impone
terminología (Sprint/Incremento/Subproyecto), un estilo arquitectónico y un stack de
herramientas que puede no tener nada que ver con el proyecto real. La calidad de este
documento depende más de las preguntas que se hacen antes de escribirlo que de la
plantilla en sí. Por eso el flujo es: leer lo que ya existe → calibrar por conversación
→ recién ahí escribir.

## Flujo

### 1. Leer los documentos de entrada

Antes de preguntar nada, buscar y leer (si existen) en el proyecto del usuario:

- `RF_v1.md` — requerimientos funcionales (skill `elicitacion-rf`)
- `RNF_v1.md` — atributos de calidad (skill `atributos-calidad`)
- `ARQ_v1.md` — arquitectura de referencia, stack, ADRs (skill `arquitectura-referencia`)
- `PLAN_v1.md` — plan de incrementos/sprints, si ya existe

Estos documentos ya contienen la mayoría de las respuestas que en otro caso habría que
preguntar: estilo arquitectónico, capas, stack tecnológico, escenarios de calidad,
unidad de planificación. Extraer de ahí todo lo que se pueda antes de abrir la
conversación de calibración — no repreguntar algo que ya está escrito.

Si ninguno de estos documentos existe, decirlo explícitamente y ofrecer dos caminos:
generar el plan de CM igual, calibrando todo por conversación, o primero invocar los
skills de elicitación correspondientes. Dejar que el usuario decida — no asumir.

### 2. Calibrar por conversación socrática

Con lo que no se pudo inferir de los documentos, preguntar — una tanda de preguntas
agrupadas por tema, no un interrogatorio de a una. El catálogo completo con el
razonamiento detrás de cada pregunta está en `references/preguntas-calibracion.md`;
leerlo antes de preguntar. En resumen, los ejes que siempre hay que calibrar:

1. **Metodología y unidad de trabajo** — Scrum, Kanban, un método propio (como IEDD),
   otro. Define la terminología de todo el documento (¿"Sprint", "Incremento",
   "Iteración"?) y si existe un nivel de "Subproyecto" separado o no.
2. **Estilo arquitectónico y capas** — normalmente ya está en ARQ_v1.md. Si no, preguntar
   (hexagonal, Clean Architecture, layered, microservicios, otro) porque determina las
   reglas de import entre capas y cómo se nombran en las herramientas de análisis estático.
3. **Stack de herramientas de calidad y CI** — qué linters, analizadores estáticos,
   frameworks de test y pipelines ya usa o piensa usar el proyecto. No asumir que existe
   un stack propio tipo `software_limpio` — muchos proyectos no tienen nada todavía.
4. **¿Hay frontend con UI relevante?** — si sí, el plan necesita el gate de diseño UX
   (prototipo aprobado antes de codear). Si es una API pura o un servicio backend, esta
   sección se omite.
5. **¿Hay infraestructura desplegable?** — contenedores, cloud, on-premise, o ninguna
   todavía. Determina si el plan incluye sección de CI/CD, empaquetado y "incrementos de
   infraestructura como ciudadanos de primera clase".
6. **Versionado** — Semantic Versioning es el default razonable, pero preguntar qué
   dispara cada componente (MAJOR/MINOR/PATCH) en este proyecto específico.
7. **Gestión de trabajo externa** — GitHub Issues, Jira, Trello, ninguna. Afecta la
   sección de convenciones de nomenclatura y el workflow de construcción.
8. **Registro de aprendizajes** — ¿el proyecto quiere un registro tipo bitácora de
   hallazgos (aprendizajes, fricciones, decisiones que cambiaron el proceso), separado de
   la retrospectiva de cierre de cada baseline? No todos los proyectos lo necesitan.
9. **UAT como procedimiento separado** — ¿los quality gates de código alcanzan, o el
   proyecto necesita un procedimiento explícito de pruebas de aceptación de punta a punta
   (con entornos propios, staging, capas de verificación)?

No convertir esto en un cuestionario rígido de nueve preguntas seguidas. Agrupar temas
relacionados, proponer un default razonable cuando sea obvio ("¿seguimos con Semantic
Versioning estándar, o hay algo distinto?") y dejar que el usuario corrija en vez de
partir de cero en cada pregunta.

### 3. Generar PLAN_CM_v1.md

Con los documentos de entrada y las respuestas de calibración, escribir
`PLAN_CM_v1.md` siguiendo la estructura de `references/plantilla-plan-cm.md`. Esa
plantilla es el esqueleto validado (basado en un plan de CM real ya probado en
producción), con las secciones específicas de metodología/arquitectura marcadas para
completar con lo que salió de la calibración — no copiar los ejemplos de la plantilla
tal cual.

Convenciones no negociables del documento final (aplican siempre, sin importar el
proyecto):

- Encabezado con estado documental: `vigente | histórico | evidencia | operativo |
  derivado | superseded`, fuente de verdad, última actualización.
- Jerarquía de fuentes de verdad explícita ante contradicción entre documentos.
- Taxonomía de Configuration Items con prefijos estables y no reutilizables.
- Definición precisa de cuándo abre y cierra una Baseline, y su estructura de archivo.
- CHANGELOG.md separado de la retrospectiva de baseline (Keep a Changelog + SemVer).
- Una tabla de Quality Gates por nivel (commit, PR/push, cierre de incremento, UAT,
  cierre de baseline) — cada fila dice si bloquea o solo advierte.
- Una sola tabla de convenciones de nomenclatura, sin duplicar patrones en otras
  secciones.

### 4. Ofrecer los documentos satélite

El plan de CM es política; el checklist y el workflow son la ejecución de esa política.
Preguntar si el usuario quiere generarlos ahora o más adelante:

- **`CHECKLIST-INSTALACION_v1.md`** — lista de herramientas y configuración a instalar
  antes de arrancar el primer incremento/sprint. Usar `references/plantilla-checklist-instalacion.md`.
- **`WORKFLOW-CONSTRUCCION_v1.md`** — procedimiento operativo de branching, PRs, ciclo
  por unidad de trabajo (US/historia/tarea) y ciclo de cierre de baseline. Usar
  `references/plantilla-workflow-construccion.md`.

Ambos derivan directamente de las decisiones ya tomadas en PLAN_CM_v1.md — no reabrir
la calibración, solo traducirla a procedimiento concreto.

## Convención de nombres

Todos los documentos de este skill siguen el patrón `_v1.md` de los skills anteriores
del laboratorio (RF_v1.md, RNF_v1.md, ARQ_v1.md) — versionable, consistente con el flujo
existente. Guardarlos junto a esos documentos (típicamente `docs/cm/` o equivalente en
la estructura del proyecto del usuario).

## Antes de entregar

Releer el documento generado y verificar que no quedó ninguna referencia a una
metodología, herramienta o convención que el usuario no confirmó en la calibración. Si
algo se completó con un default razonable sin haberlo preguntado explícitamente,
señalarlo al usuario como una suposición a validar, no darlo por aceptado en silencio.
