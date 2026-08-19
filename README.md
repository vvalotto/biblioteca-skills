# biblioteca-skills

> Biblioteca personal de skills de Claude — Víctor Valotto.

Repositorio de respaldo y versionado de las skills que uso con Claude Code
y Claude en general. Cada carpeta bajo `skills/` es una skill completa
(`SKILL.md` + sus scripts, referencias y assets si los tiene), copiada tal
cual como corre hoy.

**Por qué existe:** algunas de estas skills viven solo en la nube (no
tienen un archivo local persistente en `~/.claude/skills/`), así que sin
este repo no había forma de tenerlas versionadas, respaldadas, ni de ver su
historial de cambios. Este repo es la fuente de verdad archivada — no
necesariamente la que Claude Code lee en tiempo de ejecución (eso sigue
siendo `~/.claude/skills/` para las locales, o la plataforma para las que
viven en la nube).

## Skills

### Ingeniería de software / DDD
- **arquitectura-referencia** — diseño colaborativo de arquitectura de referencia a partir de RF y RNF: drivers arquitectónicos, estilo, stack, mapa de módulos, ADRs.
- **atributos-calidad** — descubrimiento y priorización de requerimientos no funcionales mediante conversación estructurada.
- **elicitacion-rf** — elicitación colaborativa de requerimientos funcionales a partir de una idea o descripción libre.

### IEC 62304 — Gestión de configuración (línea PID 6266)
- **contextualizacion-proyecto** — capa de entrada compartida: releva el contexto de un proyecto (tipo de software, clasificación de riesgo, responsables, entorno técnico) una sola vez, reusable por el resto de las skills de cláusula.
- **iec62304-8-1-1-listado-items-configuracion** — asistente de cláusula 8.1.1.
- **iec62304-8-1-2-inventario-soup** — asistente de cláusula 8.1.2 (inventario SOUP).
- **iec62304-8-1-3-linea-base-configuracion** — asistente de cláusula 8.1.3 (línea base de configuración).
- **iec62304-salida-trazabilidad** — capa de salida: matrices/reportes de trazabilidad.
- **plan-cm** — generación del Plan de Gestión de Configuración.
- **gestion-cambios-iec62304-8-2** — asistente de cláusula 8.2 (gestión de cambios), orquesta 5 módulos sobre Jira. Analizada y usada como base del rediseño multi-agente en `agentes-lab/02_proyectos/asistente_gestion_cambios/`.

### Docencia (FIUNER)
- **cuestionario-multiple-choice** — genera cuestionarios de opción múltiple a partir de material de estudio, en modo docente o modo alumno.
- **despacho-hacienda** — genera despachos formales de la Comisión de Hacienda y Bienestar Universitario a partir de expedientes administrativos.

### Contenido y marca personal
- **escritura-valotto** — perfil editorial personal: material académico, contenido digital, escritura creativa (Sófocles, Catonizado).
- **marca-valotto** — identidad de marca personal ("Profundidad"): paleta, tipografías, símbolo VV, principios de voz.
- **libro-solid-maquetacion** — maquetación de la colección "SOLID Ilustrado".

## Estructura

```
skills-valotto/
└── skills/
    └── <nombre-skill>/
        ├── SKILL.md          ← siempre presente
        ├── scripts/          ← si la skill corre código
        ├── reference/         ← material de referencia que la skill consulta
        └── assets/             ← plantillas, fuentes, imágenes
```

## Relación con `~/.claude/skills/`

Este repo vive separado de `~/.claude/skills/` a propósito (no es un
symlink ni se sincroniza automáticamente). Las 5 skills que además existen
localmente (`arquitectura-referencia`, `atributos-calidad`,
`elicitacion-rf`, `escritura-valotto`, `marca-valotto`) se actualizan acá a
mano cuando cambian. Las 10 restantes viven solo en la nube — este repo es,
para ellas, la única copia versionada que existe.
