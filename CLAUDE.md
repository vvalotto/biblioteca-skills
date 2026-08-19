# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

`skills-valotto` is Víctor Valotto's personal archive of Claude skills — a backup/versioning
repo, not a runtime location. Each folder under `skills/` is a complete skill
(`SKILL.md` + its `scripts/`, `reference/` and `assets/` if present), copied as-is from where
it actually runs.

Some skills exist only in the cloud (no persistent local file in `~/.claude/skills/`); for
those, this repo is their *only* versioned copy. Five skills also exist locally
(`arquitectura-referencia`, `atributos-calidad`, `elicitacion-rf`, `escritura-valotto`,
`marca-valotto`) and are updated here by hand when they change elsewhere. This repo is never
read by Claude Code at runtime — it is archival. Don't assume changes made here take effect
anywhere until they're manually copied back to `~/.claude/skills/` or the cloud skill.

There is no build, lint, or test tooling in this repo — it's Markdown + a handful of
standalone Python scripts, each invoked manually per its own docstring (`python3
<script>.py --help`-style usage is documented at the top of each script, in Spanish).

## Structure

```
skills-valotto/
└── skills/
    └── <skill-name>/
        ├── SKILL.md      ← always present; YAML frontmatter (name, description) + instructions
        ├── scripts/      ← standalone Python scripts the skill shells out to
        ├── reference/    ← reference material the skill consults (schemas, glossaries, examples)
        └── assets/       ← templates, fonts, images the skill produces output from
```

`SKILL.md` frontmatter `description` is the activation trigger text future Claude instances
match against — it lists the trigger phrases (mostly Spanish) and the exact artifact the skill
produces. When editing a skill's purpose or output, update `description` to match, since it's
what determines whether the skill gets invoked at all.

## Skill groups and their coupling

Most skills are independent, but the **IEC 62304 configuration-management line** (PID 6266) is
a pipeline with a real dependency contract between skills — this is the one part of the repo
that requires reading multiple skills together to understand:

1. **`contextualizacion-proyecto`** is the shared entry layer. It creates
   `contexto_<project-slug>.json` (via `scripts/gestionar_contexto.py`), reproducing the 6
   sections of the original PID 6266 form. Every other clause skill in this group reads that
   file instead of re-asking the same questions.
2. **Clause skills** (`iec62304-8-1-1-listado-items-configuracion`,
   `iec62304-8-1-2-inventario-soup`, `iec62304-8-1-3-linea-base-configuracion`,
   `gestion-cambios-iec62304-8-2`) each require that a `contexto_*.json` already exists (passed
   explicitly or found in the working directory) and refuse to proceed if risk classification
   is still "Aún no definida". Each produces a generic tabular "evidence envelope" for its
   subclause — it does **not** render the final artifact itself.
3. **`iec62304-salida-trazabilidad`** is the shared output layer: it's the only skill that
   turns those evidence envelopes into final artifacts (e.g. `.xlsx`) and updates the
   project's traceability map across chapter 8.
4. **`plan-cm`** generates the overall Configuration Management Plan, referencing this same
   pipeline.
5. **`gestion-cambios-iec62304-8-2`** additionally orchestrates 5 sub-modules over Jira for
   change control (8.2.1–8.2.4); it was analyzed as the basis for a multi-agent redesign living
   outside this repo, in `agentes-lab/02_proyectos/asistente_gestion_cambios/`.

When modifying one skill in this chain, check whether the contract file format
(`contexto_*.json`) or the evidence-envelope shape it hands off changed — other skills in the
group depend on both.

The remaining skills are standalone, grouped by domain: software architecture/DDD
(`arquitectura-referencia`, `atributos-calidad`, `elicitacion-rf`), teaching/FIUNER
(`cuestionario-multiple-choice`, `despacho-hacienda`), and personal content/brand
(`escritura-valotto`, `marca-valotto`, `libro-solid-maquetacion` — the latter shares palette
and typography with `marca-valotto`, so check both when touching either).
