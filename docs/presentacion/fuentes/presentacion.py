"""Genera la presentación de la sustentación de Alza: Alza.odp y Alza.pdf.

Estilo minimalista sobre blanco, con los colores de la marca y el logo del SENA arriba a la derecha.
Solo ideas clave: el detalle está en la documentación.

Requisitos: python-pptx, rsvg-convert y LibreOffice (soffice). Fuente: Inter.
Uso, desde la raíz del repositorio:
  python3 docs/presentacion/fuentes/presentacion.py
"""
import shutil
import subprocess
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent.parent
OUT = HERE.parent
FONT = 'Inter'
INK, INK2, MUTED, LINE, SOFT = '1F1712', '47392F', '6E5F54', 'E8DFD6', 'FAF8F5'
BRAND, BRAND_SOFT, AMBER, EMBER = 'C2410C', 'FDF0E7', 'F59E0B', 'B9381A'
W, H = 13.333, 7.5
M = 0.75  # margen lateral

ICONS = {
    'megaphone': 'M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1Zm12-3a5 5 0 0 1 0 8m3-11a9 9 0 0 1 0 14',
    'hand': 'M8 13V5.5a1.5 1.5 0 0 1 3 0V12m0-6.5v-1a1.5 1.5 0 0 1 3 0V12m0-6a1.5 1.5 0 0 1 3 0V12m0-3.5a1.5 1.5 0 0 1 3 0V15a7 7 0 0 1-7 7h-1.2a6 6 0 0 1-4.6-2.2L4.6 16a1.6 1.6 0 0 1 2.4-2.1L8 15',
    'users': 'M16 20v-1.5a3.5 3.5 0 0 0-3.5-3.5h-5A3.5 3.5 0 0 0 4 18.5V20M10 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Zm10 9v-1.5a3.5 3.5 0 0 0-2.5-3.35M15 4.15a3.5 3.5 0 0 1 0 6.7',
    'check': 'm5 12.5 4.5 4.5L19 7.5',
    'bolt': 'M13 2 4 14h7l-1 8 9-12h-7l1-8Z',
    'clock': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-13v4l3 2',
    'chat': 'M21 12a8 8 0 0 1-11.7 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12Z',
    'eye': 'M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Zm10 3a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z',
    'layers': 'm12 3 9 5-9 5-9-5 9-5Zm-9 9 9 5 9-5M3 16l9 5 9-5',
    'shield': 'M12 3 4.5 6v5.5c0 4.6 3.2 8.6 7.5 9.5 4.3-.9 7.5-4.9 7.5-9.5V6L12 3Z',
    'lock': 'M7 11V8a5 5 0 0 1 10 0v3M5.5 11h13v9.5h-13z',
    'database': 'M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3Zm0 0v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6m-16 6c0 1.7 3.6 3 8 3s8-1.3 8-3',
    'server': 'M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01',
    'code': 'm8 7-5 5 5 5m8-10 5 5-5 5m-3-12-2 14',
    'cloud': 'M7 18a4.5 4.5 0 0 1-.6-9A6 6 0 0 1 18 9.5a4.3 4.3 0 0 1-.5 8.5H7Z',
    'test': 'M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3M7 15h10',
    'doc': 'M14 3H6.5A1.5 1.5 0 0 0 5 4.5v15A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5V8l-5-5Zm0 0v5h5M9 13h6M9 17h6',
    'palette': 'M12 21a9 9 0 1 1 9-9c0 2.5-2 3.5-3.5 3.5H15a2 2 0 0 0-1.5 3.3c.4.5.5 1 .5 1.2 0 .6-.9 1-2 1ZM7.5 11h.01M10 7.5h.01M14.5 7.5h.01',
    'x': 'M6 6l12 12M18 6 6 18',
    'grid': 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z',
    'target': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-4a5 5 0 1 0 0-10 5 5 0 0 0 0 10Zm0-4a1 1 0 1 0 0-2 1 1 0 0 0 0 2Z',
    'git': 'M6 3v12m0 0a3 3 0 1 0 0 6 3 3 0 0 0 0-6Zm12-6a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm0 0a9 9 0 0 1-9 9',
    'inbox': 'M3 13h5l1.5 3h5L16 13h5M5.5 5h13L21 13v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-5l2.5-8Z',
}

COVER = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1800" viewBox="0 0 800 900">
  <defs>
    <radialGradient id="a"><stop offset="0" stop-color="#FBBF24" stop-opacity="0.30"/><stop offset="1" stop-color="#FBBF24" stop-opacity="0"/></radialGradient>
    <radialGradient id="b"><stop offset="0" stop-color="#EA580C" stop-opacity="0.28"/><stop offset="1" stop-color="#EA580C" stop-opacity="0"/></radialGradient>
    <radialGradient id="c"><stop offset="0" stop-color="#F97316" stop-opacity="0.22"/><stop offset="1" stop-color="#F97316" stop-opacity="0"/></radialGradient>
    <linearGradient id="t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBBF24"/><stop offset="0.55" stop-color="#F97316"/><stop offset="1" stop-color="#EA580C"/></linearGradient>
    <pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#F6CDB2" stroke-opacity="0.45"/></pattern>
    <radialGradient id="m" cx="0.6" cy="0.5" r="0.6"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <mask id="mk"><rect width="800" height="900" fill="url(#m)"/></mask>
  </defs>
  <rect width="800" height="900" fill="url(#g)" mask="url(#mk)"/>
  <circle cx="560" cy="300" r="320" fill="url(#a)"/><circle cx="420" cy="640" r="340" fill="url(#b)"/><circle cx="680" cy="620" r="260" fill="url(#c)"/>
  <g transform="translate(330 300) rotate(-8) scale(4.6875)">
    <defs>
        <linearGradient id="alza-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a1d13"/><stop offset="1" stop-color="#1c0f0a"/></linearGradient>
        <linearGradient id="alza-fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FB923C"/><stop offset="1" stop-color="#EA580C"/></linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#alza-bg)"/>
      <path d="M9 24 12.5 8.5a1.5 1.5 0 0 1 2.4-.9L26 15Z" fill="url(#alza-fur)"/>
      <path d="M55 24 51.5 8.5a1.5 1.5 0 0 0-2.4-.9L38 15Z" fill="url(#alza-fur)"/>
      <path d="M13 20 15 11.5 21.5 16Z M51 20 49 11.5 42.5 16Z" fill="#1c0f0a"/>
      <path d="M32 11c6 0 11 1.5 15 4.5 4 3 6.5 7 7.5 12L60 33l-5.2 2.4L58.5 41l-6.3 1.2C50 50 42 57 32 58c-10-1-18-8-20.2-15.8L5.5 41l3.7-5.6L4 33l5.5-5.5c1-5 3.5-9 7.5-12C21 12.5 26 11 32 11Z" fill="url(#alza-fur)"/>
      <g fill="#1c0f0a">
        <path d="M30.3 11.1h3.4L32 18Z"/>
        <path d="M23.5 12.6 27 12l-.6 6.5Z M40.5 12.6 37 12l.6 6.5Z"/>
        <path d="M5.5 31.5l11 2.2-10 2.3Z M58.5 31.5l-11 2.2 10 2.3Z"/>
        <path d="M8 39.5l9 .3-7.5 3.4Z M56 39.5l-9 .3 7.5 3.4Z"/>
        <path d="M11.5 24.5 18 27l-7 .8Z M52.5 24.5 46 27l7 .8Z"/>
      </g>
      <path d="M17.5 24.5 28 28.5 26 31c-3.5.3-6.5-1.7-8.5-6.5Z" fill="#FDE047"/>
      <path d="M46.5 24.5 36 28.5 38 31c3.5.3 6.5-1.7 8.5-6.5Z" fill="#FDE047"/>
      <path d="M23 27.6h2.2l-.2 3h-1.8Z M41 27.6h-2.2l.2 3h1.8Z" fill="#1c0f0a"/>
      <path d="M16.5 23 29 27.5 28.4 29 16 24.5Z M47.5 23 35 27.5l.6 1.5L48 24.5Z" fill="#1c0f0a"/>
      <path d="M32 29.5c3.6 0 6.2 2 9.8 3.6 4.7 2.1 7 5.8 6.4 10-.8 6.4-7.3 12.6-16.2 13.1-8.9-.5-15.4-6.7-16.2-13.1-.6-4.2 1.7-7.9 6.4-10 3.6-1.6 6.2-3.6 9.8-3.6Z" fill="#FFF3E6"/>
      <path d="M32 35.6 43.2 53.4c.4.8-.1 1.6-1 1.6H21.8c-.9 0-1.4-.8-1-1.6Z" fill="#5B1010" stroke="#5B1010" stroke-width="1.6" stroke-linejoin="round"/>
      <path d="M24.4 46h15.2l1.7 3H22.7Z" fill="#FFFFFF"/>
      <path d="M25.3 46l1.4-4.6 1.6 4.6Z M38.7 46l-1.4-4.6-1.6 4.6Z" fill="#FFFFFF"/>
      <path d="M23.4 52.6h17.2l.9 1.6H22.5Z" fill="#FB7185"/>
      <path d="M28.4 29.6h7.2c.8 0 1.2.9.7 1.5l-3.3 3.3a1.4 1.4 0 0 1-2 0l-3.3-3.3c-.5-.6-.1-1.5.7-1.5Z" fill="#2a1610"/>
  </g>
</svg>'''


def rgb(h):
    return RGBColor.from_string(h)


class Deck:
    def __init__(self, assets):
        self.a = assets
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Inches(W), Inches(H)
        self.blank = self.prs.slide_layouts[6]
        self.n = 0

    # --- primitivas ---
    def text(self, s, x, y, w, h, text, size=16, bold=False, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=None):
        box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = anchor
        for i, line in enumerate(text.split('\n')):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            if spacing:
                p.space_after = Pt(spacing)
            r = p.add_run()
            r.text = line
            r.font.name, r.font.size, r.font.bold = FONT, Pt(size), bold
            r.font.color.rgb = rgb(color)
        return box

    def rect(self, s, x, y, w, h, fill=SOFT, line=LINE, radius=0.12, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
        r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
            r.adjustments[0] = radius
        if fill:
            r.fill.solid()
            r.fill.fore_color.rgb = rgb(fill)
        else:
            r.fill.background()
        if line:
            r.line.color.rgb = rgb(line)
            r.line.width = Pt(0.75)
        else:
            r.line.fill.background()
        # Sin el estilo del tema (que añade sombra): relleno y borde quedan definidos arriba.
        style = r._element.find(qn('p:style'))
        if style is not None:
            r._element.remove(style)
        return r

    def gradient(self, s, x, y, w, h, radius=0.5):
        r = self.rect(s, x, y, w, h, fill=None, line=None, radius=radius)
        r.fill.gradient()
        r.fill.gradient_angle = 0
        st = r.fill.gradient_stops
        st[0].color.rgb, st[0].position = rgb(AMBER), 0
        st[1].color.rgb, st[1].position = rgb(EMBER), 1.0
        return r

    def icon(self, s, name, x, y, size=0.62, tone='brand'):
        fills = {'brand': (BRAND_SOFT, 'F6CDB2'), 'red': ('FFF1F3', 'FECDD6'), 'green': ('EBFBF3', 'B3E8CF'), 'solid': (BRAND, None)}
        f, ln = fills[tone]
        self.rect(s, x, y, size, size, fill=f, line=ln, radius=0.28)
        pad = size * 0.22
        s.shapes.add_picture(str(self.a[f'{name}-{tone}']), Inches(x + pad), Inches(y + pad), Inches(size - 2 * pad), Inches(size - 2 * pad))

    def picture(self, s, path, x, y, w=None, h=None, border=False):
        pic = s.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w) if w else None, Inches(h) if h else None)
        if border:
            pic.line.color.rgb = rgb(LINE)
            pic.line.width = Pt(0.75)
        return pic

    def fit(self, s, path, x, y, w, h, border=False):
        """Coloca una imagen dentro de la caja, centrada y sin deformar."""
        from PIL import Image
        iw, ih = Image.open(path).size
        scale = min(w / iw, h / ih)
        pw, ph = iw * scale, ih * scale
        return self.picture(s, path, x + (w - pw) / 2, y + (h - ph) / 2, pw, ph, border)

    # --- plantilla ---
    def slide(self, title, kicker=None):
        self.n += 1
        s = self.prs.slides.add_slide(self.blank)
        self.gradient(s, M, 0.62, 0.9, 0.07)
        self.text(s, M, 0.86, 3, 0.3, kicker or f'{self.n - 1:02d}', 12, True, BRAND)
        self.text(s, M, 1.12, 9.5, 0.8, title, 34, True, INK)
        self.picture(s, self.a['sena'], W - M - 0.86, 0.42, h=0.86)
        self.picture(s, self.a['logo'], M, H - 0.55, h=0.26)
        self.text(s, W - M - 1, H - 0.53, 1, 0.25, f'{self.n - 1:02d}', 10, True, MUTED, PP_ALIGN.RIGHT)
        return s

    def card(self, s, x, y, w, h, icon, title, sub=None, tone='brand', title_size=17):
        self.rect(s, x, y, w, h)
        self.icon(s, icon, x + 0.32, y + 0.32, 0.6, tone)
        self.text(s, x + 0.32, y + 1.12, w - 0.64, 0.5, title, title_size, True, INK)
        if sub:
            self.text(s, x + 0.32, y + 1.68, w - 0.64, h - 1.8, sub, 16, False, MUTED, spacing=4)

    def stat(self, s, x, y, w, value, label, color=BRAND):
        self.text(s, x, y, w, 0.9, value, 54, True, color)
        self.text(s, x, y + 0.95, w, 0.4, label, 14, True, INK2)

    def chip(self, s, x, y, label, fill=BRAND_SOFT, color='A3360C', line='F6CDB2', size=13):
        w = 0.42 + len(label) * size * 0.0088
        self.rect(s, x, y, w, 0.42, fill=fill, line=line, radius=0.5)
        self.text(s, x, y, w, 0.42, label, size, True, color, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
        return w

    def chips(self, s, x, y, labels, maxw, **kw):
        cx, cy = x, y
        for lb in labels:
            w = 0.42 + len(lb) * kw.get('size', 13) * 0.0088
            if cx + w > x + maxw:
                cx, cy = x, cy + 0.54
            self.chip(s, cx, cy, lb, **kw)
            cx += w + 0.14
        return cy + 0.42

    def save(self, path):
        self.prs.save(path)


CROPS = []


def crop(path, l, t, r, b):
    """Recorta una imagen por fracciones (izquierda, arriba, derecha, abajo) y devuelve un PNG temporal."""
    from PIL import Image
    im = Image.open(path)
    w, h = im.size
    out = Path(tempfile.mkstemp(suffix='.png')[1])
    im.crop((int(l * w), int(t * h), int(r * w), int(b * h))).save(out)
    CROPS.append(out)
    return out


def build(assets, pptx_path):
    d = Deck(assets)
    shots = DOCS / 'manual' / 'capturas'
    diag = DOCS / 'diagramas'

    # Portada
    d.n += 1
    s = d.prs.slides.add_slide(d.blank)
    d.picture(s, assets['cover'], W - 6.6, 0.4, h=7.4)
    d.picture(s, assets['sena'], W - M - 0.86, 0.42, h=0.86)
    d.picture(s, assets['logo'], M, 1.2, h=0.62)
    d.gradient(s, M, 2.55, 0.9, 0.07)
    d.text(s, M, 2.85, 6.4, 1.8, 'Comunicados y ayuda\nen vivo para el piso\nde operaciones', 36, True, INK)
    d.text(s, M, 5.15, 6, 0.35, 'Erick Santiago Tamayo Garcia', 16, True, INK2)
    d.text(s, M, 5.52, 6, 0.35, 'Proyecto formativo · SENA · 2026', 13, False, MUTED)

    # 01 Problemática
    s = d.slide('Problemática')
    d.card(s, M, 2.35, 5.75, 3.2, 'megaphone', 'Cambios que llegan tarde', 'Correo, chats y voz\nNadie sabe quién leyó\nSe aplica el proceso viejo', 'red', 22)
    d.card(s, M + 6.08, 2.35, 5.75, 3.2, 'hand', 'Ayuda sin orden', 'Chat general o mano alzada\nAtención duplicada\nSolicitudes olvidadas', 'red', 22)

    # 02 Justificación
    s = d.slide('Justificación')
    cw = (W - 2 * M - 0.6) / 3
    for i, (ic, t, sub) in enumerate([('check', 'Lectura auditable', '«18 confirmaron, 2 no»'),
                                      ('users', 'Un único responsable', 'Sin atención duplicada\nTiempos medidos'),
                                      ('bolt', 'Tiempo real', 'Sin recargar la página')]):
        d.card(s, M + i * (cw + 0.3), 2.35, cw, 3.0, ic, t, sub, 'brand', 20)

    # 03 Objetivo general
    s = d.slide('Objetivo general')
    d.rect(s, M, 2.35, W - 2 * M, 3.6, fill=BRAND_SOFT, line='F6CDB2')
    d.icon(s, 'target', M + 0.5, 2.85, 0.9, 'solid')
    d.text(s, M + 1.75, 2.85, 9.5, 1.4, 'Aplicación web en tiempo real\npara el piso de operaciones de un BPO', 28, True, '3A1D13')
    for i, (ic, lb) in enumerate((('megaphone', 'Comunicados con confirmación auditable'), ('inbox', 'Cola de ayuda con un único responsable'))):
        x = M + 1.75 + i * 4.95
        d.rect(s, x, 4.5, 4.75, 0.9, fill='FFFFFF', line='F6CDB2', radius=0.2)
        d.icon(s, ic, x + 0.2, 4.65, 0.6)
        d.text(s, x + 0.95, 4.5, 3.7, 0.9, lb, 15, True, '3A1D13', anchor=MSO_ANCHOR.MIDDLE)

    # 04 Objetivos específicos
    s = d.slide('Objetivos específicos')
    items = [('megaphone', 'Comunicados y recordatorios'), ('inbox', 'Cola con prioridad y toma atómica'), ('lock', 'Auditoría inmutable'),
             ('shield', 'Acceso por rol'), ('cloud', 'Kubernetes por < 30 USD'), ('test', 'Pruebas con servicios reales')]
    cw, ch = (W - 2 * M - 0.6) / 3, 1.55
    for i, (ic, t) in enumerate(items):
        x, y = M + (i % 3) * (cw + 0.3), 2.3 + (i // 3) * (ch + 0.3)
        d.rect(s, x, y, cw, ch)
        d.icon(s, ic, x + 0.3, y + 0.47, 0.6)
        d.text(s, x + 0.3, y + 0.12, 0.6, 0.3, f'{i + 1}', 11, True, BRAND)
        d.text(s, x + 1.1, y, cw - 1.3, ch, t, 17, True, INK, anchor=MSO_ANCHOR.MIDDLE)

    # 05 Alcance
    s = d.slide('Alcance')
    lw = 7.2
    d.rect(s, M, 2.3, lw, 4.15, fill='FFFFFF')
    d.text(s, M + 0.35, 2.55, 4, 0.4, 'Incluye', 15, True, '047857')
    inc = ['Roles y acceso', 'Usuarios, campañas y equipos', 'Comunicados críticos', 'Recordatorios', 'Cola de ayuda', 'Chat de la solicitud',
           'Presencia en vivo', 'Tema claro y oscuro', 'Celular', 'Docker · minikube · AWS']
    d.chips(s, M + 0.35, 3.1, inc, lw - 0.7, fill='EBFBF3', color='047857', line='B3E8CF', size=14)
    rx = M + lw + 0.3
    rw = W - M - rx
    d.rect(s, rx, 2.3, rw, 4.15, fill='FFFFFF')
    d.text(s, rx + 0.35, 2.55, 4, 0.4, 'Fuera del alcance', 15, True, MUTED)
    d.chips(s, rx + 0.35, 3.1, ['Telefonía y CRM', 'Notificaciones push', 'Analítica histórica', 'App nativa', 'Dominio propio'], rw - 0.7,
            fill=SOFT, color=MUTED, line=LINE, size=14)

    # 06 Entregables
    s = d.slide('Entregables')
    items = [('code', 'Aplicación web'), ('server', 'API y gateway'), ('database', 'Base de datos'), ('cloud', 'Infraestructura'),
             ('doc', 'Documentación técnica'), ('users', 'Manuales por rol'), ('palette', 'Guía de marca'), ('test', '50 pruebas')]
    cw, ch = (W - 2 * M - 0.9) / 4, 1.85
    for i, (ic, t) in enumerate(items):
        x, y = M + (i % 4) * (cw + 0.3), 2.3 + (i // 4) * (ch + 0.3)
        d.rect(s, x, y, cw, ch)
        d.icon(s, ic, x + 0.3, y + 0.3, 0.6)
        d.text(s, x + 0.3, y + 1.1, cw - 0.5, 0.5, t, 17, True, INK)

    # 07 Matriz de requisitos
    s = d.slide('Matriz de requisitos')
    sw = (W - 2 * M) / 4
    for i, (v, lb) in enumerate([('26', 'Requisitos funcionales'), ('21', 'No funcionales · ISO 25010'), ('21', 'Reglas de negocio'), ('18', 'Requisitos de información')]):
        d.stat(s, M + i * sw, 2.45, sw - 0.2, v, lb)
    d.rect(s, M, 4.55, W - 2 * M, 1.6, fill=BRAND_SOFT, line='F6CDB2')
    d.icon(s, 'grid', M + 0.4, 4.85, 0.9, 'solid')
    d.text(s, M + 1.6, 4.55, 9, 1.6, 'Trazabilidad\nRequisito × caso de uso × clase × prueba', 20, True, '3A1D13', anchor=MSO_ANCHOR.MIDDLE)

    # 08 Casos de uso
    s = d.slide('Casos de uso')
    d.stat(s, M, 2.45, 3, '20', 'Casos de uso')
    d.stat(s, M, 4.1, 3, '4', 'Actores')
    d.chips(s, M, 5.55, ['Agente', 'Supervisor', 'Administrador', 'Worker'], 3.4, size=12)
    d.fit(s, diag / 'cu_supervisor.png', 3.9, 1.95, W - M - 3.9, 4.85, border=False)

    # 09 Historias de usuario
    s = d.slide('Historias de usuario')
    cw = (W - 2 * M - 0.6) / 3
    for i, (ic, t, who) in enumerate([('megaphone', 'Comunicado crítico con recordatorios', 'Supervisor'),
                                      ('inbox', 'Tomar sin duplicar y conversar', 'Supervisor · Agente'),
                                      ('shield', 'Publicar solo en mi alcance', 'Operación')]):
        x = M + i * (cw + 0.3)
        d.card(s, x, 2.3, cw, 3.2, ic, t, None, 'brand', 19)
        d.chip(s, x + 0.32, 4.75, who, size=12)
    d.chips(s, M, 5.85, ['Como · quiero · para', 'Gherkin · BDD', 'Dado · Cuando · Entonces'], W - 2 * M, fill=SOFT, color=INK2, line=LINE, size=13)

    # 10 Guía de marca
    s = d.slide('Guía de marca')
    d.rect(s, M, 2.3, 5.2, 4.15, fill='FFFFFF')
    d.fit(s, assets['logo'], M + 0.5, 2.7, 4.2, 1.0)
    d.text(s, M + 0.5, 4.15, 4.2, 0.4, 'Inter', 30, True, INK)
    d.text(s, M + 0.5, 4.75, 4.2, 0.9, 'Marca cálida\nEstados inequívocos', 18, True, INK2)
    d.chip(s, M + 0.5, 5.75, 'WCAG AA ≥ 4,5:1', fill='EBFBF3', color='047857', line='B3E8CF', size=12)
    swatches = [('C2410C', 'Terracota', 'FFFFFF'), ('3A1D13', 'Espresso', 'FFFFFF'), ('FBBF24', 'Ámbar', '1F1712'), ('86198F', 'Ciruela', 'FFFFFF'),
                ('E11D48', 'Crítico', 'FFFFFF'), ('EAB308', 'Atención', '1F1703'), ('059669', 'Éxito', 'FFFFFF'), ('F6F3EF', 'Fondo', INK)]
    gx = M + 5.5
    gw = (W - M - gx - 0.6) / 4
    for i, (hx, lb, fg) in enumerate(swatches):
        x, y = gx + (i % 4) * (gw + 0.2), 2.3 + (i // 4) * 2.15
        r = d.rect(s, x, y, gw, 1.95, fill=hx, line=LINE if hx == 'F6F3EF' else None, radius=0.1)
        d.text(s, x + 0.2, y + 1.2, gw - 0.3, 0.3, lb, 13, True, fg)
        d.text(s, x + 0.2, y + 1.5, gw - 0.3, 0.3, f'#{hx}', 10, False, fg)

    # 11 Mockups
    s = d.slide('Mockups')
    d.fit(s, crop(shots / '10-agente-comunicados.png', 0, 0, 1, 0.78), M, 2.05, 5.15, 4.35, border=True)
    d.fit(s, crop(shots / '24-supervisor-cola-oscuro.png', 0, 0, 1, 0.79), M + 5.3, 2.05, 4.45, 4.35, border=True)
    d.fit(s, crop(shots / '14-agente-celular.png', 0, 0, 1, 0.62), W - M - 1.95, 2.05, 1.95, 4.35, border=True)
    d.chips(s, M, 6.5, ['Agente · tema claro', 'Supervisor · tema oscuro', 'Celular'], 9, fill=SOFT, color=INK2, line=LINE, size=11)

    # 12-14 Modelos de datos
    for title, img, chips in [
        ('Modelo relacional', 'modelo-relacional.png', ['10 tablas', '17 llaves foráneas', 'PostgreSQL 17']),
        ('MER · Seguridad y administración', 'mer-seguridad-administracion.png', ['Usuarios y roles', 'Campañas', 'Equipos', 'Supervisores']),
        ('MER · Operación', 'mer-operacion.png', ['Comunicados', 'Confirmaciones', 'Cola de ayuda', 'Conversación']),
    ]:
        s = d.slide(title)
        d.fit(s, crop(diag / img, 0, 0.085, 1, 1), M, 1.95, W - 2 * M, 4.45)
        d.chips(s, M, 6.5, chips, 9, fill=SOFT, color=INK2, line=LINE, size=11)

    # 15 Recursos tecnológicos
    s = d.slide('Recursos tecnológicos')
    groups = [('code', 'Frontend', ['React 19', 'Vite', 'Socket.IO client']),
              ('server', 'Backend', ['Node.js 26', 'Express 5', 'Socket.IO', 'zod']),
              ('database', 'Datos', ['PostgreSQL 17', 'Redis 8', 'BullMQ']),
              ('cloud', 'Infraestructura', ['Docker', 'Kubernetes · EKS', 'Terraform', 'Nginx · Caddy']),
              ('git', 'Calidad', ['GitHub Actions', 'Vitest', 'ESLint'])]
    cw = (W - 2 * M - 1.2) / 5
    for i, (ic, t, tools) in enumerate(groups):
        x = M + i * (cw + 0.3)
        d.rect(s, x, 2.3, cw, 4.15)
        d.icon(s, ic, x + 0.3, 2.6, 0.6)
        d.text(s, x + 0.3, 3.4, cw - 0.4, 0.4, t, 15, True, INK)
        for j, tool in enumerate(tools):
            d.text(s, x + 0.3, 4.0 + j * 0.5, cw - 0.4, 0.4, tool, 14, False, INK2)

    # 16 Capas de seguridad
    s = d.slide('Capas de seguridad')
    layers = [('cloud', 'Red', 'Subredes privadas · TLS a la base · HTTPS'),
              ('shield', 'Borde', 'Nginx · CSP · cabeceras · un solo origen'),
              ('lock', 'Identidad', 'bcrypt · JWT 8 h · límite de intentos'),
              ('users', 'Autorización', 'Rol y alcance en REST y WebSocket'),
              ('database', 'Datos', 'Mínimo privilegio · triggers · auditoría inmutable')]
    for i, (ic, t, sub) in enumerate(layers):
        inset = i * 0.45
        x, y, w = M + inset, 2.2 + i * 0.86, W - 2 * M - 2 * inset
        shade = ['FAF8F5', 'FCF3EC', 'FBEADD', 'F9DFCD', 'F6D2B9'][i]
        d.rect(s, x, y, w, 0.74, fill=shade, line='F6CDB2', radius=0.3)
        d.icon(s, ic, x + 0.16, y + 0.11, 0.52, 'solid' if i == 4 else 'brand')
        d.text(s, x + 0.85, y, 2.2, 0.74, t, 16, True, '3A1D13', anchor=MSO_ANCHOR.MIDDLE)
        d.text(s, x + 3.0, y, w - 3.2, 0.74, sub, 14, False, INK2, anchor=MSO_ANCHOR.MIDDLE)

    d.save(pptx_path)
    for f in CROPS:
        f.unlink()


def main():
    soffice = shutil.which('soffice') or shutil.which('libreoffice')
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        assets = {}
        for name, path in ICONS.items():
            for tone, color in (('brand', '#C2410C'), ('red', '#BE123C'), ('green', '#047857'), ('solid', '#FFFFFF')):
                svg = tmp / f'{name}-{tone}.svg'
                svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="{color}" '
                               f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>')
                png = tmp / f'{name}-{tone}.png'
                subprocess.run(['rsvg-convert', '-w', '192', '-h', '192', str(svg), '-o', str(png)], check=True)
                assets[f'{name}-{tone}'] = png
        (tmp / 'cover.svg').write_text(COVER)
        for key, src, width in (('cover', tmp / 'cover.svg', 1600), ('logo', DOCS / 'branding' / 'logo-horizontal-claro.svg', 1600), ('sena', HERE / 'sena-logo.svg', 600)):
            out = tmp / f'{key}.png'
            subprocess.run(['rsvg-convert', '-w', str(width), str(src), '-o', str(out)], check=True)
            assets[key] = out
        pptx = tmp / 'Alza.pptx'
        build(assets, pptx)
        env = ['-env:UserInstallation=file://' + str(tmp / 'lo')]
        subprocess.run([soffice, '--headless', *env, '--convert-to', 'odp', '--outdir', str(OUT), str(pptx)], check=True, capture_output=True)
        embed_fonts(soffice, OUT / 'Alza.odp', tmp)
        subprocess.run([soffice, '--headless', *env, '--convert-to', 'pdf', '--outdir', str(OUT), str(OUT / 'Alza.odp')], check=True, capture_output=True)


EMBED = '''
import sys, time, uno
from com.sun.star.beans import PropertyValue
ctx = uno.getComponentContext()
resolver = ctx.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', ctx)
for _ in range(60):
    try:
        remote = resolver.resolve('uno:socket,host=127.0.0.1,port=2083;urp;StarOffice.ComponentContext')
        break
    except Exception:
        time.sleep(0.5)
desktop = remote.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', remote)
hidden = PropertyValue(); hidden.Name, hidden.Value = 'Hidden', True
url = uno.systemPathToFileUrl(sys.argv[1])
doc = desktop.loadComponentFromURL(url, '_blank', 0, (hidden,))
settings = doc.createInstance('com.sun.star.document.Settings')
settings.EmbedFonts = True
settings.EmbedOnlyUsedFonts = True
doc.store()
doc.close(True)
desktop.terminate()
'''


def embed_fonts(soffice, odp, tmp):
    """Incrusta las fuentes usadas (Inter) en el ODP, para que se vea igual sin tenerla instalada."""
    python = '/usr/bin/python3'
    if subprocess.run([python, '-c', 'import uno'], capture_output=True).returncode != 0:
        print('Aviso: sin el módulo uno de LibreOffice no se incrustan las fuentes.')
        return
    office = subprocess.Popen([soffice, '--headless', '--invisible', f'-env:UserInstallation=file://{tmp}/lo-embed',
                               '--accept=socket,host=127.0.0.1,port=2083;urp;'])
    try:
        subprocess.run([python, '-c', EMBED, str(odp)], check=True, timeout=120)
    finally:
        office.wait(timeout=60)
    keep_only_inter(odp)


def keep_only_inter(odp):
    """LibreOffice también incrusta la fuente asiática por defecto (decenas de MB); solo se conserva Inter."""
    import re
    import zipfile
    src = zipfile.ZipFile(odp)
    drop = [n for n in src.namelist() if n.startswith('Fonts/') and 'Inter' not in n]
    tmp = odp.with_suffix('.tmp')
    with zipfile.ZipFile(tmp, 'w') as out:
        for item in src.infolist():
            if item.filename in drop:
                continue
            data = src.read(item.filename)
            if item.filename in ('content.xml', 'styles.xml', 'META-INF/manifest.xml'):
                text = data.decode('utf-8')
                for name in drop:
                    text = re.sub(r'<svg:font-face-uri xlink:href="%s"[^>]*>.*?</svg:font-face-uri>' % re.escape(name), '', text, flags=re.S)
                    text = re.sub(r'<svg:font-face-uri xlink:href="%s"[^>]*/>' % re.escape(name), '', text)
                    text = re.sub(r'<manifest:file-entry manifest:full-path="%s"[^>]*/>' % re.escape(name), '', text)
                text = re.sub(r'<svg:font-face-src>\s*</svg:font-face-src>', '', text)
                data = text.encode('utf-8')
            compress = zipfile.ZIP_STORED if item.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            out.writestr(item, data, compress_type=compress)
    src.close()
    tmp.replace(odp)


if __name__ == '__main__':
    main()
