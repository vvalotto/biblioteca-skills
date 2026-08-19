# Plantilla — PLAN_CM_v1.md

Esqueleto validado (adaptado de un plan de CM real en producción). Las secciones
marcadas **[CONDICIONAL]** solo se incluyen según las respuestas de calibración
(ver `preguntas-calibracion.md`). Todo lo escrito entre `< >` se completa con lo que
salió de la conversación — no dejar los ejemplos del proyecto de referencia.

```markdown
# Plan de Gestión de Configuración (CM) — <Nombre del proyecto>

> Estado documental: vigente
> Fuente de verdad para: estructura de CM, baselines, jerarquía documental y quality gates
> Última actualización: <AAAA-MM-DD>

---

## 1. Propósito

<Qué gestiona este plan: Configuration Items, baselines, jerarquía de autoridad
documental, quality gates por nivel, y cómo se capitaliza el aprendizaje generado
durante el desarrollo. Una frase final: "ante duda operativa sobre cómo se hace algo en
<proyecto>, este documento manda".>

---

## 2. Estructura del proyecto

<Árbol de carpetas real del repo, con un comentario breve por carpeta relevante para
CM: dónde viven baselines, ADRs, specs, trazabilidad, reportes de calidad, tests.>

**Regla de documentos de entrada vs. derivados:** <qué documentos son de entrada
(elicitación, aprendizajes — no se corrigen retroactivamente) y cuáles son derivados
(se actualizan cuando cambia una decisión ratificada).>

---

## 3. Estructura de código y reglas de capas

<Según la respuesta de calibración #2. Si es hexagonal/Clean/layered/microservicios,
describir las capas reales del proyecto y las reglas de import entre ellas. Si el
proyecto usa alguna herramienta de análisis arquitectónico, incluir el mapeo de
nombres de capas que esa herramienta necesita.>

---

## 4. Frontend — estructura y quality gates **[CONDICIONAL — solo si hay UI]**

<Si el proyecto tiene frontend: su propio gate de calidad (linter, tests), su propio
prefijo de Configuration Item, y la regla de clasificación de hallazgos (¿un hallazgo
de UI es siempre track informal, o puede tocar lógica de dominio y requerir track
formal? — definir el criterio de pivote.)>

---

## 5. Diseño UX — gate obligatorio antes de implementar frontend **[CONDICIONAL]**

<Solo si hay frontend con UI relevante. Proceso: prototipo navegable → validación
humana → iteración → spec formal → aprobación → implementación. Motivar por qué existe
este gate si hay un incidente o riesgo concreto que lo justifique; si no lo hay
todavía, dejarlo como prevención explícita, no como formalismo.>

---

## 6. Jerarquía de fuentes de verdad documental

<Tabla: ante contradicción entre documentos, qué manda. Ejemplo de orden de
precedencia — adaptar a los documentos reales del proyecto:>

```
Código y tests  >  Baselines  >  ADRs  >  Matriz de trazabilidad  >  <otros>
```

**Convención de estado documental (obligatoria en cada documento del proyecto):**

```md
> Estado documental: vigente | histórico | evidencia | operativo | derivado | superseded
> Fuente de verdad para: <tema>          (solo si vigente)
> Conservado como evidencia de: <qué>     (solo si histórico/evidencia)
> Última actualización: AAAA-MM-DD
```

**Template de ADR (si el proyecto usa ADRs):**

```markdown
# ADR-NNN — <Título de la decisión>

**Estado:** Propuesto / Aceptado / Superseded
**Fecha:** AAAA-MM-DD

## Contexto
## Opciones Consideradas
## Decisión
## Justificación
## Impacto en Configuración
## Consecuencias
```

La sección "Impacto en Configuración" lista qué archivos del proyecto deben
actualizarse como consecuencia de la decisión (configuración de dependencias,
variables de entorno, infraestructura como código). Un ADR de stack sin esta sección
queda incompleto: la decisión se documenta pero el código real puede divergir sin que
nadie lo note.

**Estados normalizados de la matriz de trazabilidad (si existe):**

<Definir 3-5 estados sin ambigüedad — ej. Planificado / Especificado / Implementado /
Validado — y qué certifica cada uno.>

---

## 7. Configuration Items (CI) y Baselines

**Qué es un CI:** <definición para este proyecto — típicamente cualquier artefacto
versionado que el CM debe rastrear: código, config, test, decisión, documento,
componente. Prefijos estables por tipo, no reutilizables:>

| Prefijo | Tipo |
|---|---|
| `CI-D##` | Documento / decisión |
| `CI-C##` | Código |
| `CI-F##` | Frontend (si aplica) |
| `CI-T##` | Herramienta / configuración |

**Cuándo se abre/cierra una Baseline:** <momento de apertura (típicamente Fase 0 /
inicio) y de cierre (fin de cada unidad de trabajo mayor — según la terminología de
calibración #1). El cierre de baseline coincide con un tag de versión.>

**Estructura del archivo de Baseline:**

```markdown
# BL-NNN — <Nombre de la unidad de trabajo>

| Campo | Valor |
|-------|-------|
| Tipo | Fundacional / <unidad de trabajo> |
| Fecha apertura | AAAA-MM-DD |
| Fecha cierre | AAAA-MM-DD |
| Tag inicial | ... |
| Tag cierre | ... |
| Estado | Completado / En curso |
| DoD | <criterio verificable de cierre> |

## Descripción
## Inventario de Configuration Items
## Métricas al cerrar
## Decisiones técnicas relevantes
## Retrospectiva
### ¿Qué funcionó?
### ¿Qué fue más difícil de lo esperado?
### ¿Qué ajustar en la próxima unidad de trabajo?
```

**CHANGELOG.md:** distinto de la retrospectiva de baseline — la retrospectiva es
interna/técnica, el CHANGELOG es de cara a quien usa o lee el proyecto desde afuera.
Formato [Keep a Changelog](https://keepachangelog.com/es/1.0.0/) + versionado definido
en §11. Se actualiza al cerrar cada unidad de trabajo mayor, no commit a commit.

---

## 8. Gestión de cambios — decisión explícita

<Decidir explícitamente si existe un registro de cambios separado de la baseline, o si
las "Decisiones técnicas relevantes" de cada baseline alcanzan. No crear estructura
"por si acaso" — si surge la necesidad real más adelante, se reabre esta decisión.>

---

## 9. Registro de aprendizajes **[CONDICIONAL — según calibración #8]**

<Solo si el proyecto lo quiere. Carpeta separada de la retrospectiva de baseline,
numeración secuencial única para todo el proyecto, plantilla de hallazgo puntual con
contexto, análisis y aprendizajes accionables.>

---

## 10. Quality Gates por nivel

| Nivel | Herramienta | Modo | Bloquea |
|---|---|---|---|
| <cada commit> | <herramienta> | Automático/Manual | Sí/No |
| <cada PR/push> | <herramienta> | Automático/Manual | Sí/No |
| <cierre de unidad de trabajo> | <herramienta> | Manual | Sí/No |
| <UAT, si aplica> | <procedimiento> | Manual | Sí/No |
| <cierre de baseline> | <herramienta de análisis, si existe> | Manual | Informa, no bloquea |

<Completar según calibración #3. Si el proyecto no tiene todavía alguna de estas
herramientas, decirlo explícitamente en vez de dejar la fila con una herramienta
inventada — puede ser una fila "a definir" con nota de que se resuelve en el checklist
de instalación.>

---

## 11. Versionado, Entregas y Builds **[CONDICIONAL — sección de builds solo si hay infraestructura desplegable]**

**Versionado (según calibración #6):**

| Componente | Dispara en | Ejemplo |
|---|---|---|
| MAJOR | <qué dispara este proyecto> | |
| MINOR | <qué dispara este proyecto> | |
| PATCH | <qué dispara este proyecto> | |

**Entregas — baseline interna vs. release desplegado (si hay infraestructura):**
<distinguir explícitamente el cierre de CM (tag + inventario) del release
efectivamente corriendo en el entorno de destino — no son automáticamente lo mismo.>

**Incrementos de infraestructura como ciudadanos de primera clase (si aplica):**
<el despliegue y CI/CD no son tarea implícita de cierre — tienen su propio DoD, igual
que cualquier otra unidad de trabajo.>

**CI/CD (si aplica):** <pipeline: qué corre en cada push/PR, qué corre solo en
merge/tag a la rama principal.>

**Empaquetado (si aplica):** <convención de build — Dockerfile multi-stage u otra.>

---

## 12. Ajuste técnico y documental antes de cerrar una baseline

<Ciclo corto de barrido de consistencia documental antes de arrancar la siguiente
unidad de trabajo — qué se revisa (arquitectura vs. código real, documentos
desactualizados, trazabilidad sin cerrar). Nombrarlo si el proyecto ya tiene una
convención para esto (ej. "SP-ADJ"), o proponer un nombre simple si no.>

---

## 13. Jerarquía de trabajo

<Diagrama de la jerarquía completa, usando la terminología de calibración #1 —
unidad mayor → Baseline + tag, unidad menor → historia/tarea → Issue/ticket.>

---

## 14. Convenciones de nomenclatura

<Una sola tabla con todos los patrones de nombres: baseline, CI, ADR, spec, branch de
feature, branch de fix, commit. No duplicar patrones en otras secciones — esta tabla
es la única fuente.>

---

## 15. Herramientas requeridas

El detalle completo de instalación vive en `CHECKLIST-INSTALACION_v1.md` — no se
duplica aquí.

---

## 16. Próximo paso

<Con el plan de CM (y, si corresponden, el checklist de instalación y el workflow de
construcción) ya definidos, cuál es el siguiente paso concreto del proyecto.>
```
