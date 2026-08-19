# Ejemplos precedentes (casos reales del PID 6266)

Capa de Conocimiento de esta skill: no solo definiciones abstractas (ver `clasificacion_soup.md` y
`glosario_campos.md`), sino precedente real de cómo se ve un inventario de SOUP bien completado —
y mal completado — en proyectos que efectivamente se auditaron. Usar estos ejemplos como referencia
de nivel de detalle esperado y de cómo tratar la incertidumbre cuando el usuario no tiene todos los
datos a mano.

## Caso 1 — Marcapasos PaceStar (Clase C, mayor riesgo regulatorio)

Componente de la categoría "SOUP de base / plataforma":

| Campo | Valor |
|---|---|
| Componente | Toolchain Assembly (prob. MPLAB/HI-TECH C o similar) |
| Origen | Software comercial con contrato / licencia |
| Fabricante | Microchip / [Por completar] |
| Versión | [Por completar] |
| Propósito | Compilación y enlace del firmware en Assembly |
| Riesgos conocidos | Riesgo de obsolescencia, incompatibilidad con nuevas plataformas |
| Uso en módulo/sistema | Generación de binarios del firmware Pace |

**Qué enseña este ejemplo:** el fabricante exacto de la toolchain no estaba confirmado con certeza
(de ahí "Microchip / [Por completar]") — el inventario no inventó un dato que no tenía, dejó
constancia parcial (lo que sí se sabía) y marcó el resto como pendiente. Eso es preferible a
adivinar o a dejar el campo completamente vacío.

Componente de la categoría "Componentes internos reutilizados":

| Campo | Valor |
|---|---|
| Componente | Firmware Pace (Assembly v2.x) |
| Origen | Software heredado / interno sin documentación completa |
| Versión | v2.2I, v2.4, v2.5, v2.6, v2.7 (según archivos en repo) |
| Riesgos conocidos | Riesgo de obsolescencia, falta de validación bajo IEC 62304, ausencia de soporte activo |
| Uso en módulo/sistema | Firmware principal del marcapasos (control y temporización) |
| Referencia de Origen | Repositorio del proyecto (GitHub) |

**Qué enseña este ejemplo:** cuando existen múltiples versiones históricas coexistiendo (no una
sola versión limpia), se listan todas en el campo Versión en vez de forzar una sola — refleja la
realidad del proyecto en vez de simplificarla de forma engañosa.

## Caso 2 — Holter GBI-3SM (Clase B, riesgo moderado)

| Campo | Valor |
|---|---|
| Componente | ArialX Fonts (.c) |
| Categoría | Bibliotecas de terceros (públicas) |
| Origen | Open Source con licencia ambigua o desconocida |
| Fabricante | [Por confirmar] |
| Propósito | Mostrar texto en interfaz LCD |
| Riesgos conocidos | Infracción de licencia si reutilización no autorizada |
| Uso en módulo/sistema | Interfaz gráfica del grabador |

**Qué enseña este ejemplo — el más importante de los tres:** un componente de origen ambiguo
(fuente exacta no identificada, sin licencia clara) no se descarta del inventario ni se reclasifica
como si fuera confiable. Se documenta tal cual es: origen ambiguo, con el riesgo que eso implica
(posible infracción de licencia). Ocultar la incertidumbre sería peor que documentarla — un
inventario de SOUP existe justamente para que estos casos salgan a la luz antes de una auditoría,
no para que la auditoría los descubra primero.

## Regla general que estos tres casos ilustran

Ningún componente real llega con los diez campos completos. La calidad de un inventario de SOUP no
se mide por cuántos campos están llenos, sino por si lo que falta está marcado como tal (nunca
inventado) y si el nivel de riesgo documentado es honesto, incluso cuando el hallazgo es
incómodo (licencia ambigua, fabricante no confirmado, versión sin trazabilidad clara).
