# Plantilla — WORKFLOW-CONSTRUCCION_v1.md

Es el procedimiento operativo que ejecuta las decisiones de PLAN_CM_v1.md — branching,
tickets, ciclo por unidad de trabajo y ciclo de cierre de baseline. Usar la
terminología ya fijada en la calibración #1 (no mezclar "Sprint" y "US-IEDD" si el
proyecto eligió otra convención).

```markdown
# Workflow de Construcción — <Nombre del proyecto>

> Estado documental: vigente
> Fuente de verdad para: procedimiento operativo de branching, tickets y ciclo de trabajo
> Última actualización: <AAAA-MM-DD>
> Fuente normativa relacionada: `PLAN_CM_v1.md` (política) — este documento es el procedimiento que la ejecuta

---

## 1. Jerarquía de Trabajo

<Mismo diagrama que §13 de PLAN_CM_v1.md, con la terminología ya fijada.>

---

## 2. Gestión Administrativa (sistema externo, según calibración #7)

**División de responsabilidades:**

| Artefacto | Dónde vive | Propósito |
|---|---|---|
| <Issue/ticket externo> | <sistema externo> | Fuente de verdad del estado — qué hay que hacer, criterios de aceptación |
| <spec técnica> | Repositorio | Especificación de la unidad de trabajo, input de la implementación |

**Template de ticket/Issue:**

```markdown
## Descripción
Como <rol>, quiero <acción> para <valor>.

## Criterios de Aceptación
- [ ] ...

## Referencias
- <unidad de trabajo mayor>: ...
- <spec técnica, si existe>
```

---

## 3. Ciclo de Elaboración de la unidad de trabajo menor

```
1. Elaborar la lista de candidatas de la unidad de trabajo mayor en curso
2. Revisión y aprobación humana (con ajustes si corresponde)
3. Por cada unidad aprobada:
   a. Crear ticket/Issue → asignar a la unidad de trabajo mayor
   b. [CONDICIONAL — si toca frontend con gate UX activo]: consultar el diseño
      aprobado ANTES de escribir la spec técnica — comparar contra el código actual,
      incorporar gaps al scope o abrir una unidad de corrección previa
   c. Crear la spec técnica si el proyecto la requiere
4. La unidad queda en backlog hasta iniciar su ejecución
```

---

## 4. Branching **[CONDICIONAL — si el proyecto usa control de versiones con ramas]**

```
<rama principal>   ← baselines etiquetadas
  └── <rama de integración> ← recibe cambios de cada unidad de trabajo
        ├── feature/<slug>   ← una branch por unidad de trabajo
        └── fix/<slug>       ← correcciones
```

Reglas:
- <cada unidad de trabajo tiene su propia branch — merge/PR individual>
- <la rama de integración se mergea a la principal solo al cerrar una baseline>
- <convención de nombres de branch: idioma, mayúsculas/minúsculas, longitud>

**Commits:** <convención — ej. Conventional Commits u otra ya en uso>

---

## 5. Ciclo por unidad de trabajo menor

```
1. Crear branch desde la rama de integración
2. Ejecutar el trabajo (implementación, tests)
3. [AUTO] Quality gates de commit corren automáticamente (§10 de PLAN_CM_v1.md)
4. Commits siguiendo la convención de §4
5. Abrir PR/merge request hacia la rama de integración
   → Quality gate de PR corre (§10 de PLAN_CM_v1.md) — bloquea si corresponde
6. Merge — ticket/Issue se cierra
```

---

## 6. Ciclo por unidad de trabajo mayor (cierre de Baseline)

```
1. Todas las unidades menores mergeadas a la rama de integración
2. Verificar el DoD de la unidad de trabajo mayor (criterio observable de punta a punta)
2b. [CONDICIONAL — si hubo artefactos UX]: verificar que la implementación sigue el
    diseño aprobado; clasificar divergencias como gap y resolver antes de cerrar
3. [MANUAL] Correr las herramientas de análisis de cierre, si existen (§10 de PLAN_CM_v1.md)
4. Registrar en la Baseline activa (§7 de PLAN_CM_v1.md):
   → Inventario de Configuration Items nuevos
   → Métricas de cierre
   → Decisiones técnicas relevantes
5. Evaluar si corresponde un ciclo de ajuste (§12 de PLAN_CM_v1.md)
6. [CONDICIONAL] Si hay registro de aprendizajes activo (§9 de PLAN_CM_v1.md) y hubo
   hallazgos relevantes: documentarlos
7. [CONDICIONAL] Si hay UAT: clasificar y resolver hallazgos antes de continuar
8. Mini-retrospectiva: ¿qué funcionó? ¿qué ajustar?
9. Merge de la rama de integración a la principal
   → [CONDICIONAL] Si hay CI/CD: el merge/tag dispara el pipeline de build + deploy
10. Tag de versión (según §11 de PLAN_CM_v1.md) — cerrar la unidad de agrupación externa
11. Actualizar CHANGELOG.md
```

---

## 7. Quality Gates por Nivel

Ver tabla completa en `PLAN_CM_v1.md` §10. Resumen operativo de cuándo corre cada uno
en este workflow.
```
