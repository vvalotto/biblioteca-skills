# plan-cm

Genera un Plan de Gestión de Configuración (CM) para un producto de software, a partir de los
documentos ya elaborados por el resto del flujo de ingeniería de este repo. El flujo es
socrático, no un formulario: primero lee lo que ya existe, calibra por conversación lo que falta
(metodología, estilo arquitectónico, stack de herramientas de calidad/CI, versionado, gestión de
trabajo externa, etc.), y recién entonces escribe el documento — nunca asume metodología o stack
por defecto.

## Cuándo se activa

Cuando el usuario quiere definir baselines, Configuration Items, jerarquía de fuentes de verdad,
quality gates, versionado, changelog, checklist de instalación o workflow de construcción de un
proyecto de software.

## Entradas

- `RF_v1.md`, `RNF_v1.md`, `ARQ_v1.md` y `PLAN_v1.md` del proyecto, si existen (producidos por
  [`elicitacion-rf`](../elicitacion-rf/), [`atributos-calidad`](../atributos-calidad/) y
  [`arquitectura-referencia`](../arquitectura-referencia/)).
- Respuestas del usuario a la calibración socrática (ver `references/preguntas-calibracion.md`)
  para lo que no se pudo inferir de esos documentos.

## Salidas

- `PLAN_CM_v1.md` — plan de gestión de configuración: taxonomía de Configuration Items,
  baselines, quality gates, versionado (SemVer), convenciones de nomenclatura.
- Opcionalmente `CHECKLIST-INSTALACION_v1.md` y `WORKFLOW-CONSTRUCCION_v1.md` (documentos
  satélite, ejecución de la política del plan).

Se guardan junto al resto de los documentos `_v1.md` del proyecto (típicamente `docs/cm/`).

## Relación con otras skills

Es el último eslabón del flujo de ingeniería de software / DDD de este repo:
[`elicitacion-rf`](../elicitacion-rf/) → [`atributos-calidad`](../atributos-calidad/) →
[`arquitectura-referencia`](../arquitectura-referencia/) → **plan-cm**.

## Archivos

- `SKILL.md` — instrucciones completas para Claude.
- `references/preguntas-calibracion.md` — catálogo de preguntas de calibración con el
  razonamiento detrás de cada una.
- `references/plantilla-plan-cm.md` — esqueleto validado del plan de CM.
- `references/plantilla-checklist-instalacion.md`, `references/plantilla-workflow-construccion.md`
  — plantillas de los documentos satélite.
