# biblioteca-skills

> Biblioteca personal de skills de Claude — Víctor Valotto.

Repositorio de respaldo y versionado de las skills que uso con Claude Code y Claude en general.
Cada carpeta bajo `skills/` es una skill completa (`SKILL.md` + scripts, referencias y assets si
los tiene), copiada tal cual como corre hoy.

**Por qué existe:** muchas de estas skills viven solo en la nube (no tienen un archivo local
persistente en `~/.claude/skills/`), así que sin este repo no había forma de versionarlas,
respaldarlas ni ver su historial de cambios. Este repo es la copia archivada, **no** la que
Claude lee en tiempo de ejecución: eso sigue siendo `~/.claude/skills/` (las locales) o la
plataforma (las de la nube).

**Estado:** 17 skills · última sincronización con el entorno: diciembre 2026.

## Skills

### Ingeniería de software / DDD
| Skill | Qué hace |
|---|---|
| [`elicitacion-rf`](skills/elicitacion-rf/) | Elicitación colaborativa de requerimientos funcionales → `RF_v1.md` |
| [`atributos-calidad`](skills/atributos-calidad/) | Descubrimiento y priorización de requerimientos no funcionales → `RNF_v1.md` |
| [`arquitectura-referencia`](skills/arquitectura-referencia/) | Arquitectura de referencia a partir de RF y RNF: drivers, estilo, stack, módulos y ADRs → `ARQ_v1.md` |
| [`plan-cm`](skills/plan-cm/) | Plan de Gestión de Configuración → `PLAN_CM_v1.md` (+ checklist de instalación y workflow de construcción) |

Flujo: `elicitacion-rf` → `atributos-calidad` → `arquitectura-referencia` → `plan-cm`.

### IEC 62304 — Gestión de configuración (línea PID 6266)
| Skill | Rol en el pipeline |
|---|---|
| [`contextualizacion-proyecto`](skills/contextualizacion-proyecto/) | **Entrada compartida:** releva el contexto del proyecto una sola vez (`contexto_*.json`) |
| [`iec62304-8-1-1-listado-items-configuracion`](skills/iec62304-8-1-1-listado-items-configuracion/) | Cláusula 8.1.1 — ítems de configuración |
| [`iec62304-8-1-2-inventario-soup`](skills/iec62304-8-1-2-inventario-soup/) | Cláusula 8.1.2 — inventario SOUP |
| [`iec62304-8-1-3-linea-base-configuracion`](skills/iec62304-8-1-3-linea-base-configuracion/) | Cláusula 8.1.3 — líneas base de configuración |
| [`gestion-cambios-iec62304-8-2`](skills/gestion-cambios-iec62304-8-2/) | Cláusula 8.2 — control de cambios; orquesta 5 módulos sobre Jira |
| [`iec62304-salida-trazabilidad`](skills/iec62304-salida-trazabilidad/) | **Salida compartida:** genera el `.xlsx` final y la matriz de trazabilidad del capítulo 8 |

Las skills de cláusula no generan el artefacto final: entregan un "sobre de evidencia" que
transforma `iec62304-salida-trazabilidad`. `gestion-cambios-iec62304-8-2` fue la base del rediseño
multi-agente en `agentes-lab/02_proyectos/asistente_gestion_cambios/` (fuera de este repo).

### Docencia y gestión (FIUNER)
| Skill | Qué hace |
|---|---|
| [`despacho-hacienda`](skills/despacho-hacienda/) | Despachos de la Comisión de Hacienda y Bienestar Universitario a partir de expedientes |
| [`despacho-comision-ensenanza`](skills/despacho-comision-ensenanza/) | Borradores de despacho de la Comisión de Enseñanza (Visto / Considerando / Propone / Firmantes), con alertas para el revisor |
| [`cuestionario-multiple-choice`](skills/cuestionario-multiple-choice/) | Cuestionarios de opción múltiple a partir de material de estudio (modo docente o alumno) |

### Contenido y marca personal
| Skill | Qué hace |
|---|---|
| [`escritura-valotto`](skills/escritura-valotto/) | Perfil editorial: material académico, contenido digital y escritura creativa (Sófocles, Catonizado) |
| [`marca-valotto`](skills/marca-valotto/) | Identidad de marca bajo el concepto raíz **Antifragilidad** (cuatro pilares): paleta, tipografías, símbolo VV, voz |
| [`libro-solid-maquetacion`](skills/libro-solid-maquetacion/) | Maquetación A4 de la colección "SOLID Ilustrado" y plantilla Word con la identidad de marca |

`marca-valotto` y `libro-solid-maquetacion` comparten paleta y tipografía.

### Apnea
| Skill | Qué hace |
|---|---|
| [`vigilancia-cientifica-apnea`](skills/vigilancia-cientifica-apnea/) | Busca, verifica, gradúa y resume evidencia nueva sobre apnea y freediving (DNF/DBF/Master) |

## Estructura

```
biblioteca-skills/
├── CLAUDE.md             ← guía para Claude Code
├── README.md             ← este archivo
└── skills/
    └── <nombre-skill>/
        ├── SKILL.md      ← siempre presente (frontmatter + instrucciones)
        ├── README.md     ← resumen humano de la skill (falta en 2 skills nuevas)
        ├── scripts/      ← si la skill corre código
        ├── reference/    ← material de consulta (algunas skills usan `references/`)
        └── assets/       ← plantillas, fuentes, imágenes
```

## Relación con `~/.claude/skills/`

Este repo vive separado de `~/.claude/skills/` a propósito: no es un symlink ni se sincroniza
automáticamente. Cinco skills existen además en local (`arquitectura-referencia`,
`atributos-calidad`, `elicitacion-rf`, `escritura-valotto`, `marca-valotto`); las otras doce
viven solo en la nube y este repo es su única copia versionada.

## Cómo mantenerlo al día

1. Cuando una skill cambia en el entorno, copiar su carpeta completa a `skills/<nombre>/`.
2. Si cambió su propósito o salida, actualizar la fila de este README y el `README.md` de la skill.
3. Si es una skill nueva, agregarla a la tabla de su grupo y al conteo de "Estado".
4. Commit con prefijo `feat:` (skill nueva), `fix:` o `docs:`.
