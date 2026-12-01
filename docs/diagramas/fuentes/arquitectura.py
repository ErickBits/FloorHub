"""Genera los diagramas de arquitectura por capas y de capas de seguridad de Alza.

Salida (en docs/diagramas):
  arquitectura-capas.svg   presentación, borde, aplicación y datos, con el flujo de una petición
  capas-seguridad.svg      defensa en profundidad: cinco capas, sus controles y dónde están en el código

Uso, desde docs/diagramas:
  python3 fuentes/arquitectura.py
  for f in arquitectura-capas capas-seguridad; do rsvg-convert -w 2400 -b white "$f.svg" -o "$f.png"; done

Usa el mismo encabezado y la misma tipografía que fuentes/modelos.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelos import EDGE, INK, INK2, LINE, MUTED, Canvas, text  # noqa: E402

# Una banda por capa: (título, subtítulo, color oscuro, color claro, fondo suave)
BANDS = {
    'ui': ('1 · Presentación', 'Navegador · React 19 + Vite (SPA)', '#7C2D12', '#C2410C', '#FDF0E7'),
    'edge': ('2 · Borde', 'Nginx · un solo origen para la SPA, la API y el socket', '#3A1D13', '#6E4A3A', '#F6F1EC'),
    'app': ('3 · Aplicación', 'Node.js 26 · tres servicios que comparten @floorhub/shared', '#312E81', '#4F46E5', '#EEF0FF'),
    'data': ('4 · Datos', 'Estado durable en PostgreSQL y estado efímero en Redis', '#155E75', '#0891B2', '#E6F6FA'),
}


def band(c, key, x, y, w, h):
    title, subtitle, dark, light, soft = BANDS[key]
    gid = f'band-{key}'
    c.back.append(
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{dark}"/>'
        f'<stop offset="1" stop-color="{light}"/></linearGradient></defs>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{soft}" stroke="{light}" stroke-width="1.5"/>'
        f'<path d="M{x} {y + 46} V{y + 16} a16 16 0 0 1 16 -16 H{x + w - 16} a16 16 0 0 1 16 16 V{y + 46} Z" fill="url(#{gid})"/>')
    c.front.append(text(x + 22, y + 30, title, 19, 800, '#FFFFFF'))
    c.front.append(text(x + w - 22, y + 30, subtitle, 14, 500, '#FFFFFF', 'end', 'opacity="0.92"'))
    return light


def card(c, x, y, w, h, title, lines, accent, mono=None):
    c.back.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="1.2"/>'
                  f'<rect x="{x}" y="{y + 12}" width="4" height="{h - 24}" rx="2" fill="{accent}"/>')
    c.front.append(text(x + 18, y + 28, title, 15, 700, INK))
    if mono:
        c.front.append(text(x + w - 14, y + 28, mono, 11.5, 600, MUTED, 'end', 'font-style="italic"'))
    for i, line in enumerate(lines):
        c.front.append(text(x + 18, y + 54 + i * 21, f'• {line}', 13, 400, INK2))


def arrow(c, x1, y1, x2, y2, label, side='right'):
    c.lines.append(f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{EDGE}" stroke-width="2" marker-end="url(#arrow)"/>')
    lx = x1 + (14 if side == 'right' else -14)
    anchor = 'start' if side == 'right' else 'end'
    my = (y1 + y2) / 2 + 5
    width = len(label) * 6.9 + 16
    rx = lx - 8 if side == 'right' else lx - width + 8
    c.front.append(f'<rect x="{rx:.1f}" y="{my - 16:.1f}" width="{width:.1f}" height="22" rx="11" fill="#FFFFFF" stroke="{LINE}"/>')
    c.front.append(text(lx, my, label, 12, 600, INK2, anchor))


ARROW_DEF = (f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0 0 L10 5 L0 10 z" fill="{EDGE}"/></marker></defs>')


def capas():
    W, H = 1600, 1330
    c = Canvas(W, H, 'Arquitectura por capas', 'Flujo de una petición REST y de un evento en tiempo real · cuatro capas')
    c.back.insert(0, ARROW_DEF)
    X, BW = 40, W - 80

    # 1. Presentación
    y = 130
    acc = band(c, 'ui', X, y, BW, 230)
    cw = (BW - 4 * 20) / 3
    card(c, X + 20, y + 64, cw, 148, 'Vistas por rol', ['LoginView · inicio de sesión', 'AgentView · comunicados y ayuda', 'SupervisorView · piso y comunicados',
                                                       'AdminView · usuarios, campañas, equipos'], acc, 'src/views')
    card(c, X + 40 + cw, y + 64, cw, 148, 'Componentes', ['Shell · barra, franja e indicadores', 'HelpReplies · chat de la solicitud',
                                                          'SearchSelect · selector con buscador', 'Toasts · avisos'], acc, 'src/components')
    card(c, X + 60 + 2 * cw, y + 64, cw, 148, 'Datos y sesión', ['api.js · fetch + JWT en sessionStorage', 'useSocket.js · cliente Socket.IO',
                                                                 'router.js · rutas con hash', 'theme.js · tema claro / oscuro'], acc, 'src')
    # 2. Borde
    y = 450
    acc = band(c, 'edge', X, y, BW, 190)
    card(c, X + 20, y + 64, cw, 108, 'Sirve la SPA', ['Archivos estáticos con caché inmutable', 'index.html sin caché'], acc, 'nginx.conf')
    card(c, X + 40 + cw, y + 64, cw, 108, 'Proxy inverso', ['/api → api · /socket.io → gateway', 'Un solo origen: sin CORS abierto'], acc)
    card(c, X + 60 + 2 * cw, y + 64, cw, 108, 'Cabeceras de seguridad', ['CSP estricta, X-Frame-Options DENY', 'nosniff · cuerpo máximo 64 kB'], acc)
    # 3. Aplicación
    y = 730
    acc = band(c, 'app', X, y, BW, 330)
    card(c, X + 20, y + 64, cw, 190, 'api · Express', ['middleware: auth, rateLimit, errors', 'routes: auth, admin, announcements,', '   helpRequests, directory, presence',
                                                      'services: reglas de negocio', 'validación de entradas con zod', 'emite eventos por Redis'], acc, 'apps/api')
    card(c, X + 40 + cw, y + 64, cw, 190, 'gateway · Socket.IO', ['Autentica el handshake con el JWT', 'Salas: usuario, equipo y supervisores',
                                                                 'Presencia de agentes conectados', 'Adaptador Redis entre réplicas'], acc, 'apps/gateway')
    card(c, X + 60 + 2 * cw, y + 64, cw, 190, 'worker · BullMQ', ['Recordatorios de críticos', 'Entrega de notificaciones (3 reintentos)', 'Reconciliador cada 60 s',
                                                                 'Barrido de presencia cada 15 s', 'Resumen diario'], acc, 'apps/worker')
    c.back.append(f'<rect x="{X + 20}" y="{y + 270}" width="{BW - 40}" height="44" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-dasharray="5 4"/>')
    c.front.append(text(X + 38, y + 298, '@floorhub/shared', 14, 700, INK))
    c.front.append(text(X + 200, y + 298, 'config (zod) · db (pool y transacciones) · scope (JWT y alcance) · cache · queues · realtime (EVENTS, salas)',
                        13, 400, INK2))
    # 4. Datos
    y = 1150
    acc = band(c, 'data', X, y, BW, 150)
    hw = (BW - 3 * 20) / 2
    card(c, X + 20, y + 58, hw, 80, 'PostgreSQL 17 · fuente de verdad', ['10 tablas · triggers de inmutabilidad · rol floorhub_app con permisos mínimos'], acc)
    card(c, X + 40 + hw, y + 58, hw, 80, 'Redis 8 · estado efímero', ['Caché · rate limiting · presencia · colas BullMQ · pub/sub de eventos'], acc)

    # Flujo entre capas
    arrow(c, 560, 360, 560, 450, 'HTTPS · REST JSON /api')
    arrow(c, 1040, 450, 1040, 360, 'Eventos en vivo · WebSocket', 'left')
    arrow(c, 560, 640, 560, 730, 'Proxy a api')
    arrow(c, 1040, 730, 1040, 640, 'Proxy a gateway (upgrade)', 'left')
    arrow(c, 320, 1060, 320, 1150, 'SQL parametrizado')
    arrow(c, 1280, 1150, 1280, 1060, 'Pub/sub y colas', 'left')
    c.save('arquitectura-capas.svg')


# (capa, color, controles, dónde)
LAYERS = [
    ('Red e infraestructura', '#3A1D13', ['VPC con subredes privadas; RDS sin acceso público, solo desde el clúster',
                                          'TLS de Let\'s Encrypt con Caddy · secretos en Kubernetes Secret',
                                          'Contenedores sin root, solo lectura y sin capacidades · CI con OIDC (sin llaves)'],
     'deploy/terraform\ndeploy/k8s'),
    ('Borde', '#7C2D12', ['Un solo origen detrás de Nginx: no hay CORS abierto',
                          'CSP estricta, X-Frame-Options DENY, nosniff y Referrer-Policy',
                          'Cuerpo máximo de 64 kB por petición'],
     'deploy/docker/nginx.conf'),
    ('Identidad', '#C2410C', ['bcrypt (10 rondas) y hash ficticio: no revela si el correo existe',
                              'JWT HS256 de 8 h firmado con un secreto de 32 caracteres o más',
                              'Rate limiting en Redis: 10 inicios de sesión por minuto · sesión por ventana'],
     'services/auth.js · shared/scope.js\nmiddleware/rateLimit.js'),
    ('Autorización', '#4F46E5', ['requireRole en cada ruta y alcance por equipo o campaña (team_id = ANY)',
                                 'Usuario activo verificado en cada petición y en el socket',
                                 'Salas de Socket.IO por usuario y equipo · entradas validadas con zod'],
     'middleware/auth.js · validation.js\ngateway/server.js'),
    ('Datos', '#0E7490', ['Consultas parametrizadas ($1, $2…): sin SQL concatenado con datos del usuario',
                          'Rol floorhub_app con privilegio mínimo: confirmaciones solo SELECT e INSERT',
                          'Triggers: confirmaciones y contenido publicado inmutables · RDS cifrada'],
     'db/migrations'),
]


def seguridad():
    W, H = 1600, 1180
    c = Canvas(W, H, 'Capas de seguridad', 'Defensa en profundidad: si una capa falla, la siguiente sigue protegiendo')
    X0, Y0, STEP, BH, INSET = 40, 140, 196, 172, 34
    for i, (name, color, controls, where) in enumerate(LAYERS):
        x = X0 + i * INSET
        y = Y0 + i * STEP
        w = W - 2 * x
        c.back.append(f'<rect x="{x}" y="{y}" width="{w}" height="{BH}" rx="16" fill="#FFFFFF" stroke="{color}" stroke-width="2"/>'
                      f'<rect x="{x}" y="{y}" width="290" height="{BH}" rx="16" fill="{color}"/>'
                      f'<rect x="{x + 270}" y="{y}" width="20" height="{BH}" fill="{color}"/>')
        c.front.append(text(x + 26, y + 46, f'Capa {i + 1}', 13, 700, '#FFFFFF', 'start', 'opacity="0.8" letter-spacing="1.5"'))
        c.front.append(text(x + 26, y + 78, name, 22, 800, '#FFFFFF'))
        parts = where.split('\n')
        for k, part in enumerate(parts):
            c.front.append(text(x + 26, y + BH - 22 - (len(parts) - 1 - k) * 16, part, 11.5, 500, '#FFFFFF', 'start', 'opacity="0.85"'))
        for k, line in enumerate(controls):
            c.front.append(f'<circle cx="{x + 322}" cy="{y + 47 + k * 40}" r="4" fill="{color}"/>')
            c.front.append(text(x + 338, y + 52 + k * 40, line, 15, 500, INK))
        if i < len(LAYERS) - 1:
            c.front.append(f'<path d="M{W / 2 - 9} {y + BH + 6} L{W / 2 + 9} {y + BH + 6} L{W / 2} {y + BH + 20} Z" fill="{MUTED}"/>')
    c.front.append(text(W / 2, H - 22, 'Una petición atraviesa las capas de arriba abajo; cada capa repite el control sin confiar en la anterior.',
                        13, 500, MUTED, 'middle'))
    c.save('capas-seguridad.svg')


if __name__ == '__main__':
    capas()
    seguridad()
