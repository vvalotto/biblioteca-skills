# CLAUDE.md

Guía para Claude Code (claude.ai/code) al trabajar en este repositorio.

## 1. Qué es este repo

`biblioteca-skills` (carpeta local: `skills-valotto`) es el archivo personal de skills de Claude de
Víctor Valotto: un **repo de respaldo y versionado, no un lugar de ejecución**. Cada carpeta bajo
`skills/` es una skill completa, copiada tal cual de donde corre.

- Claude nunca lee este repo en tiempo de ejecución. Los cambios hechos acá no tienen efecto en
  ningún lado hasta que se copien manualmente a `~/.claude/skills/` o a la skill de la nube.
- La copia en ejecución (nube o local) es la fuente de verdad y suele ser la más nueva. La
  sincronización va en sentido **entorno → repo**.
- 17 skills. Cinco existen además en local (`arquitectura-referencia`, `atributos-calidad`,
  `elicitacion-rf`, `escritura-valotto`, `marca-valotto`); las otras doce viven solo en la nube,
  así que este repo es su única copia versionada.
- No hay herramientas de build, lint ni tests. Es Markdown más unos pocos scripts de Python
  independientes, que se ejecutan a mano según el uso documentado en español al inicio de cada
  script.

## 2. Estructura

```
skills/
└── <nombre-skill>/
    ├── SKILL.md      ← siempre presente: frontmatter YAML (name, description) + instrucciones
    ├── README.md     ← resumen para humanos (falta en las dos skills más nuevas)
    ├── scripts/      ← scripts de Python independientes que la skill ejecuta
    ├── reference/    ← material de consulta (algunas skills usan `references/`; respetar el nombre de cada una)
    └── assets/       ← plantillas, fuentes, imágenes con las que se produce el resultado
```

La `description` del frontmatter es el texto con el que Claude decide si activa la skill. Lista las
frases gatillo (mayormente en español) y el artefacto exacto que produce. Si cambiás el propósito o
la salida de una skill, actualizá también la `description`.

## 3. Catálogo de skills

| Grupo | Skills |
|---|---|
| Ingeniería de software / DDD | `elicitacion-rf` → `atributos-calidad` → `arquitectura-referencia` → `plan-cm` |
| IEC 62304 — gestión de configuración | `contextualizacion-proyecto`, `iec62304-8-1-1-listado-items-configuracion`, `iec62304-8-1-2-inventario-soup`, `iec62304-8-1-3-linea-base-configuracion`, `gestion-cambios-iec62304-8-2`, `iec62304-salida-trazabilidad` |
| Docencia / FIUNER | `despacho-hacienda`, `despacho-comision-ensenanza`, `cuestionario-multiple-choice` |
| Contenido y marca personal | `escritura-valotto`, `marca-valotto`, `libro-solid-maquetacion` |
| Apnea | `vigilancia-cientifica-apnea` |

La mayoría de las skills son independientes. Dos grupos tienen acoplamiento real:

### Pipeline IEC 62304 (PID 6266)

```
contextualizacion-proyecto ──► contexto_<slug>.json
                                      │
        ┌─────────────────────────────┼──────────────────────────┐
        ▼                             ▼                          ▼
 8-1-1 listado IC            8-1-2 inventario SOUP      8-1-3 línea base
        │  (+ gestion-cambios 8-2, orquesta 5 submódulos sobre Jira)
        └──────────────► sobre de evidencia (tabla genérica) ◄───┘
                                      ▼
                       iec62304-salida-trazabilidad
              (.xlsx final + mapa de trazabilidad del capítulo 8)
```

1. `contextualizacion-proyecto` es la capa de entrada compartida. Crea
   `contexto_<slug-del-proyecto>.json` (con `scripts/gestionar_contexto.py`), reproduciendo las 6
   secciones del formulario original del PID 6266.
2. Las skills de cláusula exigen que ya exista un `contexto_*.json` (pasado explícitamente o
   encontrado en el directorio de trabajo) y se niegan a avanzar mientras la clasificación de
   riesgo sea "Aún no definida". Cada una produce un sobre de evidencia; ninguna genera el
   artefacto final.
3. `iec62304-salida-trazabilidad` es la única skill que convierte los sobres en artefactos finales
   y actualiza el mapa de trazabilidad.
4. `plan-cm` referencia ese mismo pipeline desde el lado del Plan de Gestión de Configuración.
5. `gestion-cambios-iec62304-8-2` fue la base de un rediseño multi-agente que vive fuera de este
   repo, en `agentes-lab/02_proyectos/asistente_gestion_cambios/`.

**Antes de modificar cualquier skill de esta cadena, verificá si cambió el formato de
`contexto_*.json` o la forma del sobre de evidencia**: las demás skills dependen de ambos.

### Acoplamiento de marca

`marca-valotto` y `libro-solid-maquetacion` comparten paleta y tipografía. Revisá ambas cuando
toques cualquiera de las dos. `escritura-valotto` v1.1 también incorpora la lógica de
antifragilidad de la marca, así que un cambio en el concepto de marca de `marca-valotto` puede
requerir un cambio equivalente ahí.

## 4. Tareas comunes

**Sincronizar una skill que cambió en el entorno**
1. Copiá la carpeta completa de la skill sobre `skills/<nombre>/`, no solo `SKILL.md` (los
   scripts, referencias y assets también pueden cambiar).
2. Compará antes de sobrescribir: `diff -r` o hashes por archivo, para saber qué cambió de verdad.
3. Actualizá el `README.md` de la skill y la fila del `README.md` raíz si cambió su propósito o
   su salida.

**Agregar una skill nueva**
1. Creá `skills/<nombre-en-kebab-case>/SKILL.md` con `name` y `description` en el frontmatter.
2. Agregá un `README.md` siguiendo el modelo de uno existente (ver `skills/plan-cm/README.md`:
   cuándo se activa, entradas, salidas, relación con otras skills, archivos).
3. Sumala al `README.md` raíz (tabla del grupo y conteo de estado) y al catálogo de arriba.

**Verificar que el repo coincide con el entorno**
Calculá el hash de cada archivo bajo `skills/` (excluyendo `README.md` y `.DS_Store`) y compará con
las skills instaladas. Diferencias esperadas: solo los `README.md` por skill, que existen únicamente
acá.

## 5. Convenciones

- Nombres de skills en kebab-case. Contenido y frases gatillo en español (voseo rioplatense).
- Mantené `SKILL.md` enfocado; el material extenso va a `reference/` o `references/`.
- Prefijos de commit: `feat:` (skill nueva), `fix:`, `docs:`. No hagas commit ni push si no te lo
  piden.
- Nunca des por hecho que una skill editada acá ya está en uso: aclará explícitamente que todavía
  hay que copiarla de vuelta al lugar donde corre.
