# Línea Base de Configuración — cuándo se cierra según el ciclo de vida

Fuente: `Matriz_Uso_Asistentes_por_Ciclo_de_Vida_8_1_x.xlsx` (PID 6266). A diferencia de 8.1.1 y
8.1.2, **8.1.3 no tiene un caso real completado** en el PID (no existe un `Casos/8.1.3/`) —
este documento reproduce la matriz de diseño real del proyecto, que sí es material fuente
legítimo, pero no un caso auditado de punta a punta. Tratar las líneas base generadas con esta
skill como el primer uso real de este diseño, no como la repetición de un patrón ya validado en
producción.

## Qué es una Línea Base y por qué es distinta del Listado de 8.1.1

El Listado de Ítems de Configuración (8.1.1) es el **catálogo acumulativo**: crece con cada ítem
nuevo o cada nueva versión de un ítem existente, y nunca se "cierra". La Línea Base (8.1.3) es un
**snapshot congelado**: un subconjunto de ese catálogo, con versiones específicas, que declara
"esto es lo que compone el SISTEMA SOFTWARE en este momento". Por eso el texto literal de la
cláusula dice "un **conjunto** de ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES" — no "el listado
completo".

Consecuencia de diseño (confirmada con el usuario): una Línea Base **no declara ítems nuevos**.
Solo puede referenciar `ID IC` que ya existen en el sobre de evidencia que generó
`iec62304-8-1-1-listado-items-configuracion` para el mismo proyecto. Si un ítem que debería
formar parte de la Línea Base todavía no está en ese listado, primero hay que darlo de alta ahí
-- esta skill no lo hace por su cuenta ni admite declarar un ítem "al vuelo".

## Cuándo cerrar una Línea Base, según el modelo de ciclo de vida del proyecto

| Ciclo de vida | Cuándo se emite una LB | Trigger típico | Evidencia mínima al cerrarla |
|---|---|---|---|
| **Incremental** | Al integrar un incremento que pasa a pruebas/formalización: LB-k. LB-0 de convenciones al inicio. Una LB por incremento integrado (no por cada build interno). | Rama/tag `inc-k` → job `cm:baseline` (exporta LMC + acta + changelog) | Tag/commit `inc-k`; LMC exportada (o enlace reproducible con hash de versión); Acta LB-k (1 página); Changelog entre tags |
| **Iterativo** | Al cerrar una iteración de referencia (A/B, benchmark, entrada a verificación): LB-n. También antes/después de refactors grandes (LB de resguardo). | Etiqueta `iter-n` cuando el build es referencia evaluable → `cm:baseline` | Tag `iter-n`; LMC snapshot; Acta LB-n; delta report opcional vs. iteración previa |
| **En V** | En cada gate formal: LB-ARQ (arquitectura), LB-VER (verificación), LB-PR (pre-release), LB-REL (release final) — cada una con alcance claro. | Al aprobar cada gate → tag (`ARQ`, `VER`, `PR`, `REL`) → `cm:baseline` + empaquetado | Tag del gate; LMC por alcance del gate; Acta del gate (1 página); vínculo a plan/casos de prueba relevantes |
| **Ágil (Scrum/Kanban)** | Al fin de sprint, solo si el incremento es potencialmente liberable o referencia regulatoria. Si hay release trains, baselinar por tren, no por cada sprint. | Marcar "Potentially Shippable" o crear `release/X.Y` → `cm:baseline` (o tag del tren) | Tag del sprint/release; LMC export/link reproducible; Acta LB (sprint o tren); changelog entre tags (release notes solo si hay publicación) |

## Qué campos captura esta skill por cada Línea Base

A partir de la tabla anterior, la "evidencia mínima" se traduce en estos campos (ver
`scripts/construir_evidencia_linea_base.py`):

- **ID LB** — identificador de la línea base (`LB-1`, `LB-ARQ`, `sprint-3`, `release/1.2`, lo que
  use el proyecto). Obligatorio y único dentro del proyecto -- no se puede reabrir ni sobrescribir
  una línea base con el mismo ID.
- **Fecha** — cuándo se cerró.
- **Disparador / Gate** — qué evento del ciclo de vida la originó (texto libre: "integración de
  incremento 2", "gate de verificación", "fin de sprint 5", etc.).
- **Tag o Commit (VCS)** — la referencia de control de versiones asociada, si existe.
- **Aprobado por** — quién firma el acta de la línea base (puede coincidir con el responsable de
  gestión de configuración del contexto, o ser otra persona del equipo).
- **Referencia de Acta** — dónde vive el acta de una página que documenta el congelamiento.

Y por cada ítem incluido en la línea base, se copian del Listado de 8.1.1 (no se vuelven a
preguntar): Nombre del IC, Tipo, Proceso, Versión, Ubicación -- exactamente como estaban
registrados en el momento de construir la línea base.

## Nota sobre changelog y automatización CI/CD

La matriz menciona un job `cm:baseline` que automatiza la exportación al cerrar una LB, y un
changelog generado desde el VCS (`git log` entre tags). Esta skill no automatiza ese job ni genera
el changelog -- eso es responsabilidad del pipeline CI/CD del proyecto. Lo que esta skill produce
es el registro auditable de que la línea base existió, qué contenía, y quién la aprobó, que es lo
que exige la subcláusula 8.1.3 en sí misma.
