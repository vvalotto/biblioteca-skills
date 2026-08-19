---
name: iec62304-8-1-2-inventario-soup
description: >-
  Releva y clasifica los componentes de software de terceros (SOUP — Software Of Unknown
  Provenance) usados en un producto médico, para la subcláusula 8.1.2 de IEC 62304. Usar SIEMPRE
  que el usuario mencione "SOUP", "inventario SOUP", "software de origen desconocido",
  "componentes de terceros", "cláusula 8.1.2", "IEC 62304" en el contexto de identificación de
  configuración, o cuando necesite registrar librerías, drivers, firmware externo, SDKs o software
  heredado que use un sistema de software médico. Requiere que exista contexto de proyecto generado
  por la skill contextualizacion-proyecto -- si no existe, aplicá esa skill primero.
  Produce un sobre de evidencia genérico para que la skill compartida de Salida/Trazabilidad
  (adaptador a archivo, Excel o base de datos) genere el artefacto final. Migrado del
  GPT_8.1.2_InventarioSOUP construido en el PID 6266.
---

# Inventario de SOUP — IEC 62304 Cláusula 8.1.2

## Qué hace esta skill

Ayuda a relevar y clasificar los componentes de software de terceros que exige documentar la
subcláusula 8.1.2 de IEC 62304 (bibliotecas, sistemas operativos embebidos, drivers, firmware
externo, SDKs, software heredado). Esta skill se ocupa de la parte que es genuinamente específica
de SOUP — qué preguntar, cómo clasificar, qué reglas de completitud aplicar — y **delega en dos
skills compartidas** todo lo que no es específico de esta cláusula:

| Capa | Quién la cubre |
|---|---|
| 1. Entrada | `contextualizacion-proyecto` — esta skill NO pide contexto propio, lo lee |
| 2. Orquestación | Esta skill — sección "Cómo relevar cada componente" |
| 3. Conocimiento | Esta skill — `reference/` |
| 4. Salida | `iec62304-salida-trazabilidad` — recibe el sobre que genera esta skill |
| 5. Trazabilidad | La misma skill `iec62304-salida-trazabilidad` |

Esto es un cambio respecto de una versión anterior de esta skill, que tenía las 5 capas embebidas
adentro suyo (pedía contexto por su cuenta y escribía el `.xlsx` final directamente). Se separó
para que el mismo contexto de proyecto y el mismo mecanismo de evidencia/trazabilidad sirvan
también para el Listado de Ítems de Configuración (8.1.1), Control de Cambios (8.2), y cualquier
cláusula que se agregue después — sin repetir la lógica de entrada y salida en cada una.

## Antes de empezar: leer el contexto, no volver a pedirlo — Capa de Entrada delegada

1. Buscá un archivo `contexto_*.json` en el directorio de trabajo (lo produce la skill
   `contextualizacion-proyecto`).
2. Si existe, leelo y usá su bloque `actual` (clasificación de riesgo, `responsables.gestion_configuracion`,
   entorno técnico, y el resto de las seis secciones) — no le vuelvas a preguntar esto al usuario.
3. Si no existe, decíselo al usuario y aplicá primero las instrucciones de
   `contextualizacion-proyecto` (o pedile que la corra) antes de continuar. No generes
   evidencia SOUP sin contexto — `scripts/construir_evidencia_soup.py` lo exige y falla si no lo
   encuentra.
4. Si la clasificación de riesgo del contexto sigue en "Aún no definida", decíselo al usuario y no
   sigas adelante — `construir_evidencia_soup.py` también lo rechaza explícitamente.

Recién con el contexto resuelto, pedí la lista inicial de componentes SOUP que el usuario ya
identifica — no hace falta que la tenga completa ni clasificada. Si no tiene una lista armada,
ayudalo a construirla preguntando por capas típicas de un sistema: sistema operativo o RTOS,
toolchain/compilador, bibliotecas de cifrado o comunicación, drivers de sensores/periféricos,
firmware de terceros, y cualquier módulo interno reutilizado de otro proyecto.

## Cómo relevar cada componente — Capa de Orquestación

Seguí esta secuencia por cada componente, no una conversación abierta sin estructura:

1. **Nombre del componente.** Preguntalo primero, siempre.
2. **Categoría funcional** (una de las seis de `reference/clasificacion_soup.md`, tabla 1) — si el
   usuario no la sabe, proponé la que mejor calce según la descripción del componente y confirmá
   antes de registrarla.
3. **Origen** (tabla 2 del mismo documento) — ver `reference/ejemplos_precedentes.md` para cómo
   tratar el caso de origen ambiguo: se documenta como tal, no se oculta ni se asume lo mejor.
4. **Resto de los campos**, en el orden del glosario (`reference/glosario_campos.md`): Fabricante,
   Versión, Propósito, Riesgos conocidos, Documento fuente, Uso en módulo/sistema, Fecha de
   inclusión, Referencia de Origen.
5. Repetí para el siguiente componente. Al final de la lista, mostrale al usuario un resumen por
   categoría antes de generar el sobre de evidencia.

Reglas que se aplican durante todo el relevamiento:

- No dejes un campo sin completar de forma silenciosa — preguntá primero; el script marca
  `[Por completar]` automáticamente en lo que falte.
- Mantené consistencia en nombres y números de versión entre componentes relacionados.
- Evitá duplicados — el script avisa por consola si detecta el mismo componente+versión repetido
  dentro de la misma corrida.
- El resultado tiene que poder usarse tal cual como evidencia de cumplimiento — no generes contenido
  de relleno ni inventes valores para que "quede completo" (ver `reference/ejemplos_precedentes.md`,
  caso Holter: documentar honestamente un hallazgo incómodo es preferible a maquillarlo).

## Base de conocimiento — Capa de Conocimiento

- `reference/clasificacion_soup.md` — las seis categorías funcionales y las cinco categorías de
  origen, con ejemplos.
- `reference/glosario_campos.md` — definición de cada campo del inventario.
- `reference/ejemplos_precedentes.md` — tres casos reales del PID 6266 (Marcapasos PaceStar, Holter
  GBI-3SM) como precedente de calidad y honestidad en el relevamiento.

## Cómo generar el sobre de evidencia — entrega a la Capa de Salida

Esta skill **no genera el `.xlsx` final ni escribe trazabilidad** — eso lo hace la skill
compartida `iec62304-salida-trazabilidad`. Lo que hace esta skill es entregarle un sobre listo
para usar, sin que esa skill necesite saber nada de SOUP:

1. Armá un JSON con `proyecto` y la lista de `componentes` relevados (ya **sin** bloque `contexto`
   — eso ahora se lee del archivo de la skill de Contextualización, no se repite acá).
2. Corré:
   ```
   python3 scripts/construir_evidencia_soup.py datos.json evidencia_soup_<Proyecto>.json
   ```
   Si no encuentra `contexto_<slug>.json` para este proyecto, o si el contexto existe pero le
   falta clasificación de riesgo o responsable, el script falla y te dice qué correr antes — no
   sigue sin eso.
3. El archivo generado (`evidencia_soup_<Proyecto>.json`) tiene la cláusula, el proyecto, la
   referencia al contexto, y los componentes agrupados por categoría en forma de tabla genérica
   (`grupos`: nombre + columnas + filas) — es el formato que cualquier adaptador de la skill de
   Salida (archivo, Excel, base de datos) sabe interpretar sin conocer las seis categorías de SOUP.
4. Pasá ese sobre a la skill `iec62304-salida-trazabilidad`:
   ```
   python3 scripts/generar_salida.py evidencia_soup_<Proyecto>.json
   ```
   (ese script vive en la skill de Salida, no en esta). Con eso quedan dos archivos: el
   `Inventario_SOUP_<Proyecto>.xlsx` final, y `Trazabilidad_<Proyecto>.xlsx` actualizado con la
   fila de la subcláusula 8.1.2 completada.
5. Compartí ambos archivos con el usuario.

## Encadenamiento con el resto de la suite 8.1.x

El Listado de Ítems de Configuración de la subcláusula 8.1.1 (pendiente de migrar) debería seguir
el mismo patrón: leer contexto de `contextualizacion-proyecto`, mantener su propia
Orquestación y Conocimiento, y entregar un sobre de evidencia con `clausula: "8.1.1"` a la misma
skill de Salida que va a usar esta.

## Archivos de esta skill

- `assets/Plantilla_Inventario_SOUP.xlsx` — plantilla original del GPT (referencia del layout de
  columnas esperado; ya no es un input obligatorio del script, que arma sus columnas desde
  `CAMPOS` directamente).
- `scripts/construir_evidencia_soup.py` — lee el contexto del proyecto, releva y valida los
  componentes, y genera el sobre de evidencia para la skill de Salida.
- `reference/clasificacion_soup.md`, `reference/glosario_campos.md`,
  `reference/ejemplos_precedentes.md` — base de conocimiento de esta cláusula.
