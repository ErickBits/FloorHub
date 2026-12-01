"""Genera los diagramas del modelo de datos de Alza con los colores de la marca.

Salida (en docs/diagramas):
  entidad-relacion.svg              modelo conceptual, notación de Chen
  modelo-relacional.svg             las 10 tablas y sus llaves
  mer-seguridad-administracion.svg  usuarios, campañas, equipos y supervisores
  mer-operacion.svg                 comunicados y cola de ayuda

Uso, desde docs/diagramas:
  python3 fuentes/modelos.py
  for f in entidad-relacion modelo-relacional mer-*; do rsvg-convert -w 2400 -b white "$f.svg" -o "$f.png"; done

Las columnas salen de db/migrations; si cambia el esquema, actualiza TABLES.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent
FONT = "Inter, 'Segoe UI', 'Noto Sans', Arial, sans-serif"

INK, INK2, MUTED, LINE, SOFT = '#12152B', '#363B5C', '#5D6382', '#E1E4F0', '#F7F8FC'
EDGE = '#4A5070'
MODULES = {
    'admin': ('Seguridad y administración', '#312E81', '#4F46E5'),
    'comm': ('Comunicados', '#5B21B6', '#8B5CF6'),
    'help': ('Cola de ayuda', '#155E75', '#0891B2'),
    'ref': ('Referencia a otro módulo', '#5D6382', '#8A90B0'),
}
BADGES = {'PK': ('#FFF7E8', '#FBDCA3', '#A14A06'), 'FK': ('#EEF0FF', '#C7CBFB', '#4338CA'), 'UQ': ('#EBFBF3', '#B3E8CF', '#047857')}

# (columna, tipo, insignias)
TABLES = {
    'campaigns': ('admin', [('id', 'uuid', 'PK'), ('name', 'text', 'UQ'), ('is_active', 'boolean', ''), ('created_at', 'timestamptz', '')]),
    'teams': ('admin', [('id', 'uuid', 'PK'), ('campaign_id', 'uuid', 'FK'), ('name', 'text', ''), ('is_active', 'boolean', ''), ('created_at', 'timestamptz', '')]),
    'users': ('admin', [('id', 'uuid', 'PK'), ('email', 'text', 'UQ'), ('password_hash', 'text', ''), ('full_name', 'text', ''), ('role', 'user_role', ''),
                        ('team_id', 'uuid', 'FK'), ('is_active', 'boolean', ''), ('created_at', 'timestamptz', ''), ('updated_at', 'timestamptz', '')]),
    'team_supervisors': ('admin', [('team_id', 'uuid', 'PK FK'), ('user_id', 'uuid', 'PK FK')]),
    'announcements': ('comm', [('id', 'uuid', 'PK'), ('author_id', 'uuid', 'FK'), ('title', 'text', ''), ('body', 'text', ''), ('priority', 'announcement_priority', ''),
                               ('reminder_interval_minutes', 'integer', ''), ('reminders_sent', 'integer', ''), ('next_reminder_at', 'timestamptz', ''),
                               ('expires_at', 'timestamptz', ''), ('published_at', 'timestamptz', '')]),
    'announcement_targets': ('comm', [('id', 'uuid', 'PK'), ('announcement_id', 'uuid', 'FK'), ('campaign_id', 'uuid', 'FK'), ('team_id', 'uuid', 'FK'), ('user_id', 'uuid', 'FK')]),
    'announcement_recipients': ('comm', [('announcement_id', 'uuid', 'PK FK'), ('user_id', 'uuid', 'PK FK'), ('reminder_count', 'integer', ''), ('last_reminded_at', 'timestamptz', '')]),
    'announcement_acks': ('comm', [('announcement_id', 'uuid', 'PK FK'), ('user_id', 'uuid', 'PK FK'), ('acknowledged_at', 'timestamptz', '')]),
    'help_requests': ('help', [('id', 'uuid', 'PK'), ('team_id', 'uuid', 'FK'), ('agent_id', 'uuid', 'FK'), ('type', 'help_type', ''), ('priority', 'smallint', ''),
                               ('summary', 'text', ''), ('status', 'help_status', ''), ('claimed_by', 'uuid', 'FK'), ('created_at', 'timestamptz', ''),
                               ('claimed_at', 'timestamptz', ''), ('resolved_at', 'timestamptz', '')]),
    'help_request_replies': ('help', [('id', 'uuid', 'PK'), ('help_request_id', 'uuid', 'FK'), ('author_id', 'uuid', 'FK'), ('body', 'text', ''), ('created_at', 'timestamptz', '')]),
}

TW, TH, RH = 340, 44, 28  # ancho de tabla, alto de cabecera y de fila


def text(x, y, s, size=14, weight=400, fill=INK, anchor='start', extra=''):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>'


LOGO = ('<defs><linearGradient id="alza-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a1d13"/><stop offset="1" stop-color="#1c0f0a"/></linearGradient><linearGradient id="alza-fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FB923C"/><stop offset="1" stop-color="#EA580C"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#alza-bg)"/><path d="M9 24 12.5 8.5a1.5 1.5 0 0 1 2.4-.9L26 15Z" fill="url(#alza-fur)"/><path d="M55 24 51.5 8.5a1.5 1.5 0 0 0-2.4-.9L38 15Z" fill="url(#alza-fur)"/><path d="M13 20 15 11.5 21.5 16Z M51 20 49 11.5 42.5 16Z" fill="#1c0f0a"/><path d="M32 11c6 0 11 1.5 15 4.5 4 3 6.5 7 7.5 12L60 33l-5.2 2.4L58.5 41l-6.3 1.2C50 50 42 57 32 58c-10-1-18-8-20.2-15.8L5.5 41l3.7-5.6L4 33l5.5-5.5c1-5 3.5-9 7.5-12C21 12.5 26 11 32 11Z" fill="url(#alza-fur)"/><g fill="#1c0f0a"><path d="M30.3 11.1h3.4L32 18Z"/><path d="M23.5 12.6 27 12l-.6 6.5Z M40.5 12.6 37 12l.6 6.5Z"/><path d="M5.5 31.5l11 2.2-10 2.3Z M58.5 31.5l-11 2.2 10 2.3Z"/><path d="M8 39.5l9 .3-7.5 3.4Z M56 39.5l-9 .3 7.5 3.4Z"/><path d="M11.5 24.5 18 27l-7 .8Z M52.5 24.5 46 27l7 .8Z"/></g><path d="M17.5 24.5 28 28.5 26 31c-3.5.3-6.5-1.7-8.5-6.5Z" fill="#FDE047"/><path d="M46.5 24.5 36 28.5 38 31c3.5.3 6.5-1.7 8.5-6.5Z" fill="#FDE047"/><path d="M23 27.6h2.2l-.2 3h-1.8Z M41 27.6h-2.2l.2 3h1.8Z" fill="#1c0f0a"/><path d="M16.5 23 29 27.5 28.4 29 16 24.5Z M47.5 23 35 27.5l.6 1.5L48 24.5Z" fill="#1c0f0a"/><path d="M32 29.5c3.6 0 6.2 2 9.8 3.6 4.7 2.1 7 5.8 6.4 10-.8 6.4-7.3 12.6-16.2 13.1-8.9-.5-15.4-6.7-16.2-13.1-.6-4.2 1.7-7.9 6.4-10 3.6-1.6 6.2-3.6 9.8-3.6Z" fill="#FFF3E6"/><path d="M32 35.6 43.2 53.4c.4.8-.1 1.6-1 1.6H21.8c-.9 0-1.4-.8-1-1.6Z" fill="#5B1010" stroke="#5B1010" stroke-width="1.6" stroke-linejoin="round"/><path d="M24.4 46h15.2l1.7 3H22.7Z" fill="#FFFFFF"/><path d="M25.3 46l1.4-4.6 1.6 4.6Z M38.7 46l-1.4-4.6-1.6 4.6Z" fill="#FFFFFF"/><path d="M23.4 52.6h17.2l.9 1.6H22.5Z" fill="#FB7185"/><path d="M28.4 29.6h7.2c.8 0 1.2.9.7 1.5l-3.3 3.3a1.4 1.4 0 0 1-2 0l-3.3-3.3c-.5-.6-.1-1.5.7-1.5Z" fill="#2a1610"/>')


class Canvas:
    def __init__(self, width, height, title, subtitle):
        self.w, self.h = width, height
        self.back, self.lines, self.front = [], [], []
        self.front += [
            f'<g transform="translate(40 30) scale(0.78)">{LOGO}</g>',
            f'<text x="104" y="68" font-family="{FONT}" font-size="30" font-weight="800" letter-spacing="-0.6">'
            f'<tspan fill="#C2410C">A</tspan><tspan fill="{INK}">lza</tspan></text>',
            text(width - 40, 58, title, 26, 700, INK, 'end'),
            text(width - 40, 84, subtitle, 15, 400, MUTED, 'end'),
            f'<line x1="40" y1="106" x2="{width - 40}" y2="106" stroke="{LINE}"/>',
        ]

    def save(self, name):
        body = '\n'.join(self.back + self.lines + self.front)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               f'<rect width="100%" height="100%" fill="#FFFFFF"/>\n{body}\n</svg>\n')
        (OUT / name).write_text(svg, encoding='utf-8')


# ---------- Modelo relacional ----------

class Relational(Canvas):
    def __init__(self, *args):
        super().__init__(*args)
        self.pos = {}
        self.gid = 0

    def table(self, name, x, y, module=None, columns=None):
        mod, cols = TABLES[name]
        mod = module or mod
        cols = columns or cols
        self.pos[name] = (x, y, cols)
        _, c1, c2 = MODULES[mod]
        self.gid += 1
        h = TH + RH * len(cols)
        g = [f'<defs><linearGradient id="h{self.gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>',
             f'<rect x="{x + 2}" y="{y + 4}" width="{TW}" height="{h}" rx="12" fill="#12152B" fill-opacity="0.06"/>',
             f'<rect x="{x}" y="{y}" width="{TW}" height="{h}" rx="12" fill="#fff" stroke="{c2}" stroke-width="1.4"/>',
             f'<path d="M{x} {y + TH} V{y + 12} a12 12 0 0 1 12 -12 H{x + TW - 12} a12 12 0 0 1 12 12 V{y + TH} Z" fill="url(#h{self.gid})"/>',
             text(x + 16, y + 28, name, 16, 700, '#fff')]
        for i, (col, typ, flags) in enumerate(cols):
            ry = y + TH + i * RH
            if i % 2:
                g.append(f'<rect x="{x + 1}" y="{ry}" width="{TW - 2}" height="{RH}" fill="{SOFT}"/>')
            bx = x + 12
            for flag in flags.split():
                bg, br, fg = BADGES[flag]
                g.append(f'<rect x="{bx}" y="{ry + 6}" width="26" height="16" rx="4" fill="{bg}" stroke="{br}"/>')
                g.append(text(bx + 13, ry + 18, flag, 9.5, 700, fg, 'middle'))
                bx += 30
            key = 'PK' in flags
            g.append(text(x + 74, ry + 19, col, 13.5, 650 if key else 450, INK if key else INK2))
            g.append(text(x + TW - 14, ry + 19, typ, 11.5, 450, MUTED, 'end'))
        self.back.append('\n'.join(g))

    def anchor(self, name, col, side):
        x, y, cols = self.pos[name]
        i = [c[0] for c in cols].index(col)
        return (x if side == 'L' else x + TW), y + TH + i * RH + RH / 2

    def link(self, many, one, via, many_kind='many', one_kind='one'):
        """many/one: (tabla, columna, lado). via: puntos intermedios [(x, y) o ('x', valor) / ('y', valor)]."""
        a = self.anchor(*many)
        b = self.anchor(*one)
        da = -1 if many[2] == 'L' else 1
        db = -1 if one[2] == 'L' else 1
        pts = [a, (a[0] + da * 24, a[1])]
        cur = pts[-1]
        for p in via:
            if p[0] == 'x':
                cur = (p[1], cur[1])
            elif p[0] == 'y':
                cur = (cur[0], p[1])
            else:
                cur = p
            pts.append(cur)
        end_out = (b[0] + db * 24, b[1])
        if cur[1] != end_out[1]:
            pts.append((cur[0], end_out[1]))
        pts += [end_out, b]
        d = 'M' + ' L'.join(f'{px:.1f} {py:.1f}' for px, py in pts)
        self.lines.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>')
        self.lines.append(f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="1.6" stroke-linejoin="round"/>')
        self.front.append(marker(a, da, many_kind))
        self.front.append(marker(b, db, one_kind))


def marker(p, d, kind):
    x, y = p
    out = []
    s = f'stroke="{EDGE}" stroke-width="1.6" fill="none"'
    if kind in ('many', 'many0'):
        out.append(f'<path d="M{x + d * 14} {y} L{x} {y - 8} M{x + d * 14} {y} L{x} {y + 8} M{x + d * 14} {y} L{x} {y}" {s}/>')
        if kind == 'many':
            out.append(f'<line x1="{x + d * 19}" y1="{y - 7}" x2="{x + d * 19}" y2="{y + 7}" {s}/>')
        else:
            out.append(f'<circle cx="{x + d * 21}" cy="{y}" r="4.5" stroke="{EDGE}" stroke-width="1.6" fill="#fff"/>')
    elif kind == 'one':
        for k in (8, 14):
            out.append(f'<line x1="{x + d * k}" y1="{y - 7}" x2="{x + d * k}" y2="{y + 7}" {s}/>')
    elif kind == 'one0':
        out.append(f'<line x1="{x + d * 8}" y1="{y - 7}" x2="{x + d * 8}" y2="{y + 7}" {s}/>')
        out.append(f'<circle cx="{x + d * 17}" cy="{y}" r="4.5" stroke="{EDGE}" stroke-width="1.6" fill="#fff"/>')
    return ''.join(out)


def legend(c, x, y, w, modules, rules):
    rows = 3 + 2 + len(modules)
    h = 64 + rows * 24 + (30 + len(rules) * 21 if rules else 0)
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{SOFT}" stroke="{LINE}"/>',
         text(x + 20, y + 32, 'Convenciones', 15, 700)]
    cy = y + 58
    for flag, label in (('PK', 'Llave primaria'), ('FK', 'Llave foránea'), ('UQ', 'Valor único')):
        bg, br, fg = BADGES[flag]
        g += [f'<rect x="{x + 20}" y="{cy - 12}" width="26" height="16" rx="4" fill="{bg}" stroke="{br}"/>',
              text(x + 33, cy, flag, 9.5, 700, fg, 'middle'), text(x + 58, cy, label, 13, 400, INK2)]
        cy += 24
    for kind, label in (('one', 'Exactamente uno'), ('many', 'Uno o muchos'), ('many0', 'Cero o muchos (FK opcional)')):
        g.append(f'<line x1="{x + 20}" y1="{cy - 4}" x2="{x + 52}" y2="{cy - 4}" stroke="{EDGE}" stroke-width="1.6"/>')
        g.append(marker((x + 52, cy - 4), -1, kind))
        g.append(text(x + 66, cy, label, 13, 400, INK2))
        cy += 24
    for mod in modules:
        _, c1, c2 = MODULES[mod]
        g += [f'<rect x="{x + 20}" y="{cy - 13}" width="32" height="16" rx="4" fill="{c2}"/>', text(x + 66, cy, MODULES[mod][0], 13, 400, INK2)]
        cy += 24
    if rules:
        cy += 10
        g.append(text(x + 20, cy, 'Reglas que garantiza la base de datos', 13.5, 700))
        cy += 22
        for r in rules:
            g.append(text(x + 20, cy, '• ' + r, 12.5, 400, INK2))
            cy += 21
    c.front.append('\n'.join(g))


RULES_ALL = [
    'Solo los agentes tienen team_id (CHECK).',
    'Un destino apunta a una sola cosa (num_nonnulls = 1).',
    'Una solicitud activa por agente (índice único parcial).',
    'announcement_acks es de solo inserción (triggers).',
    'Un comunicado publicado no se puede editar.',
    'Borrados restringidos: los registros se desactivan.',
]


def relational_full():
    c = Relational(2000, 1240, 'Modelo relacional', 'Modelo lógico · PostgreSQL 17 · 10 tablas en 3 módulos')
    ax, bx, cx, dx = 80, 560, 1080, 1580
    c.table('campaigns', ax, 150)
    c.table('teams', ax, 380)
    c.table('team_supervisors', ax, 640)
    c.table('users', bx, 150)
    c.table('help_requests', bx, 540)
    c.table('help_request_replies', bx, 960)
    c.table('announcements', cx, 150)
    c.table('announcement_targets', cx, 560)
    c.table('announcement_recipients', dx, 150)
    c.table('announcement_acks', dx, 400)
    # Seguridad y administración
    c.link(('teams', 'campaign_id', 'L'), ('campaigns', 'id', 'L'), [('x', 40)])
    c.link(('users', 'team_id', 'L'), ('teams', 'id', 'R'), [('x', 490)], 'many0')
    c.link(('team_supervisors', 'team_id', 'R'), ('teams', 'id', 'R'), [('x', 440)])
    c.link(('team_supervisors', 'user_id', 'R'), ('users', 'id', 'L'), [('x', 520)])
    # Cola de ayuda
    c.link(('help_requests', 'team_id', 'L'), ('teams', 'id', 'R'), [('x', 465)])
    c.link(('help_requests', 'agent_id', 'R'), ('users', 'id', 'R'), [('x', 940)])
    c.link(('help_requests', 'claimed_by', 'R'), ('users', 'id', 'R'), [('x', 960)], 'many0')
    c.link(('help_request_replies', 'help_request_id', 'L'), ('help_requests', 'id', 'L'), [('x', 535)])
    c.link(('help_request_replies', 'author_id', 'R'), ('users', 'id', 'R'), [('x', 980)])
    # Comunicados
    c.link(('announcements', 'author_id', 'L'), ('users', 'id', 'R'), [('x', 1000)])
    c.link(('announcement_targets', 'announcement_id', 'R'), ('announcements', 'id', 'R'), [('x', 1460)])
    c.link(('announcement_targets', 'campaign_id', 'L'), ('campaigns', 'id', 'R'), [('x', 1040), ('y', 126), ('x', 450)], 'many0')
    c.link(('announcement_targets', 'team_id', 'L'), ('teams', 'id', 'R'), [('x', 1030), ('y', 920), ('x', 455)], 'many0')
    c.link(('announcement_targets', 'user_id', 'L'), ('users', 'id', 'R'), [('x', 1020)], 'many0')
    c.link(('announcement_recipients', 'announcement_id', 'L'), ('announcements', 'id', 'R'), [])
    c.link(('announcement_recipients', 'user_id', 'L'), ('users', 'id', 'R'), [('x', 1520), ('y', 136), ('x', 1010)])
    c.link(('announcement_acks', 'announcement_id', 'R'), ('announcement_recipients', 'announcement_id', 'R'), [('x', 1960)], 'one0', 'one')
    legend(c, dx - 40, 560, TW + 80, ['admin', 'comm', 'help'], RULES_ALL)
    c.save('modelo-relacional.svg')


def mer_admin():
    c = Relational(1640, 860, 'MER · Seguridad y administración', 'Usuarios, roles, campañas, equipos y supervisores · 4 tablas')
    c.table('campaigns', 80, 150)
    c.table('teams', 80, 400)
    c.table('users', 600, 150)
    c.table('team_supervisors', 600, 560)
    c.link(('teams', 'campaign_id', 'L'), ('campaigns', 'id', 'L'), [('x', 44)])
    c.link(('users', 'team_id', 'L'), ('teams', 'id', 'R'), [('x', 500)], 'many0')
    c.link(('team_supervisors', 'team_id', 'L'), ('teams', 'id', 'R'), [('x', 530)])
    c.link(('team_supervisors', 'user_id', 'R'), ('users', 'id', 'R'), [('x', 1000)])
    notes = [
        ('Roles (user_role)', 'agent · supervisor · admin'),
        ('Contraseñas', 'Solo el hash bcrypt (password_hash), nunca se devuelve'),
        ('Correo único', 'Índice único sobre lower(email)'),
        ('Coherencia de rol', 'CHECK: solo el agente tiene team_id'),
        ('Supervisión', 'N:M con team_supervisors; define su alcance'),
        ('Baja lógica', 'is_active = false; no se borran filas'),
        ('Permisos', 'Rol floorhub_app sin DELETE ni TRUNCATE'),
    ]
    x, y, w = 1060, 150, 540
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{70 + len(notes) * 56}" rx="14" fill="{SOFT}" stroke="{LINE}"/>',
         text(x + 22, y + 36, 'Reglas de seguridad y administración', 16, 700)]
    for i, (k, v) in enumerate(notes):
        yy = y + 76 + i * 56
        g += [f'<rect x="{x + 22}" y="{yy - 13}" width="6" height="36" rx="3" fill="#4F46E5"/>',
              text(x + 40, yy + 2, k, 13.5, 700, INK), text(x + 40, yy + 21, v, 13, 400, INK2)]
    c.front.append('\n'.join(g))
    legend(c, 80, 640, 420, [], [])
    c.save('mer-seguridad-administracion.svg')


def mer_operacion():
    c = Relational(1900, 1060, 'MER · Operación', 'Comunicados con confirmación y cola de ayuda con conversación · 6 tablas')
    ref = lambda: [('id', 'uuid', 'PK')]
    c.table('announcement_targets', 80, 150)
    c.table('announcements', 540, 150)
    c.table('announcement_recipients', 540, 590)
    c.table('announcement_acks', 540, 830)
    c.table('campaigns', 1010, 150, 'ref', ref())
    c.table('teams', 1010, 290, 'ref', ref())
    c.table('users', 1010, 430, 'ref', ref())
    c.table('help_requests', 1480, 150)
    c.table('help_request_replies', 1480, 600)
    c.link(('announcement_targets', 'announcement_id', 'R'), ('announcements', 'id', 'L'), [('x', 470)])
    c.link(('announcement_targets', 'campaign_id', 'R'), ('campaigns', 'id', 'L'), [('x', 435), ('y', 126), ('x', 960)], 'many0')
    c.link(('announcement_targets', 'team_id', 'R'), ('teams', 'id', 'L'), [('x', 455), ('y', 540), ('x', 950)], 'many0')
    c.link(('announcement_targets', 'user_id', 'R'), ('users', 'id', 'L'), [('x', 445), ('y', 552), ('x', 975)], 'many0')
    c.link(('announcements', 'author_id', 'R'), ('users', 'id', 'L'), [('x', 920)])
    c.link(('announcement_recipients', 'announcement_id', 'L'), ('announcements', 'id', 'L'), [('x', 500)])
    c.link(('announcement_recipients', 'user_id', 'R'), ('users', 'id', 'L'), [('x', 940)])
    c.link(('announcement_acks', 'announcement_id', 'R'), ('announcement_recipients', 'announcement_id', 'R'), [('x', 910)], 'one0', 'one')
    c.link(('help_requests', 'team_id', 'L'), ('teams', 'id', 'R'), [('x', 1420)])
    c.link(('help_requests', 'agent_id', 'L'), ('users', 'id', 'R'), [('x', 1400)])
    c.link(('help_requests', 'claimed_by', 'L'), ('users', 'id', 'R'), [('x', 1410)], 'many0')
    c.link(('help_request_replies', 'help_request_id', 'R'), ('help_requests', 'id', 'R'), [('x', 1860)])
    c.link(('help_request_replies', 'author_id', 'L'), ('users', 'id', 'R'), [('x', 1390)])
    legend(c, 80, 620, 400, ['comm', 'help', 'ref'], [
        'Un destino apunta a una sola cosa.',
        'Audiencia congelada al publicar.',
        'Confirmaciones de solo inserción.',
        'Una solicitud activa por agente.',
        'Mensajes solo mientras está en atención.',
    ])
    c.save('mer-operacion.svg')


# ---------- Modelo conceptual (Chen) ----------

def chen():
    c = Canvas(2120, 1540, 'Diagrama entidad-relación', 'Modelo conceptual · notación de Chen · 6 entidades')
    ents = {
        'CAMPAÑA': (270, 330), 'EQUIPO': (270, 830), 'USUARIO': (1000, 830),
        'COMUNICADO': (1720, 830), 'SOLICITUD DE AYUDA': (1000, 1300), 'MENSAJE': (1640, 1300),
    }
    EW, EH = 220, 64

    def edge(p, q):
        return f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{EDGE}" stroke-width="1.5"/>'

    def card(p, s, dx=0, dy=-10):
        c.front.append(text(p[0] + dx, p[1] + dy, s, 14, 700, '#4338CA', 'middle'))

    def rel(name, at, links, note=None):
        x, y = at
        w, h = 150, 84
        for target, point, label, lpos in links:
            c.lines.append(edge(at, point))
            card(lpos, label)
        c.front.append(f'<path d="M{x - w / 2} {y} L{x} {y - h / 2} L{x + w / 2} {y} L{x} {y + h / 2} Z" fill="#FFF7E8" stroke="#D97706" stroke-width="1.6"/>')
        c.front.append(text(x, y + 5, name, 14, 700, '#7C2D12', 'middle'))
        if note:
            c.front.append(text(note[0], note[1], note[2], 12, 400, MUTED, 'middle'))

    def attr(owner, at, label, key=False):
        x, y = at
        c.lines.append(edge(owner, at))
        c.front.append(f'<ellipse cx="{x}" cy="{y}" rx="78" ry="26" fill="#fff" stroke="#8A90B0" stroke-width="1.2"/>')
        lines = label.split('\n')
        for i, ln in enumerate(lines):
            yy = y + 5 + (i - (len(lines) - 1) / 2) * 15
            c.front.append(text(x, yy, ln, 13, 600 if key else 400, INK if key else INK2, 'middle', 'text-decoration="underline"' if key else ''))

    E = ents
    # Atributos
    for at, lb, k in (((110, 170), 'id_campaña', True), ((290, 150), 'nombre', False), ((470, 170), 'activa', False), ((110, 470), 'fecha creación', False)):
        attr(E['CAMPAÑA'], at, lb, k)
    for at, lb, k in (((95, 690), 'id_equipo', True), ((95, 960), 'nombre', False), ((270, 1010), 'activo', False)):
        attr(E['EQUIPO'], at, lb, k)
    for at, lb, k in (((790, 610), 'id_usuario', True), ((1150, 470), 'contraseña\n(hash)', False), ((1210, 660), 'correo', False),
                      ((780, 700), 'activo', False), ((800, 995), 'nombre completo', False), ((1180, 1000), 'rol', False)):
        attr(E['USUARIO'], at, lb, k)
    for at, lb, k in (((1960, 680), 'id_comunicado', True), ((2000, 770), 'título', False), ((2000, 860), 'mensaje', False),
                      ((1990, 950), 'prioridad', False), ((1930, 1050), 'recordar cada\n(min)', False), ((1730, 1060), 'fecha\npublicación', False)):
        attr(E['COMUNICADO'], at, lb, k)
    for at, lb, k in (((770, 1420), 'id_solicitud', True), ((940, 1470), 'tipo', False), ((1100, 1470), 'prioridad', False),
                      ((1260, 1430), 'estado', False), ((700, 1300), 'resumen', False), ((1290, 1180), 'creada / tomada\n/ resuelta', False)):
        attr(E['SOLICITUD DE AYUDA'], at, lb, k)
    for at, lb, k in (((1860, 1220), 'id_mensaje', True), ((1890, 1310), 'texto', False), ((1820, 1420), 'fecha', False)):
        attr(E['MENSAJE'], at, lb, k)

    # Relaciones
    rel('agrupa', (270, 580), [(None, (270, 362), '1', (285, 390)), (None, (270, 798), 'N', (285, 785))])
    rel('integra', (630, 735), [(None, (380, 815), '1', (400, 795)), (None, (890, 815), 'N', (870, 800))], (630, 680, '(agentes)'))
    rel('supervisa', (630, 925), [(None, (380, 845), 'M', (400, 875)), (None, (890, 845), 'N', (870, 880))], (630, 985, '(supervisores)'))
    rel('se dirige a', (1000, 330), [(None, (380, 330), 'N', (400, 320)), (None, (1000, 798), 'N', (1018, 785)),
                                     (None, (360, 798), 'N', (380, 780))], None)
    c.lines.append(f'<path d="M1075 330 H1720 V798" fill="none" stroke="{EDGE}" stroke-width="1.5"/>')
    card((1738, 785), 'M')
    c.front.append(text(1400, 318, 'exactamente un destino por registro: campaña, equipo o usuario', 12, 400, MUTED, 'middle'))
    rel('recibe', (1370, 700), [(None, (1110, 805), 'M', (1130, 790)), (None, (1610, 805), 'N', (1590, 790))])
    attr((1370, 700), (1260, 560), 'n.º recordatorios')
    attr((1370, 700), (1480, 560), 'último\nrecordatorio')
    rel('publica', (1370, 830), [(None, (1110, 830), '1', (1128, 820)), (None, (1610, 830), 'N', (1592, 820))])
    rel('confirma', (1370, 960), [(None, (1110, 855), 'M', (1130, 885)), (None, (1610, 855), 'N', (1590, 885))])
    attr((1370, 960), (1560, 1050), 'fecha\nconfirmación')
    rel('crea', (890, 1070), [(None, (960, 862), '1', (945, 890)), (None, (950, 1268), 'N', (935, 1255))], (765, 1075, '(agente)'))
    rel('atiende', (1110, 1070), [(None, (1040, 862), '1', (1055, 890)), (None, (1050, 1268), 'N', (1068, 1255))], (1205, 1105, '(supervisor)'))
    rel('pertenece a', (560, 1160), [(None, (330, 862), '1', (360, 885)), (None, (890, 1290), 'N', (870, 1278))])
    rel('contiene', (1320, 1300), [(None, (1110, 1300), '1', (1128, 1290)), (None, (1530, 1300), 'N', (1512, 1290))])
    rel('escribe', (1450, 1130), [(None, (1090, 862), '1', (1110, 880)), (None, (1590, 1268), 'N', (1575, 1255))])

    for name, (x, y) in ents.items():
        w = EW + (40 if len(name) > 12 else 0)
        c.front.append(f'<rect x="{x - w / 2}" y="{y - EH / 2}" width="{w}" height="{EH}" rx="10" fill="#EEF0FF" stroke="#4F46E5" stroke-width="1.8"/>')
        c.front.append(text(x, y + 6, name, 16, 750, '#1E1B4B', 'middle'))

    lx, ly = 40, 1310
    c.front.append('\n'.join([
        f'<rect x="{lx}" y="{ly}" width="520" height="200" rx="14" fill="{SOFT}" stroke="{LINE}"/>',
        text(lx + 20, ly + 32, 'Convenciones', 15, 700),
        f'<rect x="{lx + 20}" y="{ly + 52}" width="90" height="34" rx="8" fill="#EEF0FF" stroke="#4F46E5" stroke-width="1.6"/>',
        text(lx + 65, ly + 74, 'Entidad', 13, 700, '#1E1B4B', 'middle'), text(lx + 130, ly + 74, 'Objeto del negocio con datos propios', 13, 400, INK2),
        f'<path d="M{lx + 20} {ly + 120} L{lx + 65} {ly + 100} L{lx + 110} {ly + 120} L{lx + 65} {ly + 140} Z" fill="#FFF7E8" stroke="#D97706" stroke-width="1.5"/>',
        text(lx + 65, ly + 124, 'Relación', 11.5, 700, '#7C2D12', 'middle'), text(lx + 130, ly + 124, 'Vínculo; 1, N y M son cardinalidades', 13, 400, INK2),
        f'<ellipse cx="{lx + 65}" cy="{ly + 172}" rx="45" ry="16" fill="#fff" stroke="#8A90B0"/>',
        text(lx + 65, ly + 176, 'Atributo', 11.5, 400, INK2, 'middle'), text(lx + 130, ly + 176, 'Dato; subrayado = identificador único', 13, 400, INK2),
    ]))
    c.save('entidad-relacion.svg')


if __name__ == '__main__':
    relational_full()
    mer_admin()
    mer_operacion()
    chen()
