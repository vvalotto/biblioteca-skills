# cuestionario-multiple-choice

Genera cuestionarios de opción múltiple (4 opciones) a partir de fuentes documentales, pensado
para contexto universitario: preparar instancias de evaluación formal o repaso de alumnos antes
de un parcial.

## Cuándo se activa

Cuando el usuario pide "hacé preguntas sobre este material", "generá un cuestionario de múltiple
choice", "armá preguntas de selección múltiple", "creá un examen a partir de esto", o provee
material de estudio y quiere evaluación.

## Entradas

- Fuentes documentales: texto pegado, PDFs, Word (.docx) o Markdown adjuntos, o combinación.
- Cantidad de preguntas (siempre se pregunta, sin asumir default).
- Modo de output: docente (con respuesta y justificación, default) o alumno (solo preguntas).
- Formato de exportación: Markdown (default), Word o PDF.
- Dificultad: mixta 30/50/20 (fácil/media/difícil) salvo que se especifique otra.

## Salidas

Cuestionario con preguntas de opción múltiple (a/b/c/d), en modo docente o alumno según lo
pedido, más un resumen final (temas cubiertos, distribución de dificultad, modo generado).

## Archivos

- `SKILL.md` — instrucciones completas para Claude: cómo construir buenas preguntas (distractores
  plausibles, variedad de formato), formato de output exacto, y cómo regenerar en el otro modo
  sin repetir el proceso completo.
