# Precedentes reales -- PID 6266

Dos casos reales completados con el GPT original de esta cláusula, con esquemas de columnas
distintos. Se documentan ambos para que quede claro por qué esta skill estandariza en el más
completo (Marcapasos) en vez de inventar un tercer esquema.

## Caso 1 -- Marcapasos PaceStar (esquema de referencia de esta skill)

`Lista Maestra de Ítems de Configuración (IC).docx`. Columnas: ID IC, Nombre del IC, Tipo,
Proceso, Versión, Ubicación, Responsable, Herramienta, Fecha Aprobación / Firma.

| ID IC | Nombre del IC | Tipo | Proceso | Versión |
|---|---|---|---|---|
| IC001 | DOC_PLN_Plan_CM.docx | DOC | PLN | v1.0-0 |
| IC005 | SRC_IMP_main.c | SRC | IMP | v0.3-1 |
| IC007 | SPT_VRF_test_runner.py | SPT | VRF | v1.0-0 |
| IC009 | BIN_RLS_PaceStar_v1.0-0.hex | BIN | RLS | v1.0-0 |

(tabla completa de 10 ítems en el documento original). Este es el esquema que sigue
`scripts/construir_evidencia_listado_ic.py` -- es el más completo de los dos casos reales y el
que mejor conecta con el Estándar de Versionado y la trazabilidad de aprobación.

## Caso 2 -- Holter GBI-3SM (precedente histórico, esquema más simple)

`Lista_Maestra_Configuracion_HolterGBi.xlsx`. Columnas: ID, Tipo, Nombre, Versión, Ubicación,
Responsable -- sin columna de Proceso, sin Herramienta, sin Fecha de Aprobación. Nomenclatura de
ID distinta también: `SW_SRC_Main_v1.2` en vez de `SRC_IMP_main.c` (mezcla tipo+versión en el
ID en vez de tipo+proceso).

Este caso no se descarta como inválido -- es evidencia de que el esquema se aplicó con menos
rigor en ese proyecto, lo cual es legítimo si el proyecto lo decidió así. Pero para esta skill se
adopta el esquema de Marcapasos como estándar por defecto, porque es el que permite trazar
Proceso (qué etapa del ciclo de vida generó el ítem) y Fecha de Aprobación (quién y cuándo lo
validó) -- ambos relevantes para auditoría. Si un proyecto necesita el esquema simplificado, se
puede dejar `Proceso`, `Herramienta` o `Fecha Aprobación` como `[Por completar]` en vez de forzar
una re-arquitectura del script.
