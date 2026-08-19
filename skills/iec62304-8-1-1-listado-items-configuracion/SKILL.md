---
name: iec62304-8-1-1-listado-items-configuracion
description: >-
  Releva los Ítems de Configuración (IC) de un proyecto y valida que cada uno siga un esquema de
  identificación única y de versionado, para la subcláusula 8.1.1 de IEC 62304. Usar SIEMPRE que
  el usuario mencione "ítems de configuración", "elementos de configuración", "Lista Maestra de
  Configuración", "esquema de identificación", "nomenclatura de ítems", "cláusula 8.1.1", "IEC
  62304" en el contexto de gestión de configuración, o cuando necesite dar nombre y versión únicos
  a documentos, código fuente, scripts, binarios, librerías o archivos de configuración de un
  sistema de software médico. Requiere que exista contexto de proyecto generado por la skill
  contextualizacion-proyecto -- si no existe, aplicá esa skill primero. Produce un sobre de
  evidencia genérico para que la skill compartida de Salida/Trazabilidad (adaptador a archivo,
  Excel o base de datos) genere el artefacto final. Migrado del GPT_8_1_1_ListadoIC construido en
  el PID 6266.
---

# Listado de Ítems de Configuración — IEC 62304 Cláusula 8.1.1

## Qué hace esta skill

La subcláusula 8.1.1 exige, literalmente: "El FABRICANTE debe establecer un esquema para la
identificación única de los ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES". Eso es lo único que
esta skill produce como evidencia de cumplimiento: una Lista Maestra de Ítems de Configuración
donde cada fila demuestra que el esquema se aplicó, no solo que existe una lista de archivos. Esta
skill se ocupa de la parte que es genuinamente específica de 8.1.1 — el esquema de nomenclatura,
el estándar de versionado, y la validación de que cada ítem los cumple — y **delega en dos skills
compartidas** todo lo que no es específico de esta cláusula:

| Capa | Quién la cubre |
|---|---|
| 1. Entrada | `contextualizacion-proyecto` — esta skill NO pide contexto propio, lo lee |
| 2. Orquestación | Esta skill — sección "Cómo relevar cada ítem" |
| 3. Conocimiento | Esta skill — `reference/` |
| 4. Salida | `iec62304-salida-trazabilidad` — recibe el sobre que genera esta skill |
| 5. Trazabilidad | La misma skill `iec62304-salida-trazabilidad` |

Es el mismo patrón de 5 capas que `iec62304-8-1-2-inventario-soup`, para que el mismo contexto de
proyecto y el mismo mecanismo de evidencia/trazabilidad sirva para toda la suite 8.1.x sin repetir
la lógica de entrada y salida en cada cláusula.

## Antes de empezar: leer el contexto, no volver a pedirlo — Capa de Entrada delegada

1. Buscá un archivo `contexto_*.json` en el directorio de trabajo (lo produce la skill
   `contextualizacion-proyecto`).
2. Si existe, leelo y usá su bloque `actual` (clasificación de riesgo,
   `responsables.gestion_configuracion`) — no le vuelvas a preguntar esto al usuario.
3. Si no existe, decíselo al usuario y aplicá primero las instrucciones de
   `contextualizacion-proyecto` (o pedile que la corra) antes de continuar. No generes evidencia
   de 8.1.1 sin contexto — `scripts/construir_evidencia_listado_ic.py` lo exige y falla si no lo
   encuentra.
4. Si la clasificación de riesgo del contexto sigue en "Aún no definida", o falta el responsable
   de gestión de configuración, decíselo al usuario y no sigas adelante — el script también
   rechaza ambos casos explícitamente.

## Cómo relevar cada ítem — Capa de Orquestación

Un Ítem de Configuración es cualquier artefacto que el proyecto necesita controlar por versión:
documentos, código fuente, scripts de prueba, binarios/ejecutables, y (sin precedente real
todavía, pero previstos por el esquema) librerías y archivos de configuración. Ayudá al usuario a
identificarlos recorriendo las etapas del ciclo de vida, no pidiendo "la lista completa" de una
vez: Planificación, Requerimientos, Diseño, Implementación, Verificación, Validación, Entrega,
Mantenimiento (ver `reference/esquema_identificacion.md` para el detalle de cada una).

Por cada ítem, seguí esta secuencia:

1. **Qué es y qué tipo de artefacto es** (Documento / Código fuente / Script / Binario /
   Librería / Configuración) → esto determina el `TIPO` (`DOC`, `SRC`, `SPT`, `BIN`, `LIB`, `CFG`).
2. **Qué etapa del ciclo de vida lo genera** → esto determina el `PROCESO` (`PLN`, `REQ`, `DSN`,
   `IMP`, `VRF`, `VAL`, `RLS`, `MNT`).
3. **Nombre descriptivo**, sin abreviaturas crípticas — el script arma el nombre completo del ítem
   como `TIPO_PROCESO_Nombre` automáticamente; no le pidas al usuario que lo arme a mano.
4. **Versión**, en formato `vX.Y-Z` (ver `reference/estandar_versionado.md`) — si el usuario da un
   número de versión que no sigue el patrón, señalalo antes de registrarlo; el script lo rechaza
   igual, pero es mejor corregirlo en la conversación que en un error de script.
5. **Resto de los campos**: Ubicación, Responsable, Herramienta, Fecha de Aprobación/Firma (este
   último puede quedar vacío si el ítem todavía no pasó por una aprobación formal).
6. Repetí para el siguiente ítem. Al final, mostrale al usuario un resumen agrupado por `TIPO` o
   por `PROCESO` antes de generar el sobre de evidencia.

Reglas que se aplican durante todo el relevamiento:

- No dejes un campo sin completar de forma silenciosa — preguntá primero; el script marca
  `[Por completar]` automáticamente en lo que falte (Ubicación, Responsable, Herramienta).
- `TIPO` y `PROCESO` no se inventan ni se abrevian de forma libre — tienen que ser uno de los
  valores de `reference/esquema_identificacion.md`. Si un ítem no encaja claramente en ninguno,
  preguntale al usuario cuál se ajusta mejor en vez de forzar el más parecido.
- El script avisa por consola si detecta el mismo `Nombre del IC` repetido (dentro de la misma
  corrida, o contra un sobre previo pasado con `--existente`) — esto puede ser legítimo (una
  nueva versión del mismo ítem), así que es un aviso, no un bloqueo; confirmá con el usuario que
  es intencional.
- Si un proyecto ya tenía una lista de ítems generada por esta skill y ahora agrega más, usá
  `--existente` (ver abajo) para que la numeración de `ID IC` continúe en vez de reiniciarse.

## Base de conocimiento — Capa de Conocimiento

- `reference/esquema_identificacion.md` — la convención `TIPO_PROCESO_Nombre`, con las tablas de
  `TIPO` y `PROCESO` válidos y cuáles tienen precedente real.
- `reference/estandar_versionado.md` — la convención `vX.Y-Z` y las reglas de gobierno del
  versionado.
- `reference/ejemplos_precedentes.md` — los dos casos reales del PID 6266 (Marcapasos PaceStar,
  Holter GBI-3SM), por qué se adoptó el esquema de Marcapasos como default, y por qué el caso
  Holter no se descarta como inválido.

## Cómo generar el sobre de evidencia — entrega a la Capa de Salida

Esta skill **no genera el `.xlsx` final ni escribe trazabilidad** — eso lo hace la skill
compartida `iec62304-salida-trazabilidad`. Lo que hace esta skill es entregarle un sobre listo
para usar, sin que esa skill necesite saber nada de esquemas de identificación:

1. Armá un JSON con `proyecto` y la lista de `items` relevados (cada uno con `tipo`, `proceso`,
   `nombre_base`, `version`, y opcionalmente `ubicacion`, `responsable`, `herramienta`,
   `fecha_aprobacion`).
2. Corré:
   ```
   python3 scripts/construir_evidencia_listado_ic.py datos.json evidencia_listado_ic_<Proyecto>.json
   ```
   Si no encuentra `contexto_<slug>.json` para este proyecto, o si el contexto existe pero le
   falta clasificación de riesgo o responsable de gestión de configuración, el script falla y te
   dice qué correr antes — no sigue sin eso. Si algún ítem tiene `tipo`, `proceso` o `version`
   inválidos, el script falla señalando exactamente cuál ítem y por qué, sin generar un sobre
   parcial.
3. Si esta es una corrida posterior sobre un proyecto que ya tiene ítems registrados, pasá
   `--existente evidencia_listado_ic_<Proyecto>.json` (el sobre generado la vez anterior) para que
   los `ID IC` nuevos continúen la numeración en vez de reiniciarla, y para detectar duplicados
   también contra los ítems ya existentes.
4. El archivo generado tiene la cláusula, el proyecto, la referencia al contexto, y los ítems en
   forma de tabla genérica (`grupos`: nombre + columnas + filas) — es el formato que cualquier
   adaptador de la skill de Salida (archivo, Excel, base de datos) sabe interpretar.
5. Pasá ese sobre a la skill `iec62304-salida-trazabilidad`:
   ```
   python3 scripts/generar_salida.py evidencia_listado_ic_<Proyecto>.json
   ```
   (ese script vive en la skill de Salida, no en esta). Con eso quedan dos archivos: el
   `Listado_Items_Configuracion_<Proyecto>.xlsx` final, y `Trazabilidad_<Proyecto>.xlsx`
   actualizado con la fila de la subcláusula 8.1.1 completada.
6. Compartí ambos archivos con el usuario.

## Encadenamiento con el resto de la suite 8.1.x

Esta skill sigue el mismo patrón que `iec62304-8-1-2-inventario-soup`: lee contexto de
`contextualizacion-proyecto`, mantiene su propia Orquestación y Conocimiento, y entrega un sobre
de evidencia con `clausula: "8.1.1"` a la misma skill de Salida que usa SOUP. La subcláusula 8.1.3
(pendiente de migrar) debería seguir el mismo patrón.

## Archivos de esta skill

- `scripts/construir_evidencia_listado_ic.py` — lee el contexto del proyecto, releva y valida los
  ítems de configuración (tipo, proceso, nombre, versión), y genera el sobre de evidencia para la
  skill de Salida. Soporta `--contexto` (ruta explícita al contexto) y `--existente` (continuar
  numeración de un sobre previo).
- `reference/esquema_identificacion.md`, `reference/estandar_versionado.md`,
  `reference/ejemplos_precedentes.md` — base de conocimiento de esta cláusula.
