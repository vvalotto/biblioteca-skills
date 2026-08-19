# elicitacion-rf

Elicitación colaborativa de requerimientos funcionales mediante conversación libre. Claude actúa
como extractor y organizador — nunca completa por inferencia propia ni aporta conocimiento de
dominio propio — conduciendo al usuario por una apertura abierta, exploración activa de "zonas
oscuras", análisis de brechas contra fuentes externas (si las hay) y validación de un borrador
antes de escribir el documento final.

## Cuándo se activa

Cuando el usuario quiere definir qué debe hacer un sistema nuevo, describir funcionalidades,
convertir una idea en requerimientos formales, o completar requerimientos parciales.

## Entradas

- Descripción libre del sistema, dada por el usuario en conversación.
- Opcionalmente, fuentes externas de dominio (PDFs de reglamentos, normas, especificaciones,
  rutas a archivos locales) para análisis de brechas.

## Salidas

- `RF_v1.md` — descripción del sistema, actores, requerimientos por área de dominio (con
  criterios de aceptación y casos límite), decisiones de alcance (en alcance / fuera de alcance /
  diferidos), ítems que requieren decisión, y análisis de brechas con fuentes externas si
  corresponde.

Se guarda en el directorio indicado por el usuario, o en el de trabajo si no se especificó.

## Regla clave

Ningún requerimiento se genera sin respaldo explícito del humano o de una fuente externa citada
— ni siquiera los que "parecen obvios". Un documento con huecos visibles es preferible a uno que
parece completo.

## Relación con otras skills

Es el primer eslabón del flujo de ingeniería de software / DDD de este repo:
**elicitacion-rf** → [`atributos-calidad`](../atributos-calidad/) →
[`arquitectura-referencia`](../arquitectura-referencia/) → [`plan-cm`](../plan-cm/).

## Archivos

- `SKILL.md` — instrucciones completas para Claude (las cinco fases y el formato exacto de
  salida).
