---
name: libro-solid-maquetacion
description: >
  Sistema de producción de páginas HTML A4 para libros con identidad visual marca-valotto
  (tipografía Poppins/Lora/JetBrains Mono, paleta de colores), más una plantilla de Word
  (.docx) con la misma identidad. Usar SIEMPRE que se necesite generar, regenerar, ajustar
  o redistribuir páginas de un capítulo de un libro maquetado con este sistema, o generar
  un documento Word con la identidad "Profundidad". Cubre el ciclo completo: leer contenido
  → proponer distribución → generar HTML/docx → verificar resultado. Activar con frases
  como "generá las páginas del capítulo X", "maquetar cap0X", "reconstruí el capítulo", "la
  página N tiene espacio vacío", "redistribuí el contenido", "ajustá la distribución",
  "agregá el número de página", "este bloque de código no entra", "plantilla de Word",
  "plantilla docx". También activar si el proyecto tiene una carpeta con `contenido.md` +
  `paginas/*.html` por capítulo.
---

# Skill: Maquetación de libros en A4 (marca-valotto)

## Contexto

Sistema de maquetación de libros técnico-didácticos en páginas HTML A4, pensado para
proyectos con capítulos largos (texto + código + diagramas) que se distribuyen entre varias
páginas impresas. Cada proyecto que usa esta skill tiene su propio contenido y su propio
repositorio companion (si corresponde) — la skill no asume un libro específico.

**Estructura de carpetas típica de un proyecto:**
```
LIBRO/
├── gen_base.py            (opcional — ver "Copia por proyecto" más abajo)
├── verify_cap.py          (opcional — ver "Copia por proyecto" más abajo)
├── parte_1_.../
│   ├── cap01_.../
│   └── cap02_.../
├── parte_2_.../
│   ├── cap03_.../
│   └── ...
```
(Los nombres de parte/capítulo son libres — cada proyecto define su propia tabla de
contenidos. Lo único fijo es que cada carpeta de capítulo tiene `contenido.md` (fuente de
verdad) y `paginas/capXX_pNN.html` (salida).)

### Copia por proyecto (importante)

`scripts/gen_base.py` y `scripts/verify_cap.py`, tal como vienen empaquetados en esta skill,
son la base técnica de referencia. Pero como cada proyecto de libro persiste en su propia
carpeta y las skills instaladas son de solo lectura, **el primer capítulo de cada proyecto
nuevo debe copiar estos dos archivos a la raíz del proyecto** (ej. `LIBRO/gen_base.py`,
`LIBRO/verify_cap.py`) para que persistan entre sesiones y puedan ajustarse si el proyecto
necesita variaciones propias (otra paleta, otro pie de página, etc.). Los capítulos
siguientes cargan siempre la copia del proyecto, no la de la skill:

```python
exec(open('.../LIBRO/gen_base.py').read())
```

Si el proyecto ya tiene su propia copia con ajustes previos (revisar si existe un archivo
`CLAUDE.md` o similar con una sección de "reglas de maquetación"), usar esa copia y respetar
sus ajustes en vez de sobreescribirlos con la versión de la skill.

---

## Arquitectura de tres capas

El sistema separa tres responsabilidades:

| Capa | Archivo | Pregunta |
|------|---------|----------|
| **Estilo** | `gen_base.py` (compartido, uno por proyecto) | ¿Cómo se ve? |
| **Composición** | `capXX_layout.py` (uno por capítulo) | ¿Qué va en cada página? |
| **Salida** | `paginas/capXX_pNN.html` | El resultado final |

`gen_base.py` es la expresión técnica de la identidad marca-valotto: colores, tipografías y
componentes visuales, más las 4 reglas de composición descriptas más abajo. Se crea una sola
vez por proyecto y todos los capítulos lo usan.

**Antes de cualquier trabajo:** verificar si el proyecto ya tiene su propio
`.../LIBRO/gen_base.py`. Si no existe, copiarlo desde `scripts/gen_base.py` (empaquetado en
esta skill) a la raíz del proyecto.

---

## Las 4 reglas de composición

Estas reglas se verifican en cada capítulo, nuevo o existente. Las dos primeras están
implementadas en el CSS de `gen_base.py`; las otras dos son criterios que aplicar a mano al
distribuir contenido en `capXX_layout.py`.

### 1. Número de página arriba a la derecha

Todas las páginas de contenido (no la portada) muestran el número de página en el encabezado,
a la derecha del título del capítulo. `content_page()` acepta un parámetro `page_num` — cada
llamada a `save()`/`page()` para una página de contenido debe pasarlo (ej. `page_num='04'`).
Sin este parámetro el número simplemente no aparece — es un error fácil de cometer por
omisión, no de sintaxis.

### 2. El contenido llega hasta 1,5cm del borde inferior real de la hoja

El pie de página (título del libro + referencia de capítulo) se redujo al mínimo
indispensable para que el cuerpo y el sidebar puedan extenderse mucho más antes de toparse
con él, dejando solo 15mm de margen fijo por debajo del pie. Esto se traduce en la constante
`AVAIL` que usa `verify_cap.py` para estimar overflow: **248mm** disponibles por página
(antes 218mm, con un pie más alto y un hueco de ~40mm sin usar entre el contenido y el pie).

### 3. Bloque de código que no entra en la página → dividirlo en dos

Si al estimar la altura acumulada un `code_block(...)` haría superar los 248mm disponibles,
no lo empujes entero a la página siguiente: cortalo en un punto limpio (nunca a mitad de un
método o de una expresión) y generá dos bloques —

```python
code_block(fname, lang, CODIGO_PARTE_A, 'Lista N.N', caption_a)
# ...resto de la página...
# página siguiente:
code_block(fname, lang, CODIGO_PARTE_B, 'Lista N.N (cont.)', caption_b)
```

El lector nunca debería notar que el bloque se partió, salvo por el "(cont.)" en el epígrafe.

### 4. Figura que no entra en la página → figura flotante

Un `diagram_block(...)` (a diferencia del código) **no se divide nunca** — una figura cortada
a la mitad no tiene sentido visual. Si no entra en la página actual, pasa entera a la página
siguiente, y el texto que la sigue en `contenido.md` —siempre que sea de la misma sección—
sube a ocupar el espacio que la figura deja libre en la página actual. Es decir: el texto se
reordena alrededor de la figura, la figura no se reordena nunca.

Esto es exactamente el comportamiento de una figura "flotante" en un sistema de maquetación
tradicional (LaTeX, InDesign): el contenido textual fluye para no dejar huecos, la imagen
mantiene su integridad.

---

## Flujo de trabajo

### 1. Leer y parsear contenido

```python
# Leer el contenido.md del capítulo
contenido = open('.../capXX_NOMBRE/contenido.md').read()
```

Identificar los bloques del contenido en orden:
- Párrafos de texto (contar palabras de cada uno)
- Títulos h2 / h3 (marcan inicio de sección)
- Bloques de código (mermaid o python)
- Menciones a diagramas SVG
- Bloques de callout ("En la terminal", "Para recordar", etc.)
- Conversaciones de pasillo (van al **sidebar**, no a la columna principal — ver más abajo)
- Bloques de reflexión (también van al **sidebar**)

### 2. Estimar la altura visual de cada bloque

Calcular la altura acumulada (Σmm) **elemento por elemento**, usando estas fórmulas
calibradas empíricamente (ver nota de recalibración al final de esta sección):

```
CONSTANTES
  Disponible por página : 248mm  (260mm page-body − 6mm padding × 2)
  Columna .mn           : 131mm de ancho
  Palabras por línea    : 14    (Poppins 9.5pt en 131mm)
  Altura de línea       : 5.3mm (9.5pt × line-height 1.6)
  margin-bottom párrafo : 3mm

FÓRMULAS
  párrafo(N palabras)    = ceil(N / 14) × 5.3 + 3        mm
  h2                     = 13                             mm
  h3                     = 10                             mm
  divider                = 9                              mm
  code_block(N líneas)   = 7 + N × 4.26 + 6 + 7 + 6     mm   (header+body+caption+márgenes)
  diagram_block(W×H svg) = 7 + 125 × H/W + 7 + 6         mm   (W,H del atributo viewBox)
  table(N filas dato)    = 10 + N × 8                    mm
  callout(N ítems)       = 8 + N × 9                     mm

ZONAS
  > 248mm    → ⚠ OVERFLOW — partir la página en ese punto (reglas 3 y 4)
  233–248mm  → △ ajustado — aceptable, pero con margen mínimo
  < 183mm    → página visualmente vacía — subir contenido de la siguiente
```

En el layout spec, anotar el Σmm acumulado tras cada elemento. Si la suma supera 248mm antes
de terminar el contenido, ese elemento abre una nueva página (o se divide, según reglas 3/4).

**Nota de recalibración:** estas fórmulas fueron calibradas por primera vez sobre un capítulo
de referencia con el límite anterior (218mm). El límite de 248mm es una estimación derivada
de la geometría CSS (regla 2), pendiente de recalibrar empíricamente contra el primer
capítulo que se maquete con el límite nuevo — si `verify_cap.py` reporta sistemáticamente
overflow o páginas muy livianas incluso con estimaciones cuidadosas, ajustar `AVAIL` en
`verify_cap.py` (y esta tabla) antes de seguir.

### 3. Proponer el layout spec

Crear un plan explícito antes de escribir código, y **presentarlo al usuario antes de
generar el HTML** — puede aprobarlo o pedir ajustes. Formato:

```python
LAYOUT = [
    # P02 — Sección intro + inicio de sección X
    {
        'pagina': 'p02',
        'sidebar': ['sb_num("2.1", "Título sección")', 'sb_nota("texto nota")'],
        'main': ['H2_INTRO', 'P_INTRO_1', 'P_INTRO_2', 'DIVIDER', 'H2_SECCION'],
        'altura_estimada_mm': 228,
    },
    # P03 — Diagrama + continuación
    {
        'pagina': 'p03',
        'sidebar': ['sb_num("2.2", "...")', 'sb_nota("...")'],
        'main': ['P_SECCION_1', 'DIAGRAM_SVG', 'P_SECCION_2'],
        'altura_estimada_mm': 210,
    },
]
```

Para capítulos grandes (más de 6-7 páginas de contenido), conviene resumir el plan en una
tabla o lista corta en vez de volcar el detalle completo — el objetivo es que el usuario
pueda aprobar la distribución general, no auditar cada párrafo.

### 4. Generar los archivos HTML

Cargar `gen_base.py` (la copia del proyecto, no la de la skill — ver "Copia por proyecto") y
escribir el generador del capítulo:

```python
exec(open('.../LIBRO/gen_base.py').read())

OUT = '.../LIBRO/parte_X/capXX_nombre/paginas'
PAGE_RULE = '\n    @page { size: A4; margin: 0; }\n'

def save(fname, body_html, page_num=''):
    path = OUT + '/' + fname + '.html'
    html = page_head(fname)
    html = html.replace('</style>', PAGE_RULE + '  </style>', 1)
    html += content_page(RUNNING, body_html, page_num=page_num)
    html += page_foot()
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
```

Recordá pasar `page_num` en cada llamada a `save()` salvo en la portada (regla 1).

### 5. Verificar el resultado

Después de ejecutar `python3 capXX_layout.py`, **siempre** correr:

```bash
python3 verify_cap.py ./paginas -v
```

`verify_cap.py` debería vivir en la raíz del proyecto (copiado ahí junto con `gen_base.py` la
primera vez, o desde `scripts/verify_cap.py` de esta skill si el proyecto todavía no tiene
copia propia). Copiarlo a la carpeta `paginas/` de cada capítulo nuevo, o ejecutarlo apuntando
al directorio correspondiente.

**Interpretar el output:**

| Símbolo | Significado | Acción |
|---------|------------|--------|
| `✓  libre: Xmm` | Página dentro del límite | Ninguna |
| `△  ajustado` | Menos de 15mm de margen | Vigilar; aceptable |
| `⚠  OVERFLOW +Xmm` | Contenido excede el límite | Ver el `◄ CORTE` y aplicar regla 3 (código) o regla 4 (figura) sobre ese elemento |

**Regla de workflow:** no reportar resultados al usuario ni dar el trabajo por terminado hasta
que `verify_cap.py` confirme que no hay `⚠ OVERFLOW`. Si los hay, corregirlos en
`capXX_layout.py` (dividiendo el bloque de código o flotando la figura según corresponda),
regenerar, y volver a verificar.

---

## Identidad visual (marca-valotto)

### Paleta de colores

```css
--deep:  #0B2C42   /* fondo oscuro, cabeceras */
--paper: #FBF7EF   /* papel, fondo de página */
--ink:   #102A3A   /* texto principal */
--rule:  #D6E4EC   /* líneas, bordes */
--sky:   #6FB6D9   /* azul medio, acento */
--amber: #E2933B   /* ámbar, acento cálido */
--mist:  #8FC6E3   /* azul claro */
```

### Tipografías

```css
/* Cuerpo — texto de párrafos, notas, sidebar */
font-family: 'Poppins', 'Segoe UI', Arial, sans-serif;

/* Títulos y reflexiones — h1, h2, h3, sb-reflexion */
font-family: 'Lora', Georgia, serif;

/* Código — bloques de código, nombres de clase */
font-family: 'JetBrains Mono', 'Courier New', monospace;
```

`page_head()` incluye el import de Google Fonts como respaldo si las fuentes no están
instaladas localmente.

---

## Componentes disponibles

Ver `references/componentes.md` para el catálogo completo con firmas y ejemplos.

### Resumen rápido — Sidebar

| Función | Cuándo usar |
|---------|-------------|
| `sb_num(num, titulo)` | Inicio de sección (ej. "8.1", "Patrón Strategy") |
| `sb_nota(*paras)` | Contexto o dato adicional sobre el contenido |
| `sb_reflexion(*paras)` | Bloque de reflexión — normalmente al final del capítulo |
| `sb_pasillo(exchanges)` | Conversación entre dos voces (ej. Junior/Senior) |

### Resumen rápido — Main column

| Función / elemento | Cuándo usar |
|-------------------|-------------|
| `'<h2 class="section-heading">...'` | Inicio de sección principal |
| `'<h3 class="subsection-heading">...'` | Subsección |
| `'<p class="dropcap">...'` | Solo primer párrafo del capítulo (p02) |
| `'<p>...'` | Párrafos normales |
| `divider()` | Separación visual entre secciones |
| `callout(titulo, html)` | Caja destacada ("En la terminal", "Para recordar") |
| `diagram_block(titulo, subtitulo, svg, fig, caption)` | Diagrama SVG con epígrafe (nunca se divide — regla 4) |
| `code_block(fname, lang, code_html, fig, caption)` | Bloque de código con highlight (se puede dividir — regla 3) |

### Portada (p01)

La portada tiene su propia estructura. Ver `references/componentes.md` → sección "Portada".
La función `page_head(fname)` para portada usa la clase `chapter-cover`. El capítulo N tiene
el número grande como pseudo-elemento `::before { content: attr(data-chapter); }`.

---

## Convenciones de archivos

```
paginas/
├── cap08_ejemplo_p01.html   ← portada
├── cap08_ejemplo_p02.html   ← primera página de contenido
└── cap08_ejemplo_pNN.html

Variables RUNNING y OUT en cada generador:
RUNNING = 'Cap. 08 — Título del capítulo'
OUT = '.../LIBRO/parte_X/cap08_ejemplo/paginas'
```

### Nombres de archivo

`cap{XX}_{slug}_p{NN}.html` — XX con cero adelante, slug en snake_case, NN con cero adelante.

---

## Notas importantes

- `@page { size: A4; margin: 0; }` SIEMPRE al nivel raíz del CSS (no dentro de `@media
  print`). Esto suprime los encabezados y pies de página del navegador al imprimir.
- El sidebar tiene `border-right: 1px solid var(--rule)` — es la línea separadora vertical.
- Los `::before` de `.sb-nota`, `.sb-reflexion`, `.sb-pasillo` generan las etiquetas "Nota",
  "Reflexión", "Pasillo" automáticamente — no escribirlas en el HTML.
- Los SVG de ilustraciones de portada van DESPUÉS del `cover-footer` en el HTML (orden
  importa para z-index).
- El pie de página tiene `margin-bottom: 15mm` fijo (regla 2) — no quitarlo al ajustar estilos
  de un proyecto puntual, es lo que garantiza el margen inferior real de la hoja impresa.

---

## Plantilla de Word (.docx)

Además del sistema de páginas HTML, existe una **plantilla de Word** que traslada la misma
identidad visual (paleta, tipografías, header/footer, sidebar, callouts, portada de capítulo)
a un documento `.docx` de flujo continuo — útil para informes, apuntes o cualquier documento
que no se vaya a maquetar página por página como el libro.

Archivos en `assets/plantilla-word/`:
- `plantilla-profundidad.docx` — plantilla lista para usar/editar en Word.
- `build.js` — script Node (librería `docx`) que la genera. Regenerar con `node build.js`
  desde esa carpeta (requiere `assets/icono.png` y `assets/cover-wave.png`, incluidos).

**Qué incluye:**
- Portada tipo "portada de capítulo" a sangre completa (fondo `--deep`, línea vertical ámbar
  a 44mm, breadcrumb + rótulo de capítulo, categoría, título, subtítulo, tags, pie) — sin
  header/footer de página y sin franjas del papel (márgenes de header/footer en 0).
- Índice en página aparte con márgenes normales.
- Header/footer de contenido: referencia de capítulo + N° de página (ámbar) arriba; título
  del libro + referencia de capítulo abajo.
- Bloque de dos columnas (sidebar 44mm + columna principal) con `sb_num` y notas laterales
  sin caja de fondo (equivalente a `sb_nota`/`sb_reflexion`).
- `sectionHeading()` / `subsectionHeading()` — equivalentes a `.section-heading` (deep +
  subrayado ámbar) y `.subsection-heading` (sky).
- `terminalBlock()` — equivalente al `callout()` de columna principal (fondo `F1EFE8`,
  borde izquierdo sky) para "En la terminal" y similares.
- `codeBlock()` — bloque de código con fondo oscuro, y código inline con fondo sombreado.

**Cuándo usarla:** cuando el pedido sea por un documento `.docx`/Word (no páginas HTML de
libro) pero deba mantener la identidad "Profundidad". Si se piden cambios de estilo,
editar `build.js` y regenerar en vez de tocar el `.docx` a mano.
