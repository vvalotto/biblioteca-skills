# libro-solid-maquetacion

Sistema de producción de páginas HTML A4 para libros técnico-didácticos con la identidad visual
marca-valotto, más una plantilla de Word (.docx) con la misma identidad. Cubre el ciclo completo:
leer contenido → proponer distribución de página → generar HTML/docx → verificar overflow.

## Cuándo se activa

Al generar, regenerar, ajustar o redistribuir páginas de un capítulo de un libro maquetado con
este sistema, o al generar un documento Word con la identidad "Profundidad". También si el
proyecto tiene una carpeta con `contenido.md` + `paginas/*.html` por capítulo.

## Arquitectura de tres capas

| Capa | Archivo | Pregunta |
|------|---------|----------|
| Estilo | `gen_base.py` (uno por proyecto) | ¿Cómo se ve? |
| Composición | `capXX_layout.py` (uno por capítulo) | ¿Qué va en cada página? |
| Salida | `paginas/capXX_pNN.html` | El resultado final |

**Importante:** `scripts/gen_base.py` y `scripts/verify_cap.py` de esta skill son la base
técnica de referencia — cada proyecto de libro debe copiarlos a su propia raíz (las skills
instaladas son de solo lectura) para que persistan entre sesiones y puedan ajustarse.

## Las 4 reglas de composición

1. Número de página arriba a la derecha en cada página de contenido.
2. El contenido llega hasta 1,5cm del borde inferior real de la hoja (248mm disponibles).
3. Bloque de código que no entra en la página → se divide en dos, nunca a mitad de una expresión.
4. Figura que no entra en la página → pasa entera a la página siguiente (nunca se divide); el
   texto sube a llenar el hueco (comportamiento de figura "flotante").

## Entradas

- `contenido.md` de cada capítulo (fuente de verdad).

## Salidas

- `paginas/capXX_pNN.html` por capítulo, verificados con `verify_cap.py` (sin `⚠ OVERFLOW`) antes
  de darse por terminados.
- Opcionalmente, un documento `.docx` con la misma identidad, generado desde
  `assets/plantilla-word/build.js`.

## Relación con otras skills

Expresa técnicamente la identidad de [`marca-valotto`](../marca-valotto/) (misma paleta y
tipografías) en un sistema de maquetación de libro.

## Archivos

- `scripts/gen_base.py` — capa de Estilo: colores, tipografías, componentes visuales, reglas de
  composición 1 y 2 (CSS).
- `scripts/verify_cap.py` — verifica overflow de cada página generada contra el límite de 248mm.
- `references/componentes.md` — catálogo completo de componentes (sidebar y columna principal)
  con firmas y ejemplos.
- `assets/plantilla-word/` — `plantilla-profundidad.docx` y `build.js` (script Node con la
  librería `docx` para regenerarla).
