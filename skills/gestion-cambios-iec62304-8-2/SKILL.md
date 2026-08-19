---
name: gestion-cambios-iec62304-8-2
description: >-
  Asiste en la gestión completa del proceso de control de cambios de software para dispositivos
  médicos según la cláusula 8.2 de IEC 62304, gestionando cada solicitud de cambio como un Issue
  de Jira. Cubre las cinco sub-cláusulas del ciclo (8.2.1 Solicitud y Aprobación, 8.2.2
  Implementación, 8.2.3 Verificación, 8.2.4 Trazabilidad). Usar SIEMPRE que el usuario mencione
  "gestión de cambios", "control de cambios", "solicitud de cambio", "SCR", "RFC", "cláusula 8.2",
  "IEC 62304", "aprobar un cambio", "verificar un cambio", "matriz de trazabilidad", "abrir un
  issue de un cambio", o cuando trabaje en software médico y necesite registrar, aprobar,
  implementar o verificar una modificación de forma auditable usando Issues de Jira. También
  activar si pide una bitácora de configuración, evaluar impacto sobre elementos clasificados
  A/B/C, o generar evidencia de conformidad para una auditoría de cambios.
---

# Gestión de Cambios — IEC 62304 Cláusula 8.2 (sobre Issues de Jira)

## Qué hace esta skill

Orquesta el circuito completo de control de cambios de software médico que exige la cláusula 8.2
de IEC 62304, desde que alguien detecta un problema o propone una mejora hasta que el cambio queda
verificado y trazado. La norma no dicta una herramienta ni una plantilla específica — exige que el
proceso exista, sea repetible, y deje evidencia. Esta skill traduce esa exigencia en un flujo de
trabajo concreto, usando el Issue de Jira del proyecto de gestión de cambios como unidad de
registro: un Issue por solicitud de cambio, que avanza por un flujo de trabajo (workflow) real de
Jira y acumula comentarios a medida que pasa por los cinco módulos.

La cláusula tiene cuatro sub-partes que esta skill cubre con cinco módulos operativos (8.2.1 se
divide en Solicitud y Aprobación, que son responsabilidad de roles distintos):

| Módulo | Sub-cláusula | Qué produce |
|---|---|---|
| 1. Solicitud | 8.2.1 | Issue nuevo con el cambio propuesto |
| 2. Aprobación | 8.2.1 | Comentario con la decisión y el análisis de impacto |
| 3. Implementación | 8.2.2 | Comentario con lo efectivamente modificado (idealmente enlazado a un commit/PR) |
| 4. Verificación | 8.2.3 | Comentario con evidencia de que el cambio funciona y no rompió nada |
| 5. Trazabilidad | 8.2.4 | Vista consolidada de todos los Issues de cambio y su estado |

## Por qué importa hacerlo así

IEC 62304 exige trazabilidad bidireccional: un auditor tiene que poder tomar cualquier cambio y
llegar hasta la solicitud que lo originó, con el historial de decisiones intermedio completo. En
Jira, el estado del cambio **no se modela con labels** (los labels son globales al sitio, no
tienen orden ni impiden saltos entre ellos) sino con el campo **Status** del propio Issue,
gobernado por un workflow real: cada estado solo permite avanzar hacia las transiciones que tiene
configuradas, así que no es posible, por ejemplo, pasar de "Pendiente de aprobación" directamente
a "Cerrado" sin pasar por los pasos intermedios — el workflow lo impide estructuralmente, no por
convención. El tablero Kanban del proyecto refleja este mismo campo Status como columnas, así que
"mover la tarjeta" y "aprobar/implementar/verificar" son la misma acción. No hace falta un
identificador `SCR-XXX` aparte: **la clave del Issue es el identificador**. El Issue `CM82-7` es
SCR-7; no hace falta llevar un contador separado ni preguntarse si un número ya está usado.

## Antes de empezar: contexto del producto y del proyecto Jira

Esta skill es genérica — no está atada a un producto médico en particular, aunque en esta prueba
de concepto opera sobre valores concretos. La primera vez que se use, o si el contexto no es
evidente, preguntá y confirmá:

1. **`cloudId` y proyecto de Jira** donde se gestionan los cambios. Valores de referencia de esta
   PoC: `cloudId` = `ac03673a-6532-47b4-9eb4-9dd6c813757e`, proyecto = `CM82` ("Gestión de Cambios
   IEC 62304 8.2 — PoC"). Si el usuario trabaja sobre otro sitio/proyecto, pedí estos datos antes
   de crear el primer Issue.
2. **Nombre del producto/software** bajo gestión de configuración.
3. **Elementos de configuración (EC)** relevantes y su clasificación de seguridad según IEC 62304
   (Clase A: sin daño posible; Clase B: daño no serio posible; Clase C: daño serio o muerte
   posible). Ej: "Módulo de Análisis Cardíaco — Clase A", "Interfaz de Usuario — Clase B".
4. **Roles disponibles en el equipo** y su nivel de autorización (ver tabla de roles más abajo). No
   hace falta que estén todos los roles — con los que aplique alcanza.

No hace falta guardar este contexto en un archivo aparte: si el proyecto tiene una página de
Confluence o un Issue fijado con este contenido, usalo como fuente; si no existe, proponé crearlo
la primera vez para no tener que volver a preguntar en usos siguientes. Reutilizalo salvo que el
usuario indique que algo cambió.

### Roles y niveles de autorización (adaptar al equipo real)

| Rol | Puede crear solicitudes | Puede aprobar |
|---|---|---|
| Arquitecto de Software | Sí | Todas las clases |
| Quality Manager / Responsable de Calidad | Sí | Clase A y auditorías |
| Director Técnico | Sí | Clase A y B |
| Líder de Desarrollo | Sí | Clase B y C |
| Usuario clínico / Ingeniero biomédico | Sí | No aprueba |

Si el usuario no aclara su rol y va a aprobar un cambio, preguntalo antes de registrar la
aprobación — es el único punto de control que impide que alguien sin autorización cierre un cambio
Clase A. Jira no valida esto de forma automática (salvo que el proyecto tenga configurado un
esquema de permisos por rol para transicionar el Issue), así que la responsabilidad de verificarlo
recae en la skill y en la disciplina del equipo.

## Cómo se organiza la información en el proyecto Jira

**Un Issue por solicitud de cambio.** El resumen (summary) sigue esta convención, para que sea
legible en el backlog/tablero sin tener que abrir cada uno:

```
título corto [Elemento de Configuración · Clase A/B/C]
```

La clasificación no se conoce todavía cuando se crea el Issue (eso lo decide el Módulo 2), así que
el resumen inicial queda como `[Elemento de Configuración · sin clasificar]` y se actualiza al
aprobar (vía `editJiraIssue`).

**El campo Status modela el estado — se transiciona, no se etiqueta.** El workflow configurado en
`CM82` tiene estos 7 estados, conectados así (nombre de transición entre paréntesis):

```
Pendiente de aprobación
  ├─(para aprobar)──────→ Aprobado, pendiente de implementación
  └─(para rechazar)─────→ Rechazado                                   [rama de rechazo temprano]

Aprobado, pendiente de implementación
  └─(Para implementar)──→ Implementado, pendiente de verificación

Implementado, pendiente de verificación
  └─(Para Verificar)────→ En Verificación

En Verificación
  ├─(Para cerrar)───────→ Cerrado
  └─(Para Rechazar)─────→ Rechazado, pendiente de corregir
                             └─(Para corregir)──→ Implementado, pendiente de verificación
```

Para transicionar un Issue: primero consultá `getTransitionsForJiraIssue` para obtener el `id` de
transición disponible desde el estado actual (los nombres pueden variar levemente; el `id` es lo
confiable), y después aplicalo con `transitionJiraIssue`. Nunca asumas el `id` de memoria — el
workflow puede cambiar.

**Labels para la clasificación únicamente** (se agregan en el Módulo 2, no antes; en Jira los
labels son globales al sitio, así que se usan solo para lo que no necesita ser exclusivo del
proyecto):

```
clase-a
clase-b
clase-c
```

**El cuerpo (description) del Issue y los comentarios posteriores son la evidencia.** Cada módulo
agrega su información al lugar que le corresponde:

| Módulo | Dónde se registra |
|---|---|
| 1. Solicitud | Description del Issue (al crearlo, vía `createJiraIssue`) |
| 2. Aprobación | Comentario nuevo (vía `addCommentToJiraIssue`) |
| 3. Implementación | Comentario nuevo (con link al commit/PR si existe) |
| 4. Verificación | Comentario nuevo |

Nunca edites o borres la description original ni comentarios previos para "actualizar" el estado
— cada paso se registra como una entrada nueva y el cambio de Status va por transición, no por
edición de texto. La secuencia completa de comentarios, con su autor y timestamp, más el historial
de transiciones (visible en el changelog del Issue), es en sí misma la bitácora auditable; no hace
falta mantener un documento narrativo aparte.

## Cómo determinar en qué módulo estás

Si el usuario no lo dice explícitamente, inferilo del pedido:

- Menciona un error, bug, problema, o pide una mejora → **Módulo 1 (Solicitud)**
- Pide evaluar, revisar, autorizar, o aprobar/rechazar una solicitud existente → **Módulo 2 (Aprobación)**
- Tiene un Issue ya aprobado y quiere documentar el desarrollo → **Módulo 3 (Implementación)**
- Quiere validar, probar o confirmar que una implementación cumple lo esperado → **Módulo 4 (Verificación)**
- Pregunta por el estado, historial, o pide una matriz/reporte de cumplimiento → **Módulo 5 (Trazabilidad)**

Si es ambiguo, preguntá directamente en qué etapa está el cambio, y pedí la clave del Issue
(`CM82-N`) si ya existe, en lugar de asumir o crear uno nuevo por las dudas.

---

## Módulo 1 — Solicitud de Cambio (8.2.1)

**Objetivo de la norma:** que todo cambio propuesto quede documentado antes de que nadie empiece a
tocar código, con suficiente detalle para que un aprobador pueda evaluar el impacto.

Pasos:
1. Recopilá con el usuario: título corto, descripción del problema/mejora, elemento(s) de
   configuración afectados, comportamiento esperado vs. observado, urgencia percibida (rutinaria /
   significativa / crítica-para-seguridad), origen del reporte, y quién solicita. Usá
   `assets/plantilla_solicitud.md` como estructura de la description del Issue.
2. Creá el Issue con `createJiraIssue` (`cloudId`, `projectKey` = `CM82`, tipo "Tarea"), con
   `summary` = `título corto [EC · sin clasificar]`. El Issue nace directamente en el estado
   inicial del workflow ("Pendiente de aprobación") — no hace falta transicionarlo.
3. Confirmá con el usuario la clave asignada (`CM82-N`) y ofrecé continuar directamente al Módulo 2
   si tiene autorización de aprobador, o indicarle a quién escalarlo si no la tiene.

No avances a Módulo 2 sin que el Issue exista — es la entrada que el aprobador necesita.

## Módulo 2 — Aprobación de Cambio (8.2.1)

**Objetivo de la norma:** decisión documentada de una persona autorizada, basada en un análisis de
impacto, antes de que el cambio se implemente.

Pasos:
1. Leé la description del Issue correspondiente (pedí la clave si no la tenés, vía `getJiraIssue`).
2. Verificá que quien aprueba tenga autorización para la clase de ese EC (tabla de roles). Si no la
   tiene, decilo explícitamente y no agregues el comentario de aprobación ni transiciones el Issue.
3. Guiá el análisis de impacto: qué otros elementos de configuración pueden verse afectados
   (especialmente si comparten interfaces con EC Clase A), qué pruebas de regresión son necesarias,
   y si el cambio requiere re-evaluación de riesgos. Este es también el momento de fijar la
   clasificación IEC 62304 definitiva del cambio, aunque el solicitante haya sugerido una distinta.
4. Agregá un comentario con `addCommentToJiraIssue` con la decisión (Aprobado / Aprobado con
   condiciones / Rechazado) y su justificación, usando `assets/plantilla_aprobacion.md` como
   estructura.
5. Si es **aprobado**: agregá el label `clase-a`/`clase-b`/`clase-c` correspondiente con
   `editJiraIssue`, actualizá el `summary` con la clasificación definitiva, y transicioná el Issue
   a "Aprobado, pendiente de implementación" (consultá `getTransitionsForJiraIssue` para el `id`
   exacto). Si es **rechazado**: transicioná a "Rechazado" — el circuito termina ahí para esa
   solicitud.

## Módulo 3 — Implementación de Cambios (8.2.2)

**Objetivo de la norma:** que lo que efectivamente se modificó en el software quede documentado y
sea trazable a la solicitud aprobada — no alcanza con el commit de código, tiene que quedar
registro de qué se hizo y por qué coincide con lo aprobado.

Pasos:
1. Confirmá que el Issue está en estado "Aprobado, pendiente de implementación" — si no lo está, no
   se documenta una implementación sin aprobación previa.
2. Si existe un commit o Pull Request que resuelve el cambio, incluí su referencia (hash, URL) en el
   comentario — es la forma de enlazar código con la solicitud, más confiable que transcribirlo a
   mano.
3. Agregá un comentario con: resumen técnico del cambio, archivos/módulos modificados, referencia
   al commit/PR, y cualquier desviación respecto de lo que decía la solicitud original. Usá
   `assets/plantilla_implementacion.md` como estructura.
4. Transicioná el Issue a "Implementado, pendiente de verificación".

## Módulo 4 — Verificación de Cambios (8.2.3)

**Objetivo de la norma:** confirmar, con evidencia objetiva, que el cambio hace lo que la solicitud
pedía y que no introdujo regresiones — especialmente crítico si el EC es Clase B o C.

Pasos:
1. Confirmá que el Issue está en estado "Implementado, pendiente de verificación" o "En
   Verificación".
2. Si todavía está en "Implementado, pendiente de verificación", transicionalo primero a "En
   Verificación" (transición "Para Verificar") para señalar que la revisión está activamente en
   curso, y no solo en cola.
3. Ayudá a definir criterios de verificación a partir de la description original del Issue (qué
   comportamiento se esperaba) — la verificación se mide contra la solicitud, no contra lo que el
   desarrollador cree que hizo.
4. Agregá un comentario con los resultados de las pruebas (funcionales, de regresión, y si aplica,
   de seguridad), quién verificó, y el veredicto. Usá `assets/plantilla_verificacion.md` como
   estructura. Idealmente quien verifica no es la misma persona que implementó.
5. Si el veredicto es "Verificado": transicioná a "Cerrado" (transición "Para cerrar"). Si es
   "Rechazado": transicioná a "Rechazado, pendiente de corregir" (transición "Para Rechazar") — desde
   ahí, una vez corregido, se vuelve a "Implementado, pendiente de verificación" (transición "Para
   corregir") y el ciclo 3-4 se repite.

## Módulo 5 — Trazabilidad (8.2.4)

**Objetivo de la norma:** poder mostrar, para cualquier cambio o cualquier elemento de
configuración, el historial completo y el estado de cumplimiento del proceso.

Esta es la única acción que no corresponde a un Issue individual sino a todo el proyecto:

1. Consultá los Issues del proyecto con `searchJiraIssuesUsingJql` (`project = CM82`), filtrando
   por Status o label de clasificación según lo que pida el usuario.
2. Para cada uno, el estado actual es directamente el campo `status.name` del Issue — no hay que
   inferirlo de labels ni de qué archivos existen, como en los diseños anteriores basados en
   Markdown local o GitHub.
3. Armá una matriz (tabla) con clave del Issue, título, elemento de configuración, clasificación
   (label `clase-*`), estado actual, y si corresponde, referencia al commit/PR asociado. Usá
   `assets/plantilla_matriz_trazabilidad.md` como estructura de referencia, adaptando las columnas
   a que ahora la fuente es la API de Jira en vez de carpetas locales.
4. Si el usuario quiere esta matriz como documento (para adjuntar a una auditoría, por ejemplo),
   generala como archivo Markdown puntual — es una foto fechada de una consulta a la API, no un
   archivo que se vaya actualizando a mano en cada módulo.
5. Si el usuario pide un recorte (solo cambios abiertos, solo Clase A, solo de un período), aplicá
   el filtro directamente en la consulta JQL en vez de sobre un documento ya generado.

---

## Regla de fondo: esto es asistencia, no es la aprobación

Esta skill acelera la redacción y mantiene la trazabilidad, pero la norma exige juicio humano en
los puntos de control — sobre todo en la aprobación (Módulo 2) y el veredicto de verificación
(Módulo 4). Redactá siempre los comentarios como borrador para que la persona autorizada los
revise y confirme antes de publicarlos como evidencia válida; no des por aprobado o verificado un
cambio porque el usuario lo pidió de forma casual — pedí la confirmación explícita del rol
correspondiente antes de comentar en su nombre y transicionar el Issue.

Cualquier acción que la skill tome sobre el proyecto Jira (crear el Issue, comentar, transicionar
estado, aplicar labels) debe quedar visible para el usuario en la misma respuesta donde ocurre — no
la ejecutes en silencio.

## Plantillas disponibles

Estas plantillas definen la estructura del contenido a usar en la description del Issue o en cada
comentario — su contenido se pega directamente en el Issue de Jira, no se guardan como archivos
aparte del proyecto:

- `assets/plantilla_solicitud.md` (description del Issue, Módulo 1)
- `assets/plantilla_aprobacion.md` (comentario, Módulo 2)
- `assets/plantilla_implementacion.md` (comentario, Módulo 3)
- `assets/plantilla_verificacion.md` (comentario, Módulo 4)
- `assets/plantilla_matriz_trazabilidad.md` (documento puntual, Módulo 5)
