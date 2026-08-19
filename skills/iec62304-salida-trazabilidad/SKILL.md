---
name: iec62304-salida-trazabilidad
description: >-
  Toma el sobre de evidencia genérico que produce cualquier skill de cláusula de IEC 62304
  Capítulo 8 (por ejemplo iec62304-8-1-2-inventario-soup) y genera el artefacto normativo
  final en .xlsx, además de actualizar Trazabilidad_[Proyecto].xlsx, el mapa de cobertura
  del proyecto precargado con las ocho subcláusulas del capítulo (8.1.1 a 8.1.3, 8.2.1 a
  8.2.4, 8.3). Es la Capa de Salida y la Capa de Trazabilidad compartidas -- ninguna skill
  de cláusula genera su propio .xlsx ni escribe su propia fila de trazabilidad, solo entrega
  un sobre y esta skill lo transforma. Usar SIEMPRE después de que una skill de cláusula
  termine de relevar su evidencia y haya generado su sobre (evidencia_[artefacto]_[proyecto].
  json), o cuando el usuario pida "generá el excel final", "pasalo a Salida", "actualizá
  la trazabilidad", "mapa de cobertura del capítulo 8", o quiera ver qué subcláusulas del
  proyecto ya tienen evidencia y cuáles no.
---

# Salida y Trazabilidad — Capas compartidas (IEC 62304, Capítulo 8)

## Qué hace esta skill

Es la Capa de Salida y la Capa de Trazabilidad de la arquitectura de asistentes del PID 6266,
separadas de cualquier skill de cláusula en particular -- el mismo motivo por el que
`contextualizacion-proyecto` es una skill aparte: para que ninguna skill de cláusula tenga que
saber generar Excel ni mantener el mapa de cobertura del proyecto por su cuenta. Recibe el
**sobre de evidencia** que ya arma una skill de cláusula (hoy, `iec62304-8-1-2-inventario-soup`;
mañana, el resto de la suite 8.1.x/8.2/8.3 a medida que se migren) y hace dos cosas:

1. Genera el artefacto normativo final -- `[Título]_[Proyecto].xlsx` -- con una hoja de portada
   (proyecto, cláusula, clasificación de riesgo, responsable, fecha) y una hoja por cada grupo
   del sobre.
2. Actualiza `Trazabilidad_[Proyecto].xlsx`, el mapa de cobertura del Capítulo 8 para ese
   proyecto -- si no existe, lo crea **precargado** con las ocho subcláusulas (para que la
   brecha de cobertura sea visible desde el primer momento, no solo cuando ya hay evidencia);
   si ya existe, completa la fila de la subcláusula que corresponde con la referencia al
   artefacto recién generado.

## Puerto y adaptador -- por qué está separada así

El contrato entre cualquier skill de cláusula y esta skill es la forma del sobre (`artefacto`,
`clausula`, `proyecto`, `contexto_ref`, `clasificacion_riesgo`, `responsable`, `grupos`) -- no
una llamada de función. Esa forma es el **puerto**; `escribir_artefacto_xlsx()` y
`actualizar_trazabilidad_xlsx()` en `scripts/generar_salida.py` son el **adaptador** concreto a
archivo/Excel (el mismo patrón puertos-y-adaptadores de, por ejemplo, un `EmailPort` con un
`ResendEmailAdapter`). El día que haga falta un backend de base de datos, se agrega un adaptador
nuevo con la misma forma de entrada -- ninguna skill de cláusula cambia una línea.

## Cómo se usa

1. Corré la skill de cláusula correspondiente hasta que genere su sobre de evidencia (por
   ejemplo, `evidencia_soup_MiProyecto.json` desde `iec62304-8-1-2-inventario-soup`).
2. Corré:
   ```
   python3 scripts/generar_salida.py evidencia_soup_MiProyecto.json
   ```
   Opcionalmente `--dir-salida ruta/` para no escribir en el directorio de trabajo actual.
3. El script valida primero que el código de cláusula del sobre exista en el mapa precargado del
   Capítulo 8 -- si no existe, falla antes de escribir cualquier archivo (no deja un artefacto
   huérfano sin fila de trazabilidad). Ver `reference/mapa_capitulo_8.md` para los ocho códigos
   válidos y su fuente normativa.
4. Al terminar, quedan dos archivos: el artefacto normativo final, y la trazabilidad del
   proyecto actualizada. Compartí ambos con el usuario -- el segundo, en particular, responde
   la pregunta "¿qué le falta a este proyecto en el Capítulo 8?" de un vistazo.

## El mapa de cobertura -- alcance y reglas

- **Precargado, no acumulativo**: las ocho filas existen desde la primera vez que se genera
  cualquier evidencia del proyecto, con o sin artefacto todavía (columna "Referencia a la
  evidencia" en `(sin evidencia todavía)` hasta que algo la complete).
- **Alcance siempre a nivel de proyecto**: un `Trazabilidad_[Proyecto].xlsx` por proyecto, nunca
  cruza proyectos. Si el archivo de destino ya es la trazabilidad de otro proyecto, el script
  rechaza sobrescribirlo -- pasá `--dir-salida` a una ruta distinta.
- **Re-generar evidencia actualiza la fila, no la duplica** -- correr el script de nuevo sobre el
  mismo sobre (o una versión corregida) pisa la referencia y la fecha de esa fila, no agrega una
  fila nueva.
- **No reemplaza a la Lista Maestra de Configuración existente** -- es un artefacto nuevo,
  separado, por decisión explícita mientras se valida este mecanismo. Cómo se reconcilian los
  dos queda para más adelante.
- **Fuente del mapa**: `reference/mapa_capitulo_8.md`, extraído textualmente de
  `Cláusula - 8.1.docx`, `8.2.docx` y `8.3.docx` del PID 6266 -- no es contenido inventado ni
  resumido de memoria.

## Archivos de esta skill

- `scripts/generar_salida.py` — genera el artefacto final y actualiza la trazabilidad; contiene
  el mapa de las ocho subcláusulas embebido como constante (`MAPA_CAPITULO_8`), sincronizado con
  `reference/mapa_capitulo_8.md`.
- `reference/mapa_capitulo_8.md` — las ocho subcláusulas del Capítulo 8 con su texto normativo
  real, y qué skill de cláusula cubre cada una a la fecha.

## Qué falta para que esto sea "el" mecanismo de Salida de toda la suite

Cada skill de cláusula que se migre después (Listado de Ítems de Configuración 8.1.1,
Identificación de documentación de configuración 8.1.3, Control de Cambios 8.2 si se desacopla
de Jira, Documentación 8.3) debería entregar un sobre con la misma forma y delegar en esta skill
-- no repetir la lógica de generación de Excel ni de trazabilidad. Si un sobre nuevo trae un
`artefacto` que esta skill no reconoce todavía en `TITULOS_ARTEFACTO`, no falla: arma un título
genérico a partir del identificador. Lo que sí exige siempre es que `clausula` sea uno de los
ocho códigos del mapa -- ese es el contrato que no se negocia.
