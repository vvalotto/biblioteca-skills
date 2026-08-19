---
name: iec62304-8-1-3-linea-base-configuracion
description: >-
  Registra Líneas Base de Configuración -- snapshots congelados de qué versión de cada Ítem de
  Configuración compone el SISTEMA SOFTWARE en un momento dado (release, gate de prueba, cierre
  de sprint) -- para la subcláusula 8.1.3 de IEC 62304. Usar SIEMPRE que el usuario mencione
  "línea base", "baseline", "LMC", "congelar versiones", "snapshot de configuración", "gate de
  arquitectura o verificación", "cláusula 8.1.3", "IEC 62304" en el contexto de qué compone una
  versión específica del sistema. Requiere contexto de proyecto (contextualizacion-proyecto) Y un
  listado de Ítems de Configuración ya generado por iec62304-8-1-1-listado-items-configuracion --
  una línea base no declara ítems nuevos, solo congela ítems ya identificados. Si no existen,
  aplicá esas skills primero. Produce un sobre de evidencia genérico para la skill compartida de
  Salida/Trazabilidad.
---

# Línea Base de Configuración — IEC 62304 Cláusula 8.1.3

## Qué hace esta skill

La subcláusula 8.1.3 exige, literalmente: "El FABRICANTE debe documentar un **conjunto** de
ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES que comprenden la configuración del SISTEMA SOFTWARE".
La palabra clave es "conjunto": no es el catálogo completo (eso es 8.1.1), es un subconjunto
específico y congelado -- una Línea Base. Esta skill se ocupa de la parte que es genuinamente
específica de 8.1.3 -- cuándo cerrar una línea base según el modelo de ciclo de vida del proyecto,
qué metadatos capturar, y la regla de que solo puede congelar ítems que ya existen -- y **delega
en dos skills compartidas** todo lo que no es específico de esta cláusula:

| Capa | Quién la cubre |
|---|---|
| 1. Entrada | `contextualizacion-proyecto` (contexto) + `iec62304-8-1-1-listado-items-configuracion` (catálogo de IC) -- esta skill NO pide ninguno de los dos por su cuenta, los lee |
| 2. Orquestación | Esta skill — sección "Cómo registrar una Línea Base" |
| 3. Conocimiento | Esta skill — `reference/` |
| 4. Salida | `iec62304-salida-trazabilidad` — recibe el sobre que genera esta skill |
| 5. Trazabilidad | La misma skill `iec62304-salida-trazabilidad` |

**Diferencia importante con las otras skills de cláusula de este repo**: no existe ningún caso
real completado para 8.1.3 en el PID 6266 (a diferencia de 8.1.1 y 8.1.2, que sí tienen casos
reales del Marcapasos y del Holter). El diseño de esta skill se ancla en el texto literal de la
norma más una matriz de diseño real del proyecto (`reference/linea_base_por_ciclo_de_vida.md`) --
no en un caso auditado de punta a punta. Decíselo al usuario la primera vez que use esta skill.

## Antes de empezar: leer contexto y catálogo, no volver a pedirlos — Capa de Entrada delegada

1. Buscá un archivo `contexto_*.json` en el directorio de trabajo (lo produce
   `contextualizacion-proyecto`). Si no existe, aplicá esa skill primero.
2. Si la clasificación de riesgo del contexto sigue en "Aún no definida", o falta el responsable
   de gestión de configuración, decíselo al usuario y no sigas -- el script lo rechaza.
3. Buscá el sobre de evidencia que generó `iec62304-8-1-1-listado-items-configuracion` para este
   proyecto (`evidencia_listado_ic_<Proyecto>.json`). Si no existe, decíselo al usuario y aplicá
   primero esa skill -- **una Línea Base no puede construirse sin un catálogo de IC previo.**
4. Si el usuario quiere incluir en la línea base un ítem que todavía no está en ese catálogo,
   no lo agregues acá -- mandalo primero a `iec62304-8-1-1-listado-items-configuracion` para que
   lo dé de alta con su esquema de identificación y versión, y volvé después a esta skill.

## Cómo registrar una Línea Base — Capa de Orquestación

1. **Identificador de la línea base (`ID LB`)** -- preguntalo primero, siempre. Tiene que ser
   único dentro del proyecto (el script lo rechaza si ya existe). El formato depende del modelo de
   ciclo de vida del proyecto -- ver `reference/linea_base_por_ciclo_de_vida.md` para qué usar
   según el caso (`LB-k`, `LB-ARQ`/`LB-VER`/`LB-PR`/`LB-REL`, `iter-n`, `sprint-n`/`release/X.Y`).
   Si no sabés qué modelo de ciclo de vida sigue el proyecto, preguntale al usuario antes de
   sugerir un formato de ID.
2. **Qué la originó** -- de qué gate, incremento, iteración o sprint se trata (campo
   `Disparador / Gate`). Ayuda a justificar por qué se congeló en ese momento, no antes ni después.
3. **Qué ítems congela** -- pedile al usuario la lista de `ID IC` (del catálogo de 8.1.1) que
   componen esta línea base. Si no se acuerda los IDs, mostrale el catálogo agrupado por tipo o
   proceso para que elija.
4. **Metadatos de trazabilidad** (opcionales pero recomendados): `Tag o Commit (VCS)`,
   `Aprobado por`, `Referencia de Acta` -- ver la tabla de "evidencia mínima" en
   `reference/linea_base_por_ciclo_de_vida.md` para qué se espera en cada modelo de ciclo de vida.
5. Antes de generar el sobre, mostrale al usuario un resumen: ID LB + cuántos ítems + qué tipos
   (documentos/código/binarios/etc.) quedan congelados, para que confirme antes de cerrarla --
   una línea base no se reabre.

Reglas que se aplican durante todo el registro:

- No dejes `ID LB` ni la lista de ítems sin completar -- son obligatorios, el script los rechaza
  si faltan.
- El resto de los campos puede quedar `[Por completar]` si el proyecto todavía no los tiene, pero
  preguntá primero antes de dejarlos vacíos.
- Si el usuario menciona un `ID IC` que no reconocés del catálogo, no lo inventes ni asumas cuál
  quiso decir -- mostrale la lista real de IDs disponibles.

## Base de conocimiento — Capa de Conocimiento

- `reference/linea_base_por_ciclo_de_vida.md` -- por qué una Línea Base es distinta del catálogo
  de 8.1.1, cuándo cerrarla según el modelo de ciclo de vida del proyecto (Incremental, Iterativo,
  En V, Ágil), y qué campos captura esta skill a partir de esa matriz. Incluye la aclaración de
  que no hay caso real precedente para esta cláusula.

## Cómo generar el sobre de evidencia — entrega a la Capa de Salida

Esta skill **no genera el `.xlsx` final ni escribe trazabilidad** -- eso lo hace la skill
compartida `iec62304-salida-trazabilidad`:

1. Armá un JSON con `proyecto` y `linea_base` (una sola línea base por corrida -- ver el
   docstring de `scripts/construir_evidencia_linea_base.py` para el formato exacto).
2. Corré:
   ```
   python3 scripts/construir_evidencia_linea_base.py datos.json evidencia_linea_base_<Proyecto>.json --listado-ic evidencia_listado_ic_<Proyecto>.json
   ```
   Si falta el contexto, el catálogo de 8.1.1, o si algún `ID IC` declarado no existe en ese
   catálogo, el script falla y dice exactamente qué falta -- no genera un sobre parcial.
3. Si el proyecto ya tiene líneas base registradas antes, pasá
   `--existente evidencia_linea_base_<Proyecto>.json` (el sobre generado la vez anterior) para
   que la nueva línea base se agregue a las anteriores en vez de reemplazarlas. El script rechaza
   reusar un `ID LB` ya existente.
4. El sobre generado tiene **dos grupos** (dos hojas en el `.xlsx` final): "Líneas Base" (una fila
   por línea base, con sus metadatos) e "Ítems por Línea Base" (una fila por cada ítem congelado
   en cada línea base, con nombre/tipo/proceso/versión/ubicación copiados del catálogo de 8.1.1).
5. Pasá ese sobre a la skill `iec62304-salida-trazabilidad`:
   ```
   python3 scripts/generar_salida.py evidencia_linea_base_<Proyecto>.json
   ```
   Con eso quedan dos archivos: `Linea_Base_de_Configuracion_<Proyecto>.xlsx` y
   `Trazabilidad_<Proyecto>.xlsx` actualizado con la fila de la subcláusula 8.1.3 completada.
6. Compartí ambos archivos con el usuario.

## Encadenamiento con el resto de la suite 8.1.x

Con esta skill se completa la migración de las tres subcláusulas de 8.1 (Identificación de la
Configuración): 8.1.1 (catálogo de IC), 8.1.2 (SOUP), 8.1.3 (líneas base sobre el catálogo de
8.1.1). Las tres comparten el mismo patrón de 5 capas y entregan sobres a la misma skill de
Salida/Trazabilidad. 8.1.3 es la única que además depende del sobre de otra skill de cláusula
(8.1.1), no solo del contexto de proyecto -- si en el futuro se agrega otra skill con una
dependencia similar (por ejemplo, algo de 8.2 que necesite referenciar líneas base), seguir el
mismo patrón: `--<nombre-de-la-dependencia>` como flag explícito, con validación de forma
(`artefacto` + `clausula` esperados) antes de confiar en su contenido.

## Archivos de esta skill

- `scripts/construir_evidencia_linea_base.py` -- lee contexto y catálogo de 8.1.1, valida que
  cada ítem de la línea base exista, y genera el sobre de evidencia para la skill de Salida.
  Soporta `--contexto` (ruta explícita al contexto), `--listado-ic` (obligatorio) y `--existente`
  (acumular líneas base en vez de reemplazar).
- `reference/linea_base_por_ciclo_de_vida.md` -- base de conocimiento de esta cláusula.
