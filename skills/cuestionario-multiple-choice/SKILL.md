---
name: cuestionario-multiple-choice
description: "Genera cuestionarios de opción múltiple con 4 posibles respuestas a partir de fuentes documentales (PDFs, texto, archivos Word o Markdown). Usar este skill siempre que el usuario pida 'hacé preguntas sobre este material', 'generá un cuestionario de múltiple choice', 'armá preguntas de selección múltiple', 'creá un examen a partir de esto', 'hacé un quiz sobre este tema', o cuando se proporcione material de estudio y se quiera evaluación. Admite dos modos: modo docente (con respuesta correcta y justificación) y modo alumno (solo preguntas, para tomar el examen)."
---

# Cuestionario de Opción Múltiple

Este skill genera cuestionarios de opción múltiple a partir de fuentes documentales. Es una herramienta pensada para el contexto universitario: sirve tanto para preparar instancias de evaluación formal como para que los alumnos repasen contenidos antes de un parcial.

## Qué recibe el usuario

El usuario puede proporcionar las fuentes en cualquiera de estos formatos:
- Texto pegado directamente en el chat
- Archivos PDF adjuntos
- Archivos Word (.docx) o Markdown (.md)
- Combinación de varios de los anteriores

Si no se proporcionan fuentes, pedir el material antes de continuar.

## Parámetros a confirmar antes de generar

Siempre preguntar lo siguiente si no está explícito en el mensaje del usuario. Hacer todas las preguntas en un solo mensaje, no una por una.

- **Cantidad de preguntas** — preguntar siempre, sin asumir ningún valor
- **Modo de output** — preguntar si quiere modo docente (con respuesta y justificación) o modo alumno (solo preguntas); default: modo docente
- **Formato de exportación** — preguntar si quiere el resultado en Markdown (.md), Word (.docx) o PDF; default: Markdown

La dificultad puede asumirse como mixta (fácil/media/difícil en proporción 30/50/20) salvo que el usuario la especifique.

## Dos modos de output

### Modo docente (default)
Incluye la respuesta correcta marcada y una justificación breve. Útil para preparar el material de corrección o compartir con alumnos después del examen.

### Modo alumno
Solo preguntas y opciones, sin indicar respuesta correcta. Listo para ser entregado como instrumento de evaluación o autoevaluación.

El usuario puede pedir el modo explícitamente: "modo alumno", "sin respuestas", "con respuestas", "con justificación", etc.

## Cómo generar buenas preguntas

El objetivo es construir preguntas que evalúen comprensión real, no memorización literal. Tener en cuenta:

- Basar cada pregunta en un concepto o idea relevante del material fuente, no en detalles triviales.
- Los distractores (opciones incorrectas) deben ser plausibles — errores conceptuales comunes, no disparates. Cuanto más tentador sea el distractor, mejor discrimina la pregunta.
- Variar la forma de la pregunta: puede ser definición, aplicación de concepto, comparación entre ideas, identificación de error, o interpretación de un ejemplo.
- Evitar preguntas cuya respuesta se deduce por el proceso de eliminación sin conocer el tema.
- No usar "todas las anteriores" ni "ninguna de las anteriores" como opciones.

## Formato de output

Usar siempre esta estructura para cada pregunta:

---

**Pregunta N.** [Enunciado claro y preciso]

a) [Opción]
b) [Opción]
c) [Opción]
d) [Opción]

*(Solo en modo docente)*
✅ **Respuesta correcta: X)** — [Justificación de 1-2 líneas que explica por qué es correcta y por qué las otras no lo son, si aplica]

---

## Al finalizar

Al terminar el cuestionario, agregar un breve resumen:
- Temas cubiertos por las preguntas
- Distribución de dificultad (si se especificó)
- Modo en que se generó (docente / alumno)

Si el usuario quiere el cuestionario en el otro modo (ej: ya vio el modo docente y quiere el modo alumno para compartir), regenerar solo el listado de preguntas sin las respuestas — no hace falta explicar el proceso de nuevo.
