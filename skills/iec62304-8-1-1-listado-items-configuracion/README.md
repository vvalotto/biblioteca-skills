# iec62304-8-1-1-listado-items-configuracion

Asistente de la subcláusula 8.1.1 de IEC 62304: releva los Ítems de Configuración (IC) de un
proyecto y valida que cada uno siga un esquema de identificación única (`TIPO_PROCESO_Nombre`) y
de versionado (`vX.Y-Z`). Produce la evidencia de que el esquema se aplicó, no solo una lista de
archivos.

## Cuándo se activa

Cuando el usuario menciona "ítems de configuración", "elementos de configuración", "Lista
Maestra de Configuración", "esquema de identificación", "nomenclatura de ítems", "cláusula
8.1.1", o necesita dar nombre y versión únicos a documentos, código, scripts, binarios,
librerías o archivos de configuración de un sistema de software médico.

## Entradas

- `contexto_<slug>.json` del proyecto, producido por
  [`contextualizacion-proyecto`](../contextualizacion-proyecto/) — obligatorio; la skill no pide
  contexto propio, lo lee. Se rechaza si la clasificación de riesgo sigue "Aún no definida" o
  falta el responsable de gestión de configuración.
- Ítems relevados en conversación: tipo de artefacto, etapa del ciclo de vida que lo genera,
  nombre descriptivo, versión, ubicación, responsable, herramienta.

## Salidas

- `evidencia_listado_ic_<Proyecto>.json` — sobre de evidencia genérico (grupos con
  columnas/filas), que luego procesa [`iec62304-salida-trazabilidad`](../iec62304-salida-trazabilidad/)
  para producir `Listado_Items_Configuracion_<Proyecto>.xlsx` y actualizar
  `Trazabilidad_<Proyecto>.xlsx`.

## Relación con otras skills

Sigue el patrón de 5 capas de la suite (Entrada / Orquestación / Conocimiento / Salida /
Trazabilidad): lee el contexto de `contextualizacion-proyecto` y entrega su sobre a
`iec62304-salida-trazabilidad`, sin generar el `.xlsx` final por su cuenta. Es además la
dependencia de [`iec62304-8-1-3-linea-base-configuracion`](../iec62304-8-1-3-linea-base-configuracion/)
— una línea base solo puede congelar ítems ya dados de alta acá.

## Archivos

- `scripts/construir_evidencia_listado_ic.py` — lee el contexto, valida los ítems y genera el
  sobre de evidencia. Soporta `--contexto` (ruta explícita) y `--existente` (continuar numeración
  de IDs desde un sobre previo).
- `reference/esquema_identificacion.md` — convención `TIPO_PROCESO_Nombre` y valores válidos.
- `reference/estandar_versionado.md` — convención `vX.Y-Z`.
- `reference/ejemplos_precedentes.md` — casos reales del PID 6266 (Marcapasos PaceStar, Holter
  GBI-3SM).
