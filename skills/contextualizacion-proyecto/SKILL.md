---
name: contextualizacion-proyecto
description: >-
  Releva y persiste el contexto de un proyecto de software médico bajo IEC 62304 -- las seis
  secciones del formulario original del PID 6266: información general (tipo de software,
  clasificación de riesgo Clase A/B/C/Aún no definida), alcance de gestión de configuración,
  entorno técnico, equipo y roles (responsables de gestión de configuración, control de
  versiones, validación de software), procesos existentes, y evidencias esperadas -- en un
  archivo contexto_[nombre-del-proyecto].json reutilizable por cualquier otro asistente de
  cláusula (inventario SOUP 8.1.2, listado de ítems de configuración 8.1.1, control de cambios
  8.2, y los que se agreguen después). Usar SIEMPRE al empezar a trabajar en el cumplimiento
  normativo de un proyecto nuevo, o cuando otra skill de cláusula necesite contexto y no exista
  todavía un archivo contexto_*.json en el directorio de trabajo. También usar si cambió el
  tipo de software, la clasificación de riesgo, algún responsable, o cualquier otro dato de un
  proyecto ya contextualizado.
---

# Contextualización de Proyecto — Capa de Entrada compartida (IEC 62304)

## Qué hace esta skill

Es la Capa de Entrada de la arquitectura de asistentes del PID 6266, separada de cualquier
asistente de cláusula en particular para que no haga falta responder las mismas preguntas de
contexto una vez por cada uno. Reproduce las seis secciones del formulario de contextualización
original del PID (`Formulario_Contextualización_Proyecto_CM.docx` -- ver
`reference/formulario_original.md`, que incluye el caso real FES_PIE_EQUINO como referencia de qué
tan completa puede llegar a ser una respuesta real) y deja el resultado en un archivo
(`contexto_<slug-del-proyecto>.json`) que cualquier otra skill puede leer directamente, sin
necesidad de invocar esta skill como intermediaria en cada consulta -- el contrato entre skills es
el archivo, no una llamada entre ellas.

## Por qué esta capa va separada, y por qué importa

Antes de que cualquier asistente de cláusula genere un artefacto, hace falta saber contra qué
proyecto se está trabajando y bajo qué nivel de exigencia. Sin eso, un inventario SOUP o un listado
de ítems de configuración son genéricos -- indistinguibles de una plantilla en blanco. Pedir este
contexto una sola vez, en un solo lugar, evita además un riesgo concreto: que dos artefactos del
mismo proyecto (generados por dos asistentes distintos, quizás en sesiones distintas) terminen con
una clasificación de riesgo o un responsable diferentes por una respuesta apurada en uno de los
dos. La clasificación de riesgo, el tipo de software y los responsables son propiedades del
proyecto completo -- no se redefinen por cláusula.

## Qué releva -- las seis secciones del formulario original

Solo **cuatro** campos son obligatorios para crear un contexto nuevo (marcados abajo); el resto se
completa progresivamente, en esta misma corrida o en actualizaciones posteriores. No hace falta
tener las seis secciones cerradas para arrancar.

### 1. Información general del proyecto

- **Proyecto** (obligatorio) -- nombre del proyecto o producto médico.
- **Tipo de software** (obligatorio) -- una sola opción: `Software embebido` / `Software como
  dispositivo médico autónomo (SaMD)` / `Software accesorio a hardware médico`.
- **Descripción breve del producto** (opcional) -- funcionalidad principal.
- **Clasificación de riesgo según IEC 62304** (obligatorio) -- Clase A, B, C, o **Aún no
  definida** (ver `reference/clasificacion_riesgo_iec62304.md`). **No la asumas ni la infieras** --
  si el usuario no la tiene, registrá "Aún no definida" en vez de forzar una respuesta; no bloquea
  la creación del contexto, pero sí debe bloquear a cualquier skill de cláusula que dependa de este
  contexto para generar evidencia (ver esa referencia).

### 2. Alcance del sistema de gestión de configuración

- ¿Ya existe un plan de administración de configuración en la organización? (sí/no)
- ¿Se usa un procedimiento de control de versiones? (sí/no, y con qué herramienta)
- ¿Qué elementos del software se gestionan como configurables? (lista libre -- código fuente,
  documentación técnica, requerimientos, casos de prueba, manuales de usuario, y cualquier otro que
  mencione el usuario; el caso FES agregó archivos de ISO 62366-1, de ISO 14971, y prototipos)

### 3. Entorno técnico

- Herramientas de desarrollo: IDE, lenguajes, frameworks.
- ¿Repositorio centralizado? (sí/no)
- ¿Herramientas de integración continua o automatización? (sí/no, y cuáles)

### 4. Equipo y roles

- Cantidad de personas o descripción de roles del equipo.
- Responsables de **gestión de configuración** (obligatorio), **control de versiones** (opcional) y
  **validación de software** (opcional) -- estos tres roles no tienen por qué recaer en la misma
  persona; preguntalos por separado, no asumas que uno solo cubre los tres (ver el caso FES en
  `reference/formulario_original.md`, donde efectivamente no coinciden).

### 5. Procesos y procedimientos existentes

- ¿Procedimiento para creación y mantenimiento de repositorios? (sí/no)
- ¿Procedimiento para empaquetado y distribución de versiones? (sí/no)
- Frecuencia de generación de versiones: Bajo demanda / Semanal / Mensual / Otro (texto libre).

### 6. Requisitos normativos y evidencias

- Qué tipo de evidencia espera el usuario de los asistentes de cláusula (lista libre -- plantilla
  de Plan de Configuración, ejemplo instanciado, procedimientos operativos, registros o matrices de
  trazabilidad, otros). Es una señal temprana de qué le importa al usuario de la futura Capa de
  Salida/Trazabilidad, no solo un dato de archivo.

Preguntá estos datos sección por sección, no los pidas todos en un solo mensaje largo. Si el
usuario ya mencionó alguno en la conversación (por ejemplo, si vino desde otra skill que detectó
que hacía falta contexto), no se lo vuelvas a preguntar, solo confirmalo. Si el usuario no tiene
respuesta para un campo opcional, dejalo sin completar y seguí -- no inventes contenido para
"completar" una sección.

## Cómo se persiste

`scripts/gestionar_contexto.py` escribe (o actualiza) `contexto_<slug-del-proyecto>.json`. Ver el
docstring del script para el formato completo de `datos.json` de entrada (las seis secciones) y la
forma exacta del bloque `actual` que resulta.

Corré:
```
python3 scripts/gestionar_contexto.py datos.json
```
Si es la primera vez para ese proyecto, crea el archivo en versión 1 -- pero solo si `datos.json`
trae los cuatro campos obligatorios (`proyecto`, `tipo_software`, `clasificacion_riesgo`,
`responsables.gestion_configuracion`); si falta alguno, el script falla y lista exactamente cuáles.
La ruta de salida se arma sola a partir del nombre del proyecto (`contexto_<slug>.json`) salvo que
pases `--destino`.

## Actualizar un contexto ya existente

Corré el mismo script con los campos que cambiaron. El script distingue dos tipos de cambio:

- **Campos descriptivos** (descripción del producto, alcance de CM, entorno técnico, equipo,
  procesos, evidencias esperadas) -- se actualizan libremente, sin pedir justificación. Es
  información que se va completando de a poco.
- **Campos de gobernanza** (`tipo_software`, `clasificacion_riesgo`, o cualquiera de los tres
  `responsables`) -- si cambian sobre un contexto que ya existía, el script exige `motivo_cambio` y
  no deja pasar el cambio sin él. El valor anterior no se pisa: se archiva en `historial` con la
  fecha hasta la que estuvo vigente, y `version` avanza. El script además avisa explícitamente que
  los artefactos ya generados con la versión anterior del contexto pueden haber quedado
  desalineados -- comunicale ese aviso al usuario, no lo dejes solo en la consola.

Para consultar el estado actual sin modificarlo: `python3 scripts/gestionar_contexto.py --leer contexto_<slug>.json`.

### Contextos generados con la versión anterior de esta skill

Si encontrás un `contexto_*.json` generado antes de esta reescritura (esquema mínimo: solo
`clasificacion_riesgo`, `responsable` y `entorno_tecnico` como texto libre), el script lo sigue
leyendo sin romperse -- pero como `entorno_tecnico` cambió de texto libre a un objeto estructurado
(sección 3), no migra ese texto automáticamente a los subcampos nuevos: lo conserva sin tocar en
`historial` la primera vez que actualices ese contexto, y el `entorno_tecnico` estructurado del
proyecto arranca vacío. Avisale al usuario y volvé a relevar la sección 3 si hace falta. Lo mismo
aplica al campo `responsable` (singular, del esquema viejo): no se traslada solo a
`responsables.gestion_configuracion` -- hay que confirmarlo con el usuario y grabarlo con
`motivo_cambio`, porque pasa de "no definido" a "definido" en el esquema nuevo.

## Cómo lo usan otros asistentes

Cualquier skill de cláusula que necesite este contexto debería, en este orden:

1. Buscar un archivo `contexto_*.json` en el directorio de trabajo actual (con `ls` o el listado
   de archivos disponible).
2. Si existe, leerlo directamente (no hace falta pasar por este script para solo leer) y usar el
   bloque `actual` -- las seis secciones -- en vez de volver a preguntarlo.
3. Si no existe, ofrecerle al usuario invocar esta skill primero (o, si el flujo de la conversación
   lo permite, aplicar directamente las instrucciones de esta skill antes de continuar).
4. Si `clasificacion_riesgo` sigue en "Aún no definida", o falta algún responsable que esa skill
   necesite, no generar evidencia normativa con eso sin resolver -- decírselo al usuario en vez de
   avanzar con datos incompletos.

Esta skill no obliga a las demás a nada -- es una convención de archivo compartido, no una llamada
de función. Cada skill de cláusula decide si la sigue.

## Archivos de esta skill

- `scripts/gestionar_contexto.py` — crea, actualiza y consulta `contexto_<slug>.json`.
- `reference/clasificacion_riesgo_iec62304.md` — definiciones de Clase A/B/C/Aún no definida y
  quién debe definirla.
- `reference/formulario_original.md` — las seis secciones del formulario original del PID, con el
  caso real FES_PIE_EQUINO como referencia de completitud.
