#!/usr/bin/env python3
"""
verify_cap.py — Verificador de altura de páginas (maquetación A4 marca-valotto)
================================================================================
Copiar este archivo a la raíz de cada proyecto de libro nuevo, junto con
gen_base.py (ver SKILL.md § "Copia por proyecto"), y desde ahí a la carpeta
paginas/ de cada capítulo.

Analiza cada .html de un capítulo y estima si el contenido de .mn excede el
límite de 248mm (260mm page-body − 6mm padding top/bottom) — ver regla de
composición #2 en SKILL.md.

Uso:
  python3 verify_cap.py <directorio_paginas>         # analiza ese directorio
  python3 verify_cap.py <directorio_paginas> -v      # detalle elemento por elemento
  python3 verify_cap.py                              # usa el directorio actual

Calibración: fórmulas calibradas empíricamente sobre el primer capítulo de
referencia de cada proyecto (ver SKILL.md § "Nota de recalibración" si el
proyecto ajustó AVAIL respecto del valor por defecto):
  - Columna .mn: 131mm de ancho (210mm − 14mm×2 márgenes − 44mm sb − 7mm gutter)
  - Tipografía párrafo: Poppins 9.5pt, line-height 1.6
    → ~14 palabras/línea, ~5.3mm/línea, margin-bottom 3mm
  - code_block(N líneas): header(7) + N×4.26 + padding(6) + caption(7) + márgenes(6) mm
  - diagram_block(w,h SVG): header(7) + 125×h/w + caption(7) + márgenes(6) mm
  - h2: 13mm  |  h3: 10mm  |  divider: 9mm
  - table(N filas dato): 10 + N×8 mm
  - callout(N ítems): 8 + N×9 mm

Reglas de composición #3 y #4 (no verificables automáticamente, aplicar al
escribir capXX_layout.py cuando este script reporta OVERFLOW):
  - Bloque de código que no entra → dividirlo en dos ("Lista N.N" / "Lista N.N
    (cont.)"), cortando en un punto limpio.
  - Figura que no entra → pasarla a la página siguiente y subir el texto que la
    sigue (misma sección) a ocupar el espacio libre (figura flotante).
"""

import re
import sys
import os
import math

# ── Constantes calibradas ──────────────────────────────────────────────────
AVAIL   = 248.0   # mm disponibles en .page-body después de padding
WPL     = 14      # palabras por línea
LH_MM   = 5.3     # mm por línea de párrafo (9.5pt Poppins × line-height 1.6)
P_MAR   = 3.0     # margin-bottom párrafo (mm)

# ── Fórmulas de altura por tipo de elemento ────────────────────────────────
def h_p(w):        return math.ceil(max(w, 1) / WPL) * LH_MM + P_MAR
def h_h2():        return 13.0
def h_h3():        return 10.0
def h_hr():        return 9.0
def h_code(n):     return 7.0 + n * 4.26 + 6.0 + 7.0 + 6.0   # hdr+body+cap+marg
def h_diag(w, h):  return 7.0 + (125.0 * h / w) + 7.0 + 6.0  # hdr+svg+cap+marg
def h_tbl(n):      return 10.0 + n * 8.0
def h_call(n):     return 8.0 + n * 9.0

def wc(html):
    return len(re.sub(r'<[^>]+>', ' ', html).split())


# ── Extracción del div .mn ─────────────────────────────────────────────────
def extract_mn(html):
    s = html.find('<div class="mn">')
    if s == -1:
        return None
    # El contenido empieza justo después del tag de apertura
    content_start = s + len('<div class="mn">')
    # Buscar el cierre: primera línea que sea solo </div>
    e = html.find('\n</div>\n', content_start)
    if e == -1:
        e = html.find('</div>', content_start)
    return html[content_start:e]


# ── Parser secuencial de elementos ────────────────────────────────────────
def parse_elements(mn):
    """
    Recorre el HTML de .mn de izquierda a derecha y devuelve
    una lista de (tipo, dato, alto_estimado).
    """
    elems = []
    i = 0
    n = len(mn)

    while i < n:
        # Avanzar hasta el próximo '<'
        tag_pos = mn.find('<', i)
        if tag_pos == -1:
            break
        i = tag_pos
        rest = mn[i:]

        # ── h2 ──────────────────────────────────────────────────────────
        if re.match(r'<h2\b[^>]*class="section-heading"', rest):
            end = mn.find('</h2>', i) + 5
            elems.append(('h2', None, h_h2()))
            i = end
            continue

        # ── h3 ──────────────────────────────────────────────────────────
        if re.match(r'<h3\b[^>]*class="subsection-heading"', rest):
            end = mn.find('</h3>', i) + 5
            elems.append(('h3', None, h_h3()))
            i = end
            continue

        # ── divider ─────────────────────────────────────────────────────
        if re.match(r'<hr\b[^>]*class="divider"', rest):
            end = mn.find('>', i) + 1
            elems.append(('hr', None, h_hr()))
            i = end
            continue

        # ── block-code ──────────────────────────────────────────────────
        if rest.startswith('<div class="block-code">'):
            body_s = mn.find('<div class="block-code-body">', i)
            body_e = mn.find('</div>', body_s) if body_s != -1 else -1
            if body_s == -1 or body_e == -1:
                i += 20
                continue
            body_html = mn[body_s:body_e]
            n_lines = body_html.count('\n')
            # Saltar las 3 divs de cierre: body, caption, outer
            # Tras el body hay 2 cierres: caption + outer (block-code)
            e1 = mn.find('</div>', body_e + 6)            # cierre caption
            e2 = mn.find('</div>', e1 + 6) if e1 != -1 else -1   # cierre outer
            elems.append(('code', n_lines, h_code(n_lines)))
            i = (e2 + 6) if e2 != -1 else (body_e + 6)
            continue

        # ── block-diagram ────────────────────────────────────────────────
        if rest.startswith('<div class="block-diagram">'):
            chunk = mn[i:i+6000]
            vb = re.search(r'viewBox=["\']0 0 ([\d.]+) ([\d.]+)["\']', chunk)
            if vb:
                vw, vh = float(vb.group(1)), float(vb.group(2))
                dato = (vw, vh)
                alto = h_diag(vw, vh)
            else:
                dato = (337, 170)
                alto = h_diag(337, 170)
            # 4 divs de cierre: body-svg, diagram-body, caption, outer
            e1 = mn.find('</div>', i + 20)
            e2 = mn.find('</div>', e1 + 6) if e1 != -1 else -1
            e3 = mn.find('</div>', e2 + 6) if e2 != -1 else -1
            e4 = mn.find('</div>', e3 + 6) if e3 != -1 else -1
            elems.append(('diagram', dato, alto))
            i = (e4 + 6) if e4 != -1 else (i + 100)
            continue

        # ── tabla ────────────────────────────────────────────────────────
        if rest.startswith('<table'):
            end = mn.find('</table>', i)
            if end == -1:
                i += 7
                continue
            snippet = mn[i:end + 8]
            n_rows = max(len(re.findall(r'<tr', snippet)) - 1, 0)  # -1 header
            elems.append(('table', n_rows, h_tbl(n_rows)))
            i = end + 8
            continue

        # ── block-callout ────────────────────────────────────────────────
        if rest.startswith('<div class="block-callout">'):
            # 2 divs internos (title + body)
            e1 = mn.find('</div>', i + 20)
            e2 = mn.find('</div>', e1 + 6) if e1 != -1 else -1
            e3 = mn.find('</div>', e2 + 6) if e2 != -1 else -1
            snippet = mn[i:e3 + 6] if e3 != -1 else mn[i:i + 500]
            n_items = len(re.findall(r'<p[ >]', snippet))
            elems.append(('callout', n_items, h_call(n_items)))
            i = (e3 + 6) if e3 != -1 else (i + 20)
            continue

        # ── párrafo ──────────────────────────────────────────────────────
        if re.match(r'<p[ >]', rest):
            end = mn.find('</p>', i)
            if end == -1:
                i += 3
                continue
            snippet = mn[i:end + 4]
            w = wc(snippet)
            elems.append(('p', w, h_p(w)))
            i = end + 4
            continue

        # Ningún patrón: avanzar al siguiente tag
        next_lt = mn.find('<', i + 1)
        if next_lt == -1:
            break
        i = next_lt

    return elems


# ── Análisis de una página ─────────────────────────────────────────────────
def analyze(filepath):
    with open(filepath, encoding='utf-8') as f:
        html = f.read()

    fname = os.path.basename(filepath)

    # Portada
    body_start = html.find('<body')
    if '<div class="chapter-cover"' in html[body_start:]:
        return fname, None, None

    mn = extract_mn(html)
    if not mn:
        return fname, [], 0.0

    elems  = parse_elements(mn)
    total  = sum(h for _, _, h in elems)
    return fname, elems, total


# ── Label legible por tipo ─────────────────────────────────────────────────
def label(etype, dato):
    if etype == 'h2':      return 'h2'
    if etype == 'h3':      return 'h3'
    if etype == 'hr':      return 'divider'
    if etype == 'code':    return f'code({dato} líneas)'
    if etype == 'diagram':
        w, h = dato
        return f'diagram({w:.0f}×{h:.0f})'
    if etype == 'table':   return f'table({dato} filas)'
    if etype == 'callout': return f'callout({dato} ítems)'
    if etype == 'p':       return f'p({dato} palabras)'
    return '?'


# ── Main ───────────────────────────────────────────────────────────────────
def main():
    args    = [a for a in sys.argv[1:] if not a.startswith('-')]
    verbose = '-v' in sys.argv or '--verbose' in sys.argv
    directory = args[0] if args else '.'

    files = sorted(f for f in os.listdir(directory) if f.endswith('.html'))
    if not files:
        print(f'No hay archivos .html en: {directory}')
        sys.exit(1)

    print(f'\n  Verificación de alturas  ·  límite: {AVAIL}mm por página')
    print('  ' + '─' * 58)

    overflow_count = 0

    for fname in files:
        path = os.path.join(directory, fname)
        fname_r, elems, total = analyze(path)

        if elems is None:
            print(f'\n  {fname_r:<35}  PORTADA')
            continue

        if not elems:
            print(f'\n  {fname_r:<35}  (sin contenido)')
            continue

        libre = AVAIL - total
        if libre < 0:
            status = f'⚠  OVERFLOW  +{-libre:.1f}mm'
            overflow_count += 1
        elif libre < 15:
            status = f'△  ajustado   libre: {libre:.1f}mm'
        else:
            status = f'✓  libre: {libre:.1f}mm'

        print(f'\n  {fname_r:<35}  {total:>6.1f}mm   {status}')

        if verbose or libre < 0:
            cumul = 0.0
            for etype, dato, alto in elems:
                cumul += alto
                corte = ' ◄ CORTE' if cumul > AVAIL and (cumul - alto) <= AVAIL else ''
                lbl = label(etype, dato)
                print(f'      {lbl:<30} {alto:>6.1f}mm   Σ {cumul:.1f}mm{corte}')

    print('\n  ' + '─' * 58)
    if overflow_count:
        print(f'  ⚠  {overflow_count} página(s) con overflow.')
    else:
        print('  ✓  Todas las páginas dentro del límite.')
    print()


if __name__ == '__main__':
    main()
