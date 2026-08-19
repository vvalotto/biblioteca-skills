# Catálogo de componentes — maquetación A4 (marca-valotto)

## Portada (p01)

Estructura HTML obligatoria. El número de capítulo va en el atributo `data-chapter` del
contenedor:

```python
body_p01 = (
    f'<div class="chapter-cover" data-chapter="08">\n'
    '  <p class="cover-breadcrumb">Parte III · La arquitectura que emerge</p>\n'
    '  <p class="cover-part">Cap&iacute;tulo 08</p>\n'
    '  <div class="cover-body">\n'
    '    <p class="cover-principle">Cap&iacute;tulo 08</p>\n'
    '    <h1 class="cover-title">T&iacute;tulo del<br>cap&iacute;tulo</h1>\n'
    '    <p class="cover-subtitle">Subtítulo descriptivo...</p>\n'
    '    <div class="cover-tags">\n'
    '      <span class="cover-tag">Tag primario</span>\n'
    '      <span class="cover-tag secondary">Tag secundario</span>\n'
    '    </div>\n'
    '  </div>\n'
    '  <div class="cover-footer">\n'
    f'    <span class="cover-footer-text">{BOOK_TITLE}</span>\n'
    '    <span class="cover-footer-author">Nombre del autor</span>\n'
    '  </div>\n'
    + SVG_ILUSTRACION +   # ← SVG de ilustración, DESPUÉS del footer
    + COVER_WAVE +         # ← SVG de ola decorativa, al final
    '</div>\n'
)
```

`BOOK_TITLE` viene de `gen_base.py` (ver SKILL.md § "Copia por proyecto") — no hardcodear el
título del libro ni el nombre del autor en cada `capXX_layout.py`, definirlos una sola vez ahí.

**Ola decorativa estándar:**
```python
COVER_WAVE = '''<svg class="cover-wave" viewBox="0 0 800 200" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M0,100 C200,40 400,160 600,80 C700,40 750,90 800,60 L800,200 L0,200 Z" fill="#6FB6D9"/>
  <path d="M0,130 C150,80 350,170 550,110 C680,70 740,120 800,90 L800,200 L0,200 Z" fill="#2D6E8E"/>
</svg>'''
```

**Guardar portada:**
```python
# La portada usa cover_page(), no content_page() — no lleva número de página (regla #1)
html = page_head('cap08_patrones_p01') + cover_page(body_p01) + page_foot()
```

---

## Página de contenido — estructura base

Todas las páginas de contenido (p02 en adelante) usan esta estructura de tres columnas:

```python
body_pNN = (
    '<div class="sb">' + sb_contenido + '</div>\n'
    '<div></div>\n'                          # gutter (7mm, vacío)
    '<div class="mn">' + mn_contenido + '</div>\n'
)
# Regla #1: pasar page_num salvo en la portada
html = page_head(fname) + content_page(RUNNING, body_pNN, page_num='02') + page_foot()
```

---

## Componentes de sidebar

### `sb_num(num, titulo)` — Número de sección

Etiqueta de sección visible en el margen. Usar al inicio de cada sección principal.

```python
sb_num('8.1', 'Patr&#243;n Strategy: la soluci&#243;n al OCP')
# → número en ámbar + título en azul cursiva
```

### `sb_nota(*paras)` — Nota informativa

Contexto adicional sobre el contenido de la página. Label "Nota" generado por CSS.

```python
sb_nota(
    'El patr&#243;n Strategy encapsula cada variante en una clase separada.',
    'En el sistema aparece en cuatro lugares distintos.'
)
```

### `sb_reflexion(*paras)` — Bloque de reflexión

Para el cierre del capítulo (u otro punto de pausa conceptual). Tipografía Lora en cursiva.
Label "Reflexión" por CSS. **Va en el sidebar, no en la columna principal** — no cuenta para
la altura de `.mn` al estimar overflow.

```python
sb_reflexion(
    'Hay dos maneras de llegar a un buen dise&#241;o...',
    'Los mejores dise&#241;os no parecen dise&#241;ados. Parecen inevitables.'
)
```

### `sb_pasillo(exchanges)` — Conversación entre dos voces

Lista de tuplas `(nombre, clase_css, texto)`. Clases libres — se usa `'j'`/`'s'` (Junior/Senior)
como convención en libros técnicos, pero pueden ser cualquier par de roles. **También va en
el sidebar**, no en la columna principal.

```python
sb_pasillo([
    ('Junior', 'j', '&#191;Esto significa que siempre terminar&#233; con estos patrones?'),
    ('Senior', 's', 'No. Terminar&#225;s con los patrones que tu problema requiera.'),
    ('Junior', 'j', '&#191;Y si empiezo por los patrones?'),
    ('Senior', 's', 'Pod&#233;s. El riesgo es aplicar sin entender por qu&#233; aplica.'),
])
```

**Combinar componentes en sidebar:**
```python
sb_contenido = (
    sb_num('8.1', 'T&iacute;tulo secci&oacute;n') +
    sb_nota('Texto de nota...') +
    sb_pasillo([...])
)
```

---

## Componentes de columna principal

### `h2` con subrayado ámbar — encabezado de sección

```python
'<h2 class="section-heading">T&iacute;tulo de secci&oacute;n</h2>'
```
Altura estimada: **13 mm**. Siempre al inicio de una sección nueva, no en el medio de una página.

### `h3` — encabezado de subsección

```python
'<h3 class="subsection-heading">Subsecci&oacute;n</h3>'
```
Altura estimada: **10 mm**.

### Párrafo normal

```python
'<p>Texto del p&#225;rrafo...</p>'
```
Altura estimada: `ceil(palabras / 14) × 5.3mm + 3mm` — ver fórmula completa en SKILL.md
§ "Estimar la altura visual de cada bloque". Como referencia rápida: ~19mm para 40 palabras,
~30mm para 75 palabras.

### Párrafo con dropcap (solo primer párrafo del capítulo)

```python
'<p class="dropcap">Cuando Gamma, Helm, Johnson...</p>'
```
Misma fórmula que un párrafo normal (el dropcap es solo estilo visual del primer carácter, no
cambia la altura del bloque). Usar únicamente en p02, primer párrafo del capítulo.

### `divider()` — separador horizontal

```python
divider()
# → <hr class="divider">
```
Altura estimada: **9 mm**.

### `callout(titulo, html)` — caja destacada

```python
callout('En la terminal',
    '<code>git checkout tag-ejemplo</code> — observ&#225; c&#243;mo cambia el c&#243;digo...'
)
callout('Para recordar',
    'La idea central de esta secci&#243;n en una frase...'
)
```
Altura estimada: `8mm + N_ítems × 9mm` (N = cantidad de líneas/párrafos dentro del callout).

### `diagram_block(titulo, subtitulo, svg_html, fig, caption)` — diagrama

```python
diagram_block(
    'Diagrama de clases',
    'Strategy &#8212; Procesadores',
    SVG_STRATEGY,          # string SVG completo
    'Fig. 8.1',
    'Strategy en la capa de procesamiento: BaseProcesador y sus implementaciones'
)
```
Altura estimada: `7mm + 125 × (H/W) + 7mm + 6mm`, con W y H tomados del `viewBox` del SVG.
**No se divide nunca entre páginas — regla de composición #4 (figura flotante).**

### `code_block(fname, lang, code_html, fig, caption)` — bloque de código

```python
code_block(
    'factory_senial.py',
    'Python',
    codigo_html,           # string con spans de colores
    'Lista 8.1',
    'Factory est&#225;tico vs Registry Pattern'
)
```
Altura estimada: `7mm + N_líneas × 4.26mm + 6mm + 7mm + 6mm`. **Si no entra en la página,
dividirlo en dos — regla de composición #3** (ver SKILL.md, patrón "Lista N.N" / "Lista N.N
(cont.)").

**Syntax highlighting para código Python:**
```python
codigo = (
    cm('# Comentario') + '\n'
    + kw('class') + ' ' + cls('MiClase') + ':\n'
    + '    ' + dc('@staticmethod') + '\n'
    + '    ' + kw('def') + ' ' + fn('metodo') + '(tipo: ' + cls('str') + '):\n'
    + '        ' + kw('if') + ' tipo == ' + st('"valor"') + ':\n'
    + '            ' + kw('return') + ' ' + cls('OtraClase') + '()\n'
    + '        ' + kw('raise') + ' ' + cls('ValueError') + '(f' + st('"Error: {tipo}"') + ')\n'
)
```

Funciones de color disponibles: `kw()` keywords · `cls()` clases · `fn()` funciones ·
`st()` strings · `cm()` comentarios · `dc()` decoradores · `nm()` números.

---

## Reglas de estimación de página

Tabla de referencia rápida (ver SKILL.md para las fórmulas exactas y la nota de
recalibración):

| Bloque | Altura |
|--------|--------|
| Párrafo (~75 palabras) | ~30 mm |
| Párrafo corto (~40 palabras) | ~19 mm |
| `h2.section-heading` | 13 mm |
| `h3.subsection-heading` | 10 mm |
| `p.dropcap` | igual que un párrafo normal |
| `divider` | 9 mm |
| `callout` (2 ítems) | 26 mm |
| Diagrama SVG típico (viewBox ~480×200) | ~65 mm |
| Código mediano (~15 líneas) | ~97 mm |
| Código grande (~30 líneas) | ~154 mm |

**Página bien llena:** 210–248 mm
**Página liviana (revisar):** < 183 mm sin diagrama ni código
**Riesgo de overflow:** > 248 mm — aplicar regla #3 (código) o #4 (figura)

---

## Caracteres especiales frecuentes

| Carácter | HTML entity |
|----------|-------------|
| á | `&#225;` |
| é | `&#233;` |
| í | `&#237;` |
| ó | `&#243;` |
| ú | `&#250;` |
| ñ | `&#241;` |
| ¿ | `&#191;` |
| — (em dash) | `&#8212;` |
| « » | `&#171;` `&#187;` |
| É (mayúscula) | `&#201;` |
| Ó (mayúscula) | `&#211;` |

---

## Reglas de numeración de secciones

### Formato
Los números de sección siguen el formato `CAP.SEC` donde `CAP` es el número del capítulo y
`SEC` comienza en 1 para la primera sección de contenido (no la portada):

```
9.1  Primera sección del capítulo 9
9.2  Segunda sección
...
```

### Regla de uso del `sb_num`
**`sb_num` solo aparece en la página donde comienza la sección (`h2.section-heading`).**
No debe repetirse en páginas de continuación de la misma sección.

```python
# ✅ Correcto — p03 abre la sección 9.2
sb_p03 = sb_num('9.2', 'Primera disecci&oacute;n: ...')  # + otros componentes

# ❌ Incorrecto — p04 continúa la misma sección, no poner sb_num
sb_p04 = sb_nota('Texto de nota...')  # solo notas/pasillo, sin sb_num
```

### Si una página tiene dos secciones nuevas
Cuando dos `h2.section-heading` aparecen en la misma página, se colocan dos `sb_num` en el
sidebar. El script de auto-alineación JS los posiciona correctamente:

```python
sb_p08 = (
    sb_num('9.5', 'El registro de una decisi&oacute;n') +
    sb_num('9.6', 'Tercera disecci&oacute;n: la deuda que se deja con nombre') +
    sb_nota('Texto de nota...')
)
```
