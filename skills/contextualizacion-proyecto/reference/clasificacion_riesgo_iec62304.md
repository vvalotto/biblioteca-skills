# Clasificación de seguridad del software — IEC 62304

Clasificación de riesgo que la norma exige asignar a nivel de SISTEMA SOFTWARE (y, en cascada, a
cada ELEMENTO SOFTWARE). Determina el rigor exigido en el resto de los procesos de la norma —
incluyendo, para el Capítulo 8 de Administración de la Configuración, el nivel de escrutinio
esperable sobre la documentación, aunque las ocho subcláusulas del capítulo apliquen por igual a
las tres clases.

| Clase | Definición |
|---|---|
| Clase A | El software no puede contribuir a una situación peligrosa, o puede contribuir a una situación peligrosa que no resulta en daño alguno. |
| Clase B | El software puede contribuir a una situación peligrosa que resulta en daño **no serio**. |
| Clase C | El software puede contribuir a una situación peligrosa que resulta en **daño serio o muerte**. |
| Aún no definida | Estado transicional explícito -- el proyecto está en una etapa donde el análisis de riesgo todavía no se hizo o no se cerró. No es un error ni una omisión: es un cuarto valor válido, tomado del formulario de contextualización original del PID (`Formulario_Contextualización_Proyecto_CM.docx`), que permite iniciar la contextualización sin bloquear todo el proceso. |

**Quién la define:** normalmente surge de un análisis de riesgo previo (ISO 14971) sobre el
producto médico completo, no es una decisión que este asistente tome por su cuenta. Si el usuario
no la tiene definida todavía, no se la asignes vos — registrá "Aún no definida" en vez de forzar una
respuesta.

**"Aún no definida" sirve para arrancar la contextualización, no para generar evidencia.** Esta
skill acepta ese valor sin bloquear la creación del contexto. Pero cualquier skill de cláusula que
dependa de este contexto para generar un artefacto normativo (inventario SOUP, listado de ítems de
configuración, etc.) debe rechazar seguir adelante mientras la clasificación siga en ese estado --
generar evidencia de cumplimiento sin saber la clase de riesgo del producto no tiene sentido, aunque
sí tenga sentido *empezar a relevar el contexto* sin ella todavía resuelta.

**Por qué se pide una sola vez, acá, y no en cada asistente de cláusula:** la clasificación es una
propiedad del proyecto/sistema, no de cada artefacto normativo que se genera sobre él. Pedirla de
nuevo en cada asistente (SOUP, Listado de Ítems de Configuración, Control de Cambios...) arriesga
que dos artefactos del mismo proyecto queden con clasificaciones distintas por un error de tipeo o
una respuesta apurada.
