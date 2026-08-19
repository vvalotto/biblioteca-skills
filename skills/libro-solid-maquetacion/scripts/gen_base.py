# gen_base.py — Base técnica de maquetación A4 (identidad marca-valotto)
# Tipografía: Poppins (cuerpo) · Lora (títulos/reflexiones) · JetBrains Mono (código)
# Paleta: marca-valotto
# Usar con: exec(open('gen_base.py').read())
#
# Copiar este archivo a la raíz de cada proyecto de libro nuevo (ver SKILL.md § "Copia por
# proyecto") en vez de cargarlo directamente desde la skill — así persiste entre sesiones y
# puede ajustarse por proyecto sin tocar la copia empaquetada.
#
# Reglas de composición #1 y #2 (ver SKILL.md) implementadas en este archivo:
#   1. Número de página arriba a la derecha — content_page() acepta page_num.
#   2. Contenido hasta 1,5cm del borde inferior real de la hoja — page-body max-height 260mm,
#      pie de página reducido con margin-bottom: 15mm fijo.

import os

# ─── TÍTULO DEL LIBRO (fijo por proyecto — usado en el pie de página) ────────
# Sobreescribir una sola vez en la copia de gen_base.py de cada proyecto.
BOOK_TITLE = 'Título del libro'

# ─── RUNNING HEAD (sobreescribir en cada capítulo, es el texto del encabezado
# superior — ej. 'Cap. 08 — Título del capítulo') ─────────────────────────────
RUNNING = BOOK_TITLE

# ─── CSS BASE ────────────────────────────────────────────────────────────────
BASE_CSS = '''
/* ── Variables de marca ─────────────────────────────────────────────── */
:root {
  --deep:  #0B2C42;
  --paper: #FBF7EF;
  --ink:   #102A3A;
  --rule:  #D6E4EC;
  --sky:   #6FB6D9;
  --amber: #E2933B;
  --mist:  #8FC6E3;
  --font-body:    'Poppins', 'Segoe UI', Arial, sans-serif;
  --font-heading: 'Lora', Georgia, serif;
  --font-code:    'JetBrains Mono', 'Courier New', monospace;
}

/* ── Reset ──────────────────────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #e0e0e0; font-family: var(--font-body); }

/* ── Página A4 ──────────────────────────────────────────────────────── */
.page {
  width: 210mm;
  min-height: 297mm;
  background: var(--paper);
  margin: 12mm auto;
  position: relative;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0,0,0,0.18);
  display: flex;
  flex-direction: column;
}

/* ── Cabecera ────────────────────────────────────────────────────────── */
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 8mm 14mm 4mm;
  border-bottom: 1px solid var(--rule);
  font-family: var(--font-body);
  font-size: 7pt;
  color: var(--sky);
  letter-spacing: 0.05em;
}
.page-running { font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; }
.page-num { color: var(--amber); font-weight: 700; font-size: 8pt; }

/* ── Cuerpo de contenido ─────────────────────────────────────────────── */
/* Regla #2: max-height 260mm (antes 230mm) — el contenido llega hasta el borde
   del pie reducido, que a su vez queda a 1,5cm del borde inferior de la hoja. */
.page-body {
  display: grid;
  grid-template-columns: 44mm 7mm 1fr;
  padding: 6mm 14mm 6mm 14mm;
  max-height: 260mm;
  overflow: hidden;
  gap: 0;
}

/* ── Pie de página ───────────────────────────────────────────────────── */
/* Regla #2: pie reducido al mínimo indispensable (padding 2mm, texto 6.5pt) +
   margin-bottom fijo de 15mm para que quede exactamente a 1,5cm del borde
   inferior real de la hoja A4. */
.page-footer {
  margin-top: auto;
  margin-bottom: 15mm;
  padding: 2mm 14mm 2mm;
  border-top: 1px solid var(--rule);
  display: flex;
  align-items: center;
  gap: 3mm;
  font-family: var(--font-body);
  font-size: 6.5pt;
}
.footer-book {
  color: var(--sky);
  font-weight: 300;
  opacity: 0.7;
}
.footer-dot {
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: var(--amber);
  flex-shrink: 0;
}
.footer-chap {
  color: var(--sky);
  font-family: var(--font-code);
  font-size: 6.5pt;
  opacity: 0.6;
}

/* ── Sidebar ─────────────────────────────────────────────────────────── */
.sb {
  border-right: 1px solid var(--rule);
  padding-right: 5mm;
  font-family: var(--font-body);
  font-size: 7.5pt;
  color: var(--ink);
  line-height: 1.45;
}
.sb-num {
  margin-bottom: 5mm;
}
.sb-num-n {
  font-family: var(--font-code);
  font-size: 8pt;
  font-weight: 700;
  color: var(--amber);
  display: block;
  margin-bottom: 1mm;
}
.sb-num-t {
  font-family: var(--font-heading);
  font-size: 7.5pt;
  color: var(--sky);
  font-style: italic;
  line-height: 1.3;
}
.sb-nota, .sb-reflexion, .sb-pasillo {
  margin-bottom: 4mm;
  padding-top: 3mm;
  border-top: 1px solid var(--rule);
}
.sb-nota::before {
  content: "Nota";
  display: block;
  font-family: var(--font-body);
  font-size: 6.5pt;
  font-weight: 700;
  color: var(--amber);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 2mm;
}
.sb-reflexion::before {
  content: "Reflexión";
  display: block;
  font-family: var(--font-body);
  font-size: 6.5pt;
  font-weight: 700;
  color: var(--amber);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 2mm;
}
.sb-pasillo::before {
  content: "Pasillo";
  display: block;
  font-family: var(--font-body);
  font-size: 6.5pt;
  font-weight: 700;
  color: var(--amber);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 2mm;
}
.sb-recordar {
  margin-bottom: 4mm;
  padding-top: 3mm;
  border-top: 1px solid var(--rule);
}
.sb-recordar::before {
  content: "Para recordar";
  display: block;
  font-family: var(--font-body);
  font-size: 6.5pt;
  font-weight: 700;
  color: var(--amber);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 2mm;
}
.sb-nota p, .sb-reflexion p, .sb-recordar p { font-family: var(--font-heading); font-style: italic; font-size: 7.5pt; margin-bottom: 1.5mm; }
.sb-pasillo-linea { margin-bottom: 2.5mm; }
.sb-pasillo-linea .rol { font-size: 6pt; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; }
.sb-pasillo-linea.j .rol { color: var(--sky); }
.sb-pasillo-linea.s .rol { color: var(--amber); }
.sb-pasillo-linea .texto { font-size: 7.5pt; line-height: 1.4; color: var(--ink); }

/* ── Columna principal ───────────────────────────────────────────────── */
.mn {
  font-family: var(--font-body);
  font-size: 9.5pt;
  line-height: 1.6;
  color: var(--ink);
}
.mn p { margin-bottom: 3mm; }
.mn p.dropcap::first-letter {
  font-family: var(--font-heading);
  font-size: 3.2em;
  font-weight: 700;
  color: var(--deep);
  float: left;
  line-height: 0.78;
  margin-right: 2mm;
  margin-top: 1mm;
}
.mn h2.section-heading {
  font-family: var(--font-heading);
  font-size: 13pt;
  font-weight: 600;
  color: var(--deep);
  border-bottom: 2px solid var(--amber);
  padding-bottom: 1.5mm;
  margin-bottom: 3.5mm;
  margin-top: 2mm;
  letter-spacing: -0.01em;
}
.mn h3.subsection-heading {
  font-family: var(--font-heading);
  font-size: 10.5pt;
  font-weight: 600;
  color: var(--sky);
  margin-bottom: 2.5mm;
  margin-top: 1.5mm;
}
.mn code {
  font-family: var(--font-code);
  font-size: 8.5pt;
  background: rgba(11,44,66,0.06);
  padding: 0.5mm 1.5mm;
  border-radius: 2px;
  color: var(--deep);
}
.divider {
  border: none;
  border-top: 1px solid var(--rule);
  margin: 4mm 0;
}

/* ── Bloque callout ──────────────────────────────────────────────────── */
.block-callout {
  background: rgba(11,44,66,0.04);
  border-left: 3px solid var(--sky);
  padding: 3mm 4mm;
  margin: 3.5mm 0;
  border-radius: 0 3px 3px 0;
}
.block-callout-title {
  font-family: var(--font-body);
  font-size: 7pt;
  font-weight: 700;
  color: var(--sky);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  margin-bottom: 1.5mm;
}
.block-callout-body {
  font-family: var(--font-code);
  font-size: 8pt;
  color: var(--ink);
  line-height: 1.5;
}
.block-callout-body code { background: none; padding: 0; font-size: 8pt; }

/* ── Bloque diagrama ─────────────────────────────────────────────────── */
.block-diagram {
  margin: 3mm 0;
  border: 1px solid var(--rule);
  border-radius: 3px;
  overflow: hidden;
}
.block-diagram-header {
  background: var(--deep);
  padding: 2mm 4mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.block-diagram-title { font-family: var(--font-body); font-size: 7pt; color: var(--sky); font-weight: 600; }
.block-diagram-subtitle { font-family: var(--font-body); font-size: 6.5pt; color: var(--mist); }
.block-diagram-body { background: var(--deep); padding: 3mm; text-align: center; }
.block-diagram-body svg { max-width: 100%; }
.block-diagram-caption {
  padding: 2mm 4mm;
  font-family: var(--font-body);
  font-size: 7pt;
  color: var(--sky);
  border-top: 1px solid var(--rule);
  display: flex;
  gap: 4mm;
}
.block-diagram-fig { font-weight: 700; color: var(--amber); }

/* ── Bloque código ───────────────────────────────────────────────────── */
.block-code {
  margin: 3mm 0;
  border: 1px solid rgba(11,44,66,0.2);
  border-radius: 3px;
  overflow: hidden;
  font-size: 0;
}
.block-code-header {
  background: var(--deep);
  padding: 2mm 4mm;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.block-code-fname { font-family: var(--font-code); font-size: 7.5pt; color: var(--mist); }
.block-code-lang { font-family: var(--font-body); font-size: 6.5pt; color: var(--amber); text-transform: uppercase; letter-spacing: 0.08em; }
.block-code-body {
  background: #0D2B3E;
  padding: 3mm 4mm;
  font-family: var(--font-code);
  font-size: 7.8pt;
  line-height: 1.55;
  color: #C8D8E4;
  white-space: pre;
  overflow-x: hidden;
}
.block-code-caption {
  padding: 2mm 4mm;
  font-family: var(--font-body);
  font-size: 7pt;
  color: var(--sky);
  border-top: 1px solid var(--rule);
  background: var(--paper);
  display: flex;
  gap: 4mm;
}
.block-code-fig { font-weight: 700; color: var(--amber); }

/* ── Syntax highlighting ─────────────────────────────────────────────── */
.kw  { color: #6FB6D9; font-weight: 700; }   /* keywords */
.cls { color: #E2933B; }                       /* classes */
.fn  { color: #8FC6E3; }                       /* functions */
.st  { color: #98C379; }                       /* strings */
.cm  { color: #5C7080; font-style: italic; }  /* comments */
.dc  { color: #C678DD; }                       /* decorators */
.nm  { color: #D19A66; }                       /* numbers */

/* ── Portada ─────────────────────────────────────────────────────────── */
.chapter-cover {
  position: relative;
  width: 210mm;
  min-height: 297mm;
  background: var(--deep);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  padding: 14mm 16mm 0;
}
.chapter-cover::before {
  content: attr(data-chapter);
  position: absolute;
  right: -8mm;
  top: 20mm;
  font-family: var(--font-heading);
  font-size: 140pt;
  font-weight: 700;
  color: rgba(111,182,217,0.07);
  line-height: 1;
  user-select: none;
  pointer-events: none;
}
.chapter-cover::after {
  content: "";
  position: absolute;
  left: 44mm;
  top: 0;
  bottom: 0;
  width: 1px;
  background: linear-gradient(to bottom,
    transparent 0%,
    rgba(226,147,59,0.4) 15%,
    rgba(226,147,59,0.4) 85%,
    transparent 100%);
}
.cover-breadcrumb {
  font-family: var(--font-body);
  font-size: 7.5pt;
  color: var(--mist);
  letter-spacing: 0.06em;
  text-transform: none;
  margin-bottom: 2mm;
}
.cover-part {
  font-family: var(--font-code);
  font-size: 8pt;
  color: var(--amber);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 8mm;
}
.cover-body { flex: 1; display: flex; flex-direction: column; justify-content: center; }
.cover-principle {
  font-family: var(--font-code);
  font-size: 9pt;
  color: var(--sky);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 4mm;
}
.cover-title {
  font-family: var(--font-heading);
  font-size: 34pt;
  font-weight: 700;
  color: var(--paper);
  line-height: 1.1;
  margin-bottom: 6mm;
}
.cover-subtitle {
  font-family: var(--font-body);
  font-size: 9.5pt;
  color: var(--mist);
  line-height: 1.55;
  max-width: 110mm;
  margin-bottom: 8mm;
}
.cover-tags { display: flex; flex-wrap: wrap; gap: 2mm; margin-bottom: 6mm; }
.cover-tag {
  font-family: var(--font-code);
  font-size: 7pt;
  color: var(--deep);
  background: var(--amber);
  padding: 1mm 3mm;
  border-radius: 2px;
  font-weight: 700;
}
.cover-tag.secondary {
  background: transparent;
  border: 1px solid var(--sky);
  color: var(--sky);
  font-weight: 400;
}
.cover-footer {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 4mm 0 6mm;
  border-top: 1px solid rgba(111,182,217,0.25);
  margin-top: auto;
}
.cover-footer-text { font-family: var(--font-body); font-size: 7.5pt; color: var(--mist); font-style: italic; }
.cover-footer-author { font-family: var(--font-heading); font-size: 8pt; color: var(--sky); }
.cover-illustration {
  position: absolute;
  left: 12mm;
  top: 26mm;
  width: 90mm;
  height: 68mm;
  opacity: 0.45;
}
.cover-wave {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  opacity: 0.07;
  pointer-events: none;
}

@media print {
  body { background: white; }
  .page { margin: 0; box-shadow: none; }
}
'''


# ─── GOOGLE FONTS IMPORT ──────────────────────────────────────────────────────
FONTS_LINK = '<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&family=Lora:ital,wght@0,400;0,600;1,400&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">'

# ─── GENERADORES DE PÁGINA ────────────────────────────────────────────────────

def page_head(title=''):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  {FONTS_LINK}
  <style>
{BASE_CSS}
  </style>
</head>
<body>
'''

def page_foot():
    return '''<script>
(function () {
  /* Alinea cada .sb-num con su h2.section-heading correspondiente en .mn */
  function alignSidebarNumbers() {
    document.querySelectorAll('.page-body').forEach(function (body) {
      var mn = body.querySelector('.mn');
      var sb = body.querySelector('.sb');
      if (!mn || !sb) return;

      var headings = Array.from(mn.querySelectorAll('h2.section-heading'));
      var sbNums  = Array.from(sb.querySelectorAll('.sb-num'));
      if (!headings.length || !sbNums.length) return;

      /* Paso 1 — resetear márgenes */
      sbNums.forEach(function (n) { n.style.marginTop = '0'; });

      /* Paso 2 — alinear uno por uno (reflow tras cada ajuste) */
      headings.forEach(function (h2, i) {
        if (!sbNums[i]) return;
        void sb.offsetHeight;                                   /* forzar reflow */
        var sbTop     = sb.getBoundingClientRect().top;
        var h2Top     = h2.getBoundingClientRect().top;
        var sbNumTop  = sbNums[i].getBoundingClientRect().top;
        var diff      = h2Top - sbNumTop;
        if (diff > 0) { sbNums[i].style.marginTop = diff + 'px'; }
      });
    });
  }

  /* Esperar a que las Google Fonts carguen (load > DOMContentLoaded) */
  if (document.readyState === 'complete') {
    alignSidebarNumbers();
  } else {
    window.addEventListener('load', alignSidebarNumbers);
  }
  window.addEventListener('resize', alignSidebarNumbers);
})();
</script>
</body>
</html>
'''

def content_page(running_head, body_html, page_num='', footer_ref=''):
    # Regla #1: número de página arriba a la derecha (salvo portada, que usa
    # cover_page() y no pasa por acá). Todo capXX_layout.py debe pasar page_num.
    pn = f'<span class="page-num">{page_num}</span>' if page_num else ''
    fref = footer_ref if footer_ref else running_head
    return f'''<div class="page">
  <div class="page-header">
    <span class="page-running">{running_head}</span>
    {pn}
  </div>
  <div class="page-body">
    {body_html}
  </div>
  <div class="page-footer">
    <span class="footer-book">{BOOK_TITLE}</span>
    <div class="footer-dot"></div>
    <span class="footer-chap">{fref}</span>
  </div>
</div>
'''

def cover_page(body_html):
    return f'<div class="page">{body_html}</div>\n'

# ─── HELPERS DE SIDEBAR ───────────────────────────────────────────────────────

def sb_num(num, titulo, top_mm=0):
    style = f' style="margin-top:{top_mm}mm"' if top_mm else ''
    return (
        f'<div class="sb-num"{style}>'
        f'<span class="sb-num-n">{num}</span>'
        f'<span class="sb-num-t">{titulo}</span>'
        f'</div>'
    )

def sb_nota(*paras):
    inner = ''.join(f'<p>{p}</p>' for p in paras)
    return f'<div class="sb-nota">{inner}</div>'

def sb_reflexion(*paras):
    inner = ''.join(f'<p>{p}</p>' for p in paras)
    return f'<div class="sb-reflexion">{inner}</div>'

def sb_recordar(*paras):
    inner = ''.join(f'<p>{p}</p>' for p in paras)
    return f'<div class="sb-recordar">{inner}</div>'

def sb_pasillo(exchanges):
    """exchanges: lista de (rol_nombre, cls, texto) ej. ('Junior','j','texto...')"""
    inner = ''
    for rol_nombre, rol_cls, texto in exchanges:
        inner += (
            f'<div class="sb-pasillo-linea {rol_cls}">'
            f'<span class="rol">{rol_nombre}</span>'
            f'<span class="texto"> {texto}</span>'
            f'</div>'
        )
    return f'<div class="sb-pasillo">{inner}</div>'

# ─── HELPERS DE COLUMNA PRINCIPAL ────────────────────────────────────────────

def divider():
    return '<hr class="divider">'

def callout(titulo, contenido_html):
    return (
        f'<div class="block-callout">'
        f'<div class="block-callout-title">{titulo}</div>'
        f'<div class="block-callout-body">{contenido_html}</div>'
        f'</div>'
    )

def diagram_block(titulo, subtitulo, svg_html, fig_label, caption):
    return (
        f'<div class="block-diagram">'
        f'<div class="block-diagram-header">'
        f'<span class="block-diagram-title">{titulo}</span>'
        f'<span class="block-diagram-subtitle">{subtitulo}</span>'
        f'</div>'
        f'<div class="block-diagram-body">{svg_html}</div>'
        f'<div class="block-diagram-caption">'
        f'<span class="block-diagram-fig">{fig_label}</span>'
        f'<span>{caption}</span>'
        f'</div>'
        f'</div>'
    )

def code_block(fname, lang, code_html, fig_label, caption):
    return (
        f'<div class="block-code">'
        f'<div class="block-code-header">'
        f'<span class="block-code-fname">{fname}</span>'
        f'<span class="block-code-lang">{lang}</span>'
        f'</div>'
        f'<div class="block-code-body">{code_html}</div>'
        f'<div class="block-code-caption">'
        f'<span class="block-code-fig">{fig_label}</span>'
        f'<span>{caption}</span>'
        f'</div>'
        f'</div>'
    )

# ─── HELPERS DE SYNTAX HIGHLIGHTING ──────────────────────────────────────────
def kw(s):  return f'<span class="kw">{s}</span>'
def cls(s): return f'<span class="cls">{s}</span>'
def fn(s):  return f'<span class="fn">{s}</span>'
def st(s):  return f'<span class="st">{s}</span>'
def cm(s):  return f'<span class="cm">{s}</span>'
def dc(s):  return f'<span class="dc">{s}</span>'
def nm(s):  return f'<span class="nm">{s}</span>'
