# atributos-calidad

Descubrimiento y priorización de atributos de calidad (requerimientos no funcionales) mediante
conversación estructurada. Claude actúa como analista de calidad: propone atributos candidatos,
ayuda a priorizarlos y los convierte en escenarios de calidad verificables (contexto, estímulo,
respuesta esperada, medida), explorando tanto la expectativa del Product Owner como la
factibilidad técnica del arquitecto.

## Cuándo se activa

Cuando el usuario quiere definir cómo debe comportarse un sistema (no qué debe hacer): RNF,
rendimiento, seguridad, escalabilidad, disponibilidad, usabilidad u otras "-ilidades".

## Entradas

- `RF_v1.md` del proyecto (producido por [`elicitacion-rf`](../elicitacion-rf/)), si existe.
- Si no existe, una descripción breve del sistema dada por el usuario.

## Salidas

- `RNF_v1.md` — atributos priorizados, escenarios de calidad, restricciones técnicas,
  compromisos documentados e ítems sin definir.

Se guarda junto al `RF_v1.md`, o en el directorio de trabajo si no hay uno.

## Regla clave

No se escriben métricas que el humano no confirmó explícitamente — un escenario sin medida
concreta se documenta como ítem abierto, nunca se inventa un número.

## Relación con otras skills

Sigue a [`elicitacion-rf`](../elicitacion-rf/) y precede a
[`arquitectura-referencia`](../arquitectura-referencia/), que usa `RNF_v1.md` como una de sus
dos entradas principales.

## Archivos

- `SKILL.md` — instrucciones completas para Claude (las cinco fases, catálogo de atributos,
  formato exacto de salida).
