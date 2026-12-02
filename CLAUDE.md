# CLAUDE.md

Guidance for Claude Code (claude.ai/code) when working in this repository.

## 1. What this repo is

`biblioteca-skills` (local folder: `skills-valotto`) is Víctor Valotto's personal archive of Claude
skills — a **backup/versioning repo, not a runtime location**. Each folder under `skills/` is a
complete skill, copied as-is from where it actually runs.

- This repo is never read by Claude at runtime. Changes made here take effect nowhere until they
  are manually copied back to `~/.claude/skills/` or to the cloud skill.
- The running copy (cloud or local) is the source of truth and is usually newer. Sync direction is
  **environment → repo**.
- 17 skills. Five also exist locally (`arquitectura-referencia`, `atributos-calidad`,
  `elicitacion-rf`, `escritura-valotto`, `marca-valotto`); the other twelve live only in the cloud,
  so this repo is their only versioned copy.
- No build, lint or test tooling. It is Markdown plus a few standalone Python scripts, each run
  manually per the usage documented in Spanish at the top of the script.

## 2. Layout

```
skills/
└── <skill-name>/
    ├── SKILL.md      ← always present: YAML frontmatter (name, description) + instructions
    ├── README.md     ← human-readable summary (missing for the two newest skills)
    ├── scripts/      ← standalone Python scripts the skill shells out to
    ├── reference/    ← consulted material (some skills use `references/`; keep each skill's own name)
    └── assets/       ← templates, fonts, images used to produce output
```

The frontmatter `description` is the text Claude matches to decide whether to activate the skill.
It lists the trigger phrases (mostly Spanish) and the exact artifact produced. If you change a
skill's purpose or output, update `description` too.

## 3. Skill catalog

| Group | Skills |
|---|---|
| Software engineering / DDD | `elicitacion-rf` → `atributos-calidad` → `arquitectura-referencia` → `plan-cm` |
| IEC 62304 configuration management | `contextualizacion-proyecto`, `iec62304-8-1-1-listado-items-configuracion`, `iec62304-8-1-2-inventario-soup`, `iec62304-8-1-3-linea-base-configuracion`, `gestion-cambios-iec62304-8-2`, `iec62304-salida-trazabilidad` |
| Teaching / FIUNER | `despacho-hacienda`, `despacho-comision-ensenanza`, `cuestionario-multiple-choice` |
| Personal content and brand | `escritura-valotto`, `marca-valotto`, `libro-solid-maquetacion` |
| Apnea | `vigilancia-cientifica-apnea` |

Most skills are independent. Two groups have real coupling:

### IEC 62304 pipeline (PID 6266)

```
contextualizacion-proyecto ──► contexto_<slug>.json
                                      │
        ┌─────────────────────────────┼──────────────────────────┐
        ▼                             ▼                          ▼
 8-1-1 listado IC            8-1-2 inventario SOUP      8-1-3 línea base
        │  (+ gestion-cambios 8-2, orchestrates 5 sub-modules over Jira)
        └──────────────► evidence envelope (generic table) ◄─────┘
                                      ▼
                       iec62304-salida-trazabilidad
                  (final .xlsx + chapter-8 traceability map)
```

1. `contextualizacion-proyecto` is the shared entry layer. It creates `contexto_<project-slug>.json`
   (via `scripts/gestionar_contexto.py`), reproducing the 6 sections of the original PID 6266 form.
2. Clause skills require an existing `contexto_*.json` (passed explicitly or found in the working
   directory) and refuse to proceed while risk classification is "Aún no definida". Each produces an
   evidence envelope; none renders the final artifact.
3. `iec62304-salida-trazabilidad` is the only skill that turns envelopes into final artifacts and
   updates the traceability map.
4. `plan-cm` references the same pipeline from the Configuration Management Plan side.
5. `gestion-cambios-iec62304-8-2` was the basis for a multi-agent redesign that lives outside this
   repo, in `agentes-lab/02_proyectos/asistente_gestion_cambios/`.

**Before changing any skill in this chain, check whether the `contexto_*.json` format or the
evidence-envelope shape changed** — the other skills depend on both.

### Brand coupling

`marca-valotto` and `libro-solid-maquetacion` share palette and typography. Check both when
touching either. `escritura-valotto` v1.1 also incorporates the brand's antifragility logic, so a
change to the brand concept in `marca-valotto` may require a matching change there.

## 4. Common tasks

**Sync a changed skill from the environment**
1. Copy the whole skill folder over `skills/<name>/`, not only `SKILL.md` (scripts, references and
   assets can change too).
2. Compare before overwriting: `diff -r` or per-file hashes, so you know what actually changed.
3. Update the skill's `README.md` and the row in the root `README.md` if its purpose or output
   changed.

**Add a new skill**
1. Create `skills/<kebab-case-name>/SKILL.md` with frontmatter `name` and `description`.
2. Add a `README.md` modelled on an existing one (see `skills/plan-cm/README.md`: when it
   activates, inputs, outputs, relation to other skills, files).
3. Add it to the root `README.md` (group table and status count) and to the catalog above.

**Verify the repo matches the environment**
Hash every file under `skills/` (excluding `README.md` and `.DS_Store`) and compare against the
installed skills. Expected differences: only the per-skill `README.md` files, which exist only here.

## 5. Conventions

- Skill names: kebab-case. Content and trigger phrases: Spanish (rioplatense voseo).
- Keep `SKILL.md` focused; push long material into `reference/` or `references/`.
- Commit prefixes: `feat:` (new skill), `fix:`, `docs:`. Do not commit or push unless asked.
- Never edit a skill here and assume it is live: say explicitly that it still needs to be copied
  back to the running location.
