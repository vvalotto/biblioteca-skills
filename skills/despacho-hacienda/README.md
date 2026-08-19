# despacho-hacienda

Genera despachos formales de la Comisión de Hacienda y Bienestar Universitario de la FIUNER a
partir de expedientes administrativos, respetando el formato institucional oficial (VISTO /
CONSIDERANDO / Esta Comisión recomienda / Consejeros firmantes).

## Cuándo se activa

Cuando el usuario dice "generá un despacho", "redactá el despacho de hacienda", tiene un
expediente de ayuda económica / equipamiento / presupuesto, o adjunta un expediente y pide el
despacho correspondiente.

## Entradas

- Expediente (PDF, Word o texto plano) con: número de expediente/CUDAP, título/asunto,
  solicitante (nombre, DNI, cargo, departamento), evento, monto solicitado y desglose de gastos,
  partida presupuestaria.
- Número de despacho (ej. `05/2026`) — se pregunta siempre, nunca se asume.
- Lista de consejeros firmantes, si difiere de la lista estándar 2026 (Croce – Mansilla –
  Massafra – Murzi – Ponce – Schiaffino – Valotto).

## Salidas

- Texto completo del despacho en el chat, para revisión.
- Archivo `.docx` generado automáticamente (`Despacho_[NÚMERO]_[AAAA].docx`), con el formato
  institucional exacto (A4, márgenes, Arial 12pt, estructura de secciones).

## Reglas clave

- Montos siempre en formato doble: número y en palabras mayúsculas entre paréntesis.
- El criterio de distribución del monto a aprobar sale de `references/criterios-2026.md`.
- Los "Que…" del CONSIDERANDO van enumerados; el Ref. reproduce el título exacto de la primera
  página del expediente.

## Archivos

- `SKILL.md` — flujo completo, estructura del despacho, reglas de estilo y especificación del
  `.docx` a generar.
- `references/criterios-2026.md` — criterios de asignación vigentes para 2026.
- `references/formato-y-ejemplos.md` — formato institucional y ejemplos de referencia.
