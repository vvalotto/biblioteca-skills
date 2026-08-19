# Formulario de Contextualización del Proyecto — fuente original (PID 6266)

Esta skill releva exactamente lo que pedía `Formulario_Contextualización_Proyecto_CM.docx`, el
formulario que el equipo del PID ya usaba para alimentar a los asistentes de la Cláusula 8 antes de
que existiera esta skill. Se conserva la estructura de seis secciones tal cual, con un caso real ya
completado (`Formulario_Contextualización_Proyecto_FES.docx`, proyecto FES_PIE_EQUINO — un
estimulador eléctrico funcional portátil) como referencia de qué tan completa puede llegar a ser
una respuesta real.

## 1. Información general del proyecto

- **Nombre del proyecto.**
- **Tipo de software** (una sola opción): Software embebido / Software como dispositivo médico
  autónomo (SaMD) / Software accesorio a hardware médico.
- **Descripción breve del producto** (funcionalidad principal).
- **Clasificación IEC 62304**: Clase A / Clase B / Clase C / Aún no definida (ver
  `clasificacion_riesgo_iec62304.md`).

## 2. Alcance del sistema de gestión de configuración

- ¿Ya existe un plan de administración de configuración en la organización? (sí/no)
- ¿Se usa un procedimiento de control de versiones? (sí/no, y si sí, con qué herramienta)
- ¿Qué elementos del software se gestionan como configurables? (marcar todos los que apliquen):
  Código fuente, Documentación técnica, Requerimientos, Casos de prueba, Manuales de usuario,
  Otros (texto libre — el caso FES agregó "archivos de ingeniería de aptitud de uso (ISO 62366-1),
  archivo de gestión de riesgos (ISO 14971), prototipos").

## 3. Entorno técnico

- Herramientas de desarrollo (IDE, lenguajes, frameworks) — el caso FES lo completó con detalle:
  IDE (IAR Embedded Workbench), lenguajes de firmware (C/C++) y de aplicación (Java), frameworks de
  RTOS (ThreadX), comunicaciones (Bluetooth Stack), apps móviles (React Native).
- ¿Repositorio centralizado? (sí/no)
- ¿Herramientas de integración continua o automatización? (sí/no, y si sí, cuáles — FES usa GitHub,
  SVN y GitHub Actions).

## 4. Equipo y roles

- Cantidad de personas en el equipo (el caso FES, en vez de un número, listó los roles: líder de
  proyecto, responsable de hardware/firmware, responsable mecánico, responsable de software,
  responsable de calidad y asuntos regulatorios, consultores externos).
- ¿Hay roles formales definidos? Si sí, quién es responsable de:
  - **Gestión de configuración**
  - **Control de versiones**
  - **Validación de software**

  Estos tres roles no tienen por qué recaer en la misma persona -- en el caso FES, de hecho, no
  coinciden: gestión de configuración es el líder de proyecto, control de versiones lo comparten
  varios responsables técnicos, y validación de software es responsabilidad de calidad y asuntos
  regulatorios.

## 5. Procesos y procedimientos existentes

- ¿Procedimiento para creación y mantenimiento de repositorios? (sí/no)
- ¿Procedimiento para empaquetado y distribución de versiones? (sí/no)
- Frecuencia de generación de versiones: Bajo demanda / Semanal / Mensual / Otro (texto libre — el
  caso FES: "frecuencia variable dependiendo de áreas de desarrollo: hardware, firmware, software,
  mecánico").

## 6. Requisitos normativos y evidencias

- Qué tipo de evidencia espera el usuario del asistente (marcar todas las que apliquen): Plantilla
  de Plan de Configuración, Ejemplo instanciado del Plan de CM, Procedimientos operativos,
  Registros o matrices de trazabilidad, Otros (texto libre).

Esta sección es la más directamente conectada con el resto de la arquitectura de asistentes: es,
en esencia, el usuario anticipando qué necesita de la Capa de Salida antes de que exista el primer
artefacto. Si el usuario marca "Registros o matrices de trazabilidad", por ejemplo, es una señal
temprana de que el mapa de cobertura normativa del proyecto (Capa de Trazabilidad) le importa desde
el principio, no como un agregado posterior.
