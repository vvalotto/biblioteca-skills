# arquitectura-referencia

Diseño colaborativo de arquitectura de referencia a partir de requerimientos funcionales (RF) y
atributos de calidad (RNF). Claude actúa como un arquitecto de software que facilita decisiones
— no las toma unilateralmente — guiando al usuario por seis fases: drivers arquitectónicos,
estilo arquitectónico, decisiones de stack, aspectos transversales, compromisos/ítems abiertos y
validación del borrador.

## Cuándo se activa

Cuando el usuario quiere definir la arquitectura del sistema, elegir patrones arquitectónicos,
tomar decisiones de stack tecnológico, generar ADRs, o avanzar desde el RNF hacia el diseño de
alto nivel.

## Entradas

- `RF_v1.md` y `RNF_v1.md` del proyecto (producidos por [`elicitacion-rf`](../elicitacion-rf/) y
  [`atributos-calidad`](../atributos-calidad/)), si existen.
- Si no existen, una descripción breve del sistema dada por el usuario.

## Salidas

- `ARQ_v1.md` — drivers arquitectónicos, estilo elegido, mapa de módulos, stack tecnológico,
  aspectos transversales, compromisos e ítems abiertos.
- Stubs de ADR (Architecture Decision Record) por cada decisión significativa.

Se guarda junto al `RF_v1.md` y `RNF_v1.md` del proyecto.

## Relación con otras skills

Continúa el flujo `elicitacion-rf` → `atributos-calidad` → **arquitectura-referencia** →
[`plan-cm`](../plan-cm/) (que además de RF/RNF lee `ARQ_v1.md` para el Plan de Gestión de
Configuración).

## Archivos

- `SKILL.md` — instrucciones completas para Claude (las seis fases, catálogos de drivers/estilos/
  aspectos transversales, formato exacto de salida).
