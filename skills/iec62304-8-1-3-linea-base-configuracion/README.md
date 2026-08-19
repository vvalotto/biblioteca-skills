# iec62304-8-1-3-linea-base-configuracion

Asistente de la subcláusula 8.1.3 de IEC 62304: registra Líneas Base de Configuración — snapshots
congelados de qué versión de cada Ítem de Configuración compone el sistema en un momento dado
(release, gate de prueba, cierre de sprint). A diferencia del catálogo completo (8.1.1), una
línea base es un subconjunto específico y congelado de ítems ya existentes.

> No existe todavía un caso real completado para esta subcláusula en el PID 6266 (a diferencia de
> 8.1.1 y 8.1.2). El diseño se ancla en el texto literal de la norma y en una matriz de diseño
> real del proyecto, no en un caso auditado de punta a punta.

## Cuándo se activa

Cuando el usuario menciona "línea base", "baseline", "LMC", "congelar versiones", "snapshot de
configuración", "gate de arquitectura o verificación", o "cláusula 8.1.3".

## Entradas

- `contexto_<slug>.json` del proyecto, producido por
  [`contextualizacion-proyecto`](../contextualizacion-proyecto/) — obligatorio.
- `evidencia_listado_ic_<Proyecto>.json`, producido por
  [`iec62304-8-1-1-listado-items-configuracion`](../iec62304-8-1-1-listado-items-configuracion/)
  — obligatorio; una línea base no declara ítems nuevos, solo congela ítems ya identificados en
  ese catálogo.
- ID de la línea base, disparador/gate que la originó, lista de `ID IC` a congelar, metadatos de
  trazabilidad opcionales (tag/commit VCS, aprobado por, referencia de acta).

## Salidas

- `evidencia_linea_base_<Proyecto>.json` — sobre de evidencia con dos grupos ("Líneas Base" e
  "Ítems por Línea Base"), que luego procesa
  [`iec62304-salida-trazabilidad`](../iec62304-salida-trazabilidad/) para producir
  `Linea_Base_de_Configuracion_<Proyecto>.xlsx` y actualizar `Trazabilidad_<Proyecto>.xlsx`.

## Relación con otras skills

Es la única skill de la suite 8.1.x que depende del sobre de **otra** skill de cláusula
(8.1.1), además del contexto de proyecto. Con esta skill se completa la migración de las tres
subcláusulas de Identificación de la Configuración (8.1.1, 8.1.2, 8.1.3).

## Archivos

- `scripts/construir_evidencia_linea_base.py` — lee contexto y catálogo de 8.1.1, valida que
  cada ítem exista, y genera el sobre. Soporta `--contexto`, `--listado-ic` (obligatorio) y
  `--existente` (acumular líneas base en vez de reemplazarlas).
- `reference/linea_base_por_ciclo_de_vida.md` — cuándo cerrar una línea base según el modelo de
  ciclo de vida del proyecto (Incremental, Iterativo, En V, Ágil).
