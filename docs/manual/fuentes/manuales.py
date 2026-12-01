"""Genera los manuales de usuario de Alza (agente, supervisor y administrador).

Una sola fuente produce, por rol:
  docs/13-manual-de-usuario-<rol>.md        versión para leer en GitHub
  docs/manual/manual-de-usuario-<rol>.html  versión maquetada (intermedia)
  docs/manual/manual-de-usuario-<rol>.pdf   para imprimir
  docs/manual/manual-de-usuario-<rol>.odt   editable en LibreOffice Writer

Uso, desde la raíz del repositorio:
  python3 docs/manual/fuentes/manuales.py            # Markdown y HTML
  python3 docs/manual/fuentes/manuales.py --export   # además PDF (Chromium) y ODT (LibreOffice)

Las capturas están en docs/manual/capturas. La maquetación usa la fuente Inter.
"""
import base64
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MANUAL = Path(__file__).resolve().parent.parent
DOCS = MANUAL.parent
BRANDING = DOCS / 'branding'
VERSION = 'Versión 2.0 · noviembre de 2026'

ROLES = {
    'agente': ('Agente', 'Lee y confirma comunicados, pide ayuda y conversa con tu supervisor.'),
    'supervisor': ('Supervisor', 'Atiende la cola de ayuda, conversa con tus agentes, publica comunicados y sigue su confirmación.'),
    'administrador': ('Administrador', 'Gestiona usuarios, campañas, equipos y la asignación de supervisores.'),
}

# ---------- Contenido ----------
# Bloques: ('h2', t) ('h3', t) ('p', t) ('ol', [..]) ('ul', [..]) ('table', [cab], [[..]]) ('img', archivo, pie) ('note', t)


def common_intro(role):
    accounts = {
        'agente': [['Agente', 'Santiago Ramírez', '`santiago.ramirez@floorhub.com`', 'Retención'],
                   ['Agente', 'Daniela Ospina', '`daniela.ospina@floorhub.com`', 'Retención'],
                   ['Agente', 'Camilo Rincón', '`camilo.rincon@floorhub.com`', 'Retención'],
                   ['Agente', 'Valentina Muñoz', '`valentina.munoz@floorhub.com`', 'Soporte técnico'],
                   ['Agente', 'Sebastián Cárdenas', '`sebastian.cardenas@floorhub.com`', 'Soporte técnico'],
                   ['Agente', 'Mariana López', '`mariana.lopez@floorhub.com`', 'Soporte técnico'],
                   ['Agente', 'Felipe Arango', '`felipe.arango@floorhub.com`', 'Tarjetas'],
                   ['Agente', 'Natalia Quintero', '`natalia.quintero@floorhub.com`', 'Tarjetas'],
                   ['Agente', 'Juan David Mejía', '`juan.mejia@floorhub.com`', 'Tarjetas']],
        'supervisor': [['Supervisor', 'Laura Valentina Gómez', '`laura.gomez@floorhub.com`', 'Retención'],
                       ['Supervisor', 'Julián Andrés Herrera', '`julian.herrera@floorhub.com`', 'Soporte técnico'],
                       ['Supervisor', 'Paola Andrea Castaño', '`paola.castano@floorhub.com`', 'Tarjetas']],
        'administrador': [['Administrador', 'Andrés Felipe Morales', '`andres.morales@floorhub.com`', '—']],
    }[role]
    blocks = [
        ('h2', '1. Antes de empezar'),
        ('h3', 'Qué necesitas'),
        ('table', ['Elemento', 'Requisito'], [
            ['Navegador', 'Google Chrome, Microsoft Edge, Mozilla Firefox o Safari en una versión actual'],
            ['Conexión', 'Acceso a la red donde está publicada Alza; la conexión en vivo usa WebSocket'],
            ['Pantalla', 'Computador, tableta o celular; se recomienda 1280 × 720 o más'],
            ['Cuenta', 'Un usuario creado por el administrador (no hay registro abierto)'],
        ]),
        ('h3', 'Tipos de usuario'),
        ('table', ['Rol', 'Quién es', 'Qué hace en Alza'], [
            ['Agente', 'Persona que atiende llamadas o chats de clientes', 'Lee y confirma comunicados, pide ayuda y conversa con el supervisor que lo atiende'],
            ['Supervisor', 'Líder de uno o varios equipos', 'Atiende la cola de ayuda, publica comunicados y ve la presencia de su equipo'],
            ['Administrador', 'Responsable de la plataforma', 'Crea y edita usuarios, campañas y equipos, y asigna supervisores'],
        ]),
        ('p', 'Una **campaña** agrupa los equipos que atienden a un mismo cliente. Un agente pertenece a un solo equipo; un supervisor puede supervisar varios.'),
    ]
    if role != 'administrador':
        blocks += [
            ('h3', 'Conceptos básicos'),
            ('table', ['Tipo de comunicado', 'Uso', 'Recordatorios'], [
                ['Informativo', 'Avisos generales: mantenimientos, horarios, noticias', 'No'],
                ['Crítico', 'Cambios que el agente debe aplicar ya: precios, guiones, procesos', 'Cada N minutos a quien no ha confirmado, hasta 5 rondas'],
            ]),
            ('table', ['Tipo de solicitud de ayuda', 'Prioridad', 'Ejemplo'], [
                ['Cliente difícil', '3 · Alta (borde rojo)', 'El cliente exige hablar con un superior'],
                ['Aprobación', '2 · Media (borde ámbar)', 'Autorizar un descuento mayor al permitido'],
                ['Duda de proceso', '1 · Baja (borde terracota)', '¿Se puede ofrecer este plan a un cliente con mora?'],
            ]),
            ('table', ['Estado de una solicitud', 'Significado'], [
                ['Pendiente', 'En la cola, esperando a que un supervisor la tome'],
                ['En atención', 'Un supervisor la tomó; se abre la conversación y se mide el tiempo de espera'],
                ['Resuelta', 'El supervisor la cerró; la conversación queda como historial y se mide el tiempo de atención'],
            ]),
        ]
    blocks += [
        ('h3', 'Cuentas de prueba'),
        ('p', 'En una instalación local, todas usan la contraseña `Demo-FloorHub-2026`.'),
        ('table', ['Rol', 'Nombre', 'Correo', 'Equipo'], accounts),
        ('h2', '2. Acceso al sistema'),
        ('h3', '2.1. Iniciar sesión'),
        ('ol', ['Abre Alza en el navegador: <https://www.AlzaHubBPO.com>.',
                'Escribe tu correo y tu contraseña.',
                'Pulsa **Entrar**. El sistema abre los módulos de tu rol.']),
        ('img', '01-inicio-de-sesion.png', 'Pantalla de inicio de sesión'),
        ('note', 'Tras 10 intentos fallidos en un minuto, el acceso se bloquea temporalmente. La sesión dura un turno (8 horas); al vencer, el sistema vuelve a pedir tus datos.'),
        ('p', 'Cada ventana o pestaña conserva su propia sesión, así que puedes abrir varias con usuarios distintos en el mismo navegador.'),
        ('h3', '2.2. Tema claro u oscuro'),
        ('p', 'Pulsa el botón con el **sol** o la **luna** (en la barra superior, o arriba a la derecha en el inicio de sesión) para cambiar entre el tema claro y el oscuro. El navegador recuerda tu elección; la primera vez se usa el tema de tu sistema operativo. Ambos temas tienen el mismo contenido y colores con buen contraste.'),
        ('img', '02-inicio-de-sesion-oscuro.png', 'Inicio de sesión en tema oscuro'),
        ('h3', '2.3. Cerrar sesión'),
        ('p', 'Pulsa el botón **Salir** (flecha, en el extremo derecho de la barra superior). El token de la ventana se borra de inmediato.'),
        ('h2', '3. Recorrido por la interfaz'),
        ('p', 'Todas las pantallas tienen la misma estructura de tres zonas:'),
        ('table', ['Zona', 'Qué contiene'], [
            ['Barra superior', 'Logo, los **módulos** de tu rol (con contadores en vivo), indicador de conexión, botón de tema, tu nombre y rol, y **Salir**'],
            ['Franja de la página', 'Si el módulo tiene varias páginas, un selector de **subpáginas**; luego el título, una descripción y los **indicadores**: tarjetas con los números clave de la página'],
            ['Contenido', 'Tarjetas con la información y los formularios; en pantallas anchas se reparten en dos columnas'],
        ]),
        ('ul', [
            '**Indicador de conexión:** «● Disponible» significa que estás conectado y recibes los cambios al instante; «Reconectando…» indica que se perdió la conexión. Al recuperarse, la página se actualiza sola.',
            '**Avisos emergentes:** aparecen en la esquina inferior derecha (nuevo comunicado, recordatorio, mensaje nuevo, errores) y se cierran solos.',
            '**Buscadores:** no distinguen tildes («munoz» encuentra «Muñoz»). En los selectores puedes usar ↑ ↓ para moverte, Enter para elegir y Esc para cerrar.',
            '**En el celular:** la barra superior pasa a dos filas (logo y botones arriba, módulos debajo) y el contenido se muestra en una sola columna.',
        ]),
    ]
    return blocks


GUIDES = {
    'agente': [
        ('h2', '4. Guía del agente'),
        ('p', 'Tienes dos módulos en la barra superior: **Comunicados** y **Levantar la mano**.'),
        ('h3', '4.1. Leer y confirmar comunicados'),
        ('p', 'En **Comunicados** ves los avisos dirigidos a ti, en tarjetas. Los indicadores de la franja muestran cuántos críticos te faltan por confirmar, el total y los confirmados. Los críticos sin confirmar tienen borde rojo y un brillo suave; el módulo muestra en rojo cuántos te faltan.'),
        ('ol', ['Lee el comunicado completo.', 'Pulsa **Leí y entendí**.', 'La tarjeta muestra «Confirmado el …» con la fecha y hora, y tu supervisor lo ve al instante.']),
        ('img', '10-agente-comunicados.png', 'Comunicados del agente'),
        ('note', 'Si no confirmas un comunicado crítico recibirás recordatorios, y la tarjeta se resalta. La confirmación no se puede deshacer: queda como registro de auditoría.'),
        ('h3', '4.2. Levantar la mano'),
        ('ol', ['Entra a **Levantar la mano**.', 'En **Nueva solicitud**, elige qué necesitas: cliente difícil, aprobación o duda de proceso.',
                'Escribe un resumen corto (hasta 500 caracteres).', 'Pulsa **Solicitar ayuda**.']),
        ('img', '12-agente-levantar-la-mano.png', 'Formulario para pedir ayuda y, al lado, las solicitudes resueltas'),
        ('p', 'Mientras esperas, la tarjeta **Tu solicitud** muestra «Pendiente» y el tiempo que llevas esperando. El módulo de la barra superior también muestra el estado.'),
        ('img', '11-agente-solicitud-pendiente.png', 'Solicitud pendiente con el tiempo de espera'),
        ('note', 'Solo puedes tener una solicitud activa a la vez.'),
        ('h3', '4.3. Conversar con tu supervisor'),
        ('p', 'Cuando un supervisor toma tu solicitud, la tarjeta cambia a «En atención», muestra su nombre y cuánto esperaste, y se abre la conversación:'),
        ('ol', ['Lee los mensajes del supervisor: aparecen al instante, a la izquierda.', 'Escribe tu respuesta en **Mensaje para …** (hasta 1000 caracteres).',
                'Pulsa **Enviar mensaje**. Tus mensajes aparecen a la derecha, resaltados.']),
        ('img', '13-agente-conversacion.png', 'Conversación con el supervisor mientras la solicitud está en atención'),
        ('p', 'Cuando el supervisor la resuelve, la conversación se cierra y la solicitud pasa a **Resueltas recientemente** (columna derecha), con los tiempos de espera y de atención y los mensajes como historial.'),
        ('h3', '4.4. Usar Alza en el celular'),
        ('p', 'Todas las funciones están disponibles en el celular. Desliza la fila de módulos si no caben todos.'),
        ('img', '14-agente-celular.png', 'Comunicados en un celular', 'narrow'),
    ],
    'supervisor': [
        ('h2', '4. Guía del supervisor'),
        ('p', 'Tienes dos módulos en la barra superior: **Piso** (subpáginas *Cola de ayuda* y *Presencia*) y **Comunicados** (subpáginas *Nuevo comunicado* y *Comunicados publicados*).'),
        ('h3', '4.1. Atender la cola de ayuda'),
        ('p', 'En **Piso › Cola de ayuda**, los indicadores muestran las solicitudes en espera, en atención, resueltas en 24 horas y los agentes conectados. La tarjeta **Solicitudes abiertas** las ordena por prioridad y luego por antigüedad; el borde izquierdo indica la prioridad: rojo alta, ámbar media e índigo baja.'),
        ('ol', ['Pulsa **Tomar** en la solicitud que vas a atender. El agente ve tu nombre al instante.',
                'Lee la consulta del agente, que aparece destacada en la tarjeta.',
                'Escribe en **Mensaje para el agente** y pulsa **Enviar mensaje**. El agente lo ve al instante y puede contestarte; la conversación sigue abierta hasta que resuelvas.',
                'Pulsa **Resolver**. Quedan registrados los tiempos de espera y de atención, y la solicitud pasa a **Resueltas (24 h)**, en la columna derecha.']),
        ('img', '20-supervisor-cola.png', 'Cola de ayuda: una solicitud pendiente y otra en atención con su conversación'),
        ('note', 'Si otro supervisor tomó la solicitud un instante antes, verás un aviso. Cada solicitud tiene un único responsable, y solo ese supervisor puede conversar con el agente mientras está en atención.'),
        ('h3', '4.2. Ver la presencia'),
        ('p', 'En **Piso › Presencia** cada agente de tus equipos aparece en una ficha con sus iniciales y su estado: punto verde y borde verde si está conectado. Puedes buscar por nombre y marcar **Solo conectados**.'),
        ('img', '21-supervisor-presencia.png', 'Presencia del equipo'),
        ('h3', '4.3. Publicar un comunicado'),
        ('ol', ['Entra a **Comunicados › Nuevo comunicado**.', 'Escribe el título y el mensaje. A la derecha, la **Vista previa** muestra cómo lo verá el agente.',
                'En **Dirigido a**, busca la campaña, el equipo o el agente y elígelo.',
                'Elige la prioridad. Si es **Crítico**, indica cada cuántos minutos recordar (de 1 a 240).',
                'Pulsa **Publicar comunicado**.']),
        ('img', '22-supervisor-nuevo-comunicado.png', 'Nuevo comunicado con vista previa'),
        ('note', 'Solo puedes publicar a tus equipos, a agentes de esos equipos o a campañas donde supervises al menos un equipo. Un comunicado publicado no se puede editar: para corregirlo, publica uno nuevo.'),
        ('h3', '4.4. Seguir la confirmación'),
        ('p', 'En **Comunicados › Comunicados publicados** los indicadores muestran el total publicado, los críticos y la confirmación global. Cada fila tiene una barra con el porcentaje de confirmación. Pulsa un comunicado para ver quién confirmó (con la hora) y quién falta (con los recordatorios recibidos). Se actualiza en vivo.'),
        ('img', '23-supervisor-comunicados-publicados.png', 'Detalle de confirmación de un comunicado'),
        ('h3', '4.5. Trabajar con el tema oscuro'),
        ('p', 'En turnos nocturnos o salas con poca luz, el tema oscuro reduce el brillo sin perder contraste. Cámbialo con el botón de la luna en la barra superior.'),
        ('img', '24-supervisor-cola-oscuro.png', 'Cola de ayuda en tema oscuro'),
    ],
    'administrador': [
        ('h2', '4. Guía del administrador'),
        ('p', 'Tienes tres módulos en la barra superior: **Usuarios**, **Campañas** y **Equipos**. Cada uno tiene dos subpáginas: el listado y el formulario para agregar. Los indicadores de cada listado muestran sus totales.'),
        ('h3', '4.1. Usuarios'),
        ('p', 'El **Listado de usuarios** muestra a todas las personas con sus iniciales, correo, rol, equipo y estado. Usa el buscador (nombre, correo o equipo) y el filtro por rol. Los indicadores muestran el total, los activos, los agentes y los supervisores.'),
        ('img', '30-admin-usuarios.png', 'Listado de usuarios'),
        ('p', '**Agregar un usuario**'),
        ('ol', ['Entra a **Usuarios › Agregar usuario** (o pulsa el botón blanco **Agregar usuario** de la franja).',
                'Escribe el nombre completo, el correo y una contraseña inicial de al menos 8 caracteres.',
                'Elige el rol. Si es **Agente**, busca y elige su equipo.', 'Pulsa **Crear usuario**.']),
        ('img', '31-admin-agregar-usuario.png', 'Agregar usuario'),
        ('note', 'Solo los agentes pertenecen directamente a un equipo. Un supervisor se crea sin equipo y luego se asigna desde la página del equipo.'),
        ('p', '**Editar o desactivar un usuario:** pulsa **Editar** en su fila. Puedes cambiar el nombre, el rol, el equipo y la contraseña (déjala vacía para conservarla). Desmarca **Usuario activo** para impedirle iniciar sesión. Los usuarios no se borran, para conservar el historial.'),
        ('img', '32-admin-editar-usuario.png', 'Editar usuario'),
        ('h3', '4.2. Campañas'),
        ('p', 'En **Campañas › Listado de campañas** ves cada campaña con su número de equipos y su estado. Con **Agregar campaña** creas una; con **Editar** la renombras o la desactivas.'),
        ('img', '33-admin-campanas.png', 'Listado de campañas'),
        ('h3', '4.3. Equipos y supervisores'),
        ('p', 'Con **Equipos › Agregar equipo** eliges la campaña y escribes el nombre. Al crearlo se abre su página para asignar supervisores. En la edición puedes renombrarlo, desactivarlo, asignar o quitar supervisores y ver sus agentes.'),
        ('img', '34-admin-equipos.png', 'Listado de equipos'),
        ('img', '35-admin-editar-equipo.png', 'Editar equipo y asignar supervisores'),
        ('note', 'Un equipo sin supervisor aparece con «Sin supervisor» en ámbar y suma en el indicador **Sin supervisor**: sus solicitudes de ayuda no tendrían quién las atienda.'),
        ('h3', '4.4. Tema oscuro'),
        ('p', 'El botón de la luna en la barra superior cambia todo el sistema al tema oscuro; el del sol lo devuelve al claro.'),
        ('img', '36-admin-usuarios-oscuro.png', 'Listado de usuarios en tema oscuro'),
    ],
}

FAQ_COMMON = [
    ['«Correo o contraseña incorrectos»', 'Revisa mayúsculas y espacios. Si sigue, pide al administrador que restablezca tu contraseña o verifique que tu usuario esté activo.'],
    ['No puedo entrar tras varios intentos', 'Superaste 10 intentos en un minuto. Espera un minuto.'],
    ['Aparece «Reconectando…»', 'Se perdió la conexión en vivo. Revisa tu red; al reconectar, la página se actualiza sola.'],
    ['La pantalla se ve muy brillante u oscura', 'Cambia de tema con el botón del sol o la luna.'],
]
FAQ = {
    'agente': [['No puedo pedir ayuda', 'Ya tienes una solicitud activa. Espera a que se resuelva.'],
               ['No puedo escribir en la conversación', 'Solo se puede escribir mientras la solicitud está «En atención». Si ya se resolvió, levanta la mano de nuevo.']],
    'supervisor': [['Aviso al pulsar **Tomar**', 'Otro supervisor la tomó un instante antes. Sigue con la siguiente de la cola.'],
                   ['No puedo escribirle al agente', 'Solo quien tomó la solicitud conversa con el agente, y solo mientras está «En atención».'],
                   ['No encuentro un equipo al publicar', 'Solo aparecen tus equipos. Pide al administrador que te asigne como supervisor.'],
                   ['Quiero corregir un comunicado', 'Los comunicados publicados no se editan. Publica uno nuevo.']],
    'administrador': [['Un agente no aparece en el equipo', 'Edita el usuario y elige el equipo correcto.'],
                      ['No puedo asignar a alguien como supervisor', 'Solo aparecen usuarios activos con rol Supervisor. Revisa su rol en **Editar usuario**.']],
}


def blocks_for(role):
    return common_intro(role) + GUIDES[role] + [
        ('h2', '5. Preguntas frecuentes y solución de problemas'),
        ('table', ['Situación', 'Qué hacer'], FAQ_COMMON + FAQ[role]),
    ]


TOC = ['1. Antes de empezar', '2. Acceso al sistema', '3. Recorrido por la interfaz', None, '5. Preguntas frecuentes y solución de problemas']


def anchor(t):
    t = t.lower()
    t = re.sub(r'[^\w\s-]', '', t)
    return t.strip().replace(' ', '-')


# ---------- Markdown ----------

def to_md(role):
    name, summary = ROLES[role]
    others = ', '.join(f'[{r}](13-manual-de-usuario-{r}.md)' for r in ROLES)
    toc = [t if t else f'4. Guía del {role}' for t in TOC]
    out = [f'# Manual de Usuario — {name} — Alza', '', '*Comunicados y ayuda en vivo para el piso de operaciones*', '',
           f'Esta guía cubre solo el rol de **{role}**: {summary[0].lower() + summary[1:]} Hay un manual por rol: {others}.', '',
           f'La versión maquetada para imprimir está en [manual/manual-de-usuario-{role}.pdf](manual/manual-de-usuario-{role}.pdf) y la editable en [ODT](manual/manual-de-usuario-{role}.odt).', '',
           '## Tabla de contenido', '']
    out += [f'{i + 1}. [{t[3:]}](#{anchor(t)})' for i, t in enumerate(toc)]
    out += ['', '---', '']
    for b in blocks_for(role):
        kind = b[0]
        if kind == 'h2':
            out += [f'## {b[1]}', '']
        elif kind == 'h3':
            out += [f'### {b[1]}', '']
        elif kind == 'p':
            out += [b[1], '']
        elif kind == 'ol':
            out += [f'{i + 1}. {x}' for i, x in enumerate(b[1])] + ['']
        elif kind == 'ul':
            out += [f'- {x}' for x in b[1]] + ['']
        elif kind == 'table':
            out += ['| ' + ' | '.join(b[1]) + ' |', '|' + '---|' * len(b[1])]
            out += ['| ' + ' | '.join(r) + ' |' for r in b[2]] + ['']
        elif kind == 'img':
            out += [f'![{b[2]}](manual/capturas/{b[1]})', '']
        elif kind == 'note':
            out += [f'> {b[1]}', '']
    out += ['Los términos del dominio están en el [glosario](15-glosario-tecnico.md).', '']
    (DOCS / f'13-manual-de-usuario-{role}.md').write_text('\n'.join(out), encoding='utf-8')


# ---------- HTML maquetado ----------

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'&lt;(https?://[^&]+)&gt;', r'<a href="\1">\1</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<!\w)\*(.+?)\*(?!\w)', r'<i>\1</i>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    return t


CSS = """
@page { size: A4; margin: 18mm 17mm 18mm; }
@page :first { margin: 0; }
* { box-sizing: border-box; }
body { font-family: Inter, 'Segoe UI', sans-serif; color: #1f1712; font-size: 10.5pt; line-height: 1.55; margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.cover { height: 297mm; padding: 26mm 22mm; color: #fff; display: flex; flex-direction: column; justify-content: space-between; page-break-after: always; position: relative; overflow: hidden;
  background: radial-gradient(160mm 100mm at 100% 0%, rgba(251,191,36,.24), transparent 60%), radial-gradient(140mm 100mm at 0% 100%, rgba(234,88,12,.4), transparent 60%), linear-gradient(150deg, #24140f 0%, #3a1d13 55%, #4a2416 100%); }
.cover img { height: 15mm; align-self: flex-start; }
.cover .kicker { color: #fdba74; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; font-size: 10pt; margin: 0 0 4mm; }
.cover h1 { font-size: 40pt; line-height: 1.05; letter-spacing: -.03em; margin: 0 0 6mm; color: #fff; border: 0; }
.cover p { color: rgba(255,232,214,.82); font-size: 13pt; max-width: 130mm; margin: 0; }
.cover .meta { font-size: 9pt; color: rgba(255,232,214,.7); letter-spacing: .08em; text-transform: uppercase; font-weight: 600; }
.toc { page-break-after: always; }
.toc h2 { margin-top: 0; }
.toc ol { padding-left: 6mm; font-size: 12pt; line-height: 2; }
h2 { font-size: 18pt; letter-spacing: -.02em; color: #3a1d13; margin: 10mm 0 4mm; padding-bottom: 2.5mm; border-bottom: 2px solid #e8dfd6; page-break-after: avoid; }
h2.chapter { page-break-before: always; margin-top: 0; }
h3 { font-size: 12.5pt; color: #7c2d12; margin: 7mm 0 2.5mm; page-break-after: avoid; }
p { margin: 0 0 3mm; }
ol, ul { margin: 0 0 4mm; padding-left: 6mm; }
li { margin-bottom: 1.5mm; }
table { width: 100%; border-collapse: collapse; margin: 0 0 5mm; font-size: 9.5pt; page-break-inside: avoid; }
th { background: #fdf0e7; color: #7c2d12; text-align: left; padding: 2.2mm 3mm; font-weight: 700; border-bottom: 1px solid #f6cdb2; }
td { padding: 2mm 3mm; border-bottom: 1px solid #e8dfd6; vertical-align: top; }
code { font-family: 'JetBrains Mono', monospace; font-size: 8.8pt; background: #f6f3ef; padding: .3mm 1.2mm; border-radius: 1mm; }
figure { margin: 2mm 0 6mm; page-break-inside: avoid; }
figure img { width: 100%; border: 1px solid #e8dfd6; border-radius: 2.5mm; display: block; }
figure.narrow img { width: 62mm; margin: 0 auto; }
figcaption { font-size: 8.5pt; color: #6e5f54; margin-top: 1.5mm; text-align: center; }
.note { border-left: 1.2mm solid #c2410c; background: #fdf0e7; padding: 3mm 4mm; border-radius: 0 2mm 2mm 0; margin: 0 0 5mm; font-size: 9.8pt; page-break-inside: avoid; }
a { color: #a3360c; }
"""


def to_html(role, embed=False):
    name, summary = ROLES[role]

    def src(path):
        if not embed:
            return path
        p = (MANUAL / path).resolve()
        mime = 'image/svg+xml' if p.suffix == '.svg' else 'image/png'
        return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()

    toc = [t if t else f'4. Guía del {role}' for t in TOC]
    parts = [f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Manual de usuario · {name} · Alza</title><style>{CSS}</style></head><body>']
    if not embed:
        parts.append(f'<section class="cover"><img src="{src("../branding/logo-horizontal-oscuro.svg")}" alt="Alza"><div><p class="kicker">Manual de usuario</p>'
                     f'<h1>{name}</h1><p>{html.escape(summary)}</p></div><div class="meta">{VERSION}</div></section>')
    else:
        parts.append(f'<p><img src="{src("../branding/logo-horizontal-claro.png")}" alt="Alza" width="220"></p><h1>Manual de usuario · {name}</h1><p>{html.escape(summary)}</p><p><i>{VERSION}</i></p>')
    parts.append('<section class="toc"><h2>Contenido</h2><ol>' + ''.join(f'<li>{html.escape(t[3:])}</li>' for t in toc) + '</ol></section>')
    first = True
    for b in blocks_for(role):
        kind = b[0]
        if kind == 'h2':
            parts.append(f'<h2 class="{"" if first else "chapter"}">{inline(b[1])}</h2>')
            first = False
        elif kind == 'h3':
            parts.append(f'<h3>{inline(b[1])}</h3>')
        elif kind == 'p':
            parts.append(f'<p>{inline(b[1])}</p>')
        elif kind in ('ol', 'ul'):
            parts.append(f'<{kind}>' + ''.join(f'<li>{inline(x)}</li>' for x in b[1]) + f'</{kind}>')
        elif kind == 'table':
            parts.append('<table><thead><tr>' + ''.join(f'<th>{inline(h)}</th>' for h in b[1]) + '</tr></thead><tbody>'
                         + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in b[2]) + '</tbody></table>')
        elif kind == 'img':
            cls = b[3] if len(b) > 3 else ''
            width = ' width="240"' if embed and cls else (' width="640"' if embed else '')
            parts.append(f'<figure class="{cls}"><img src="{src("capturas/" + b[1])}" alt="{html.escape(b[2])}"{width}><figcaption>{html.escape(b[2])}</figcaption></figure>')
        elif kind == 'note':
            parts.append(f'<div class="note">{inline(b[1])}</div>')
    parts.append('</body></html>')
    return '\n'.join(parts)


def export(role):
    base = f'manual-de-usuario-{role}'
    page = MANUAL / f'{base}.html'
    page.write_text(to_html(role), encoding='utf-8')
    chromium = shutil.which('chromium') or shutil.which('google-chrome') or shutil.which('chromium-browser')
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([chromium, '--headless=new', '--no-sandbox', f'--user-data-dir={tmp}/chr', '--no-pdf-header-footer',
                        f'--print-to-pdf={MANUAL / (base + ".pdf")}', str(page)], check=True, capture_output=True)
        odt_src = Path(tmp) / f'{base}.html'
        odt_src.write_text(to_html(role, embed=True), encoding='utf-8')
        subprocess.run(['soffice', '--headless', f'-env:UserInstallation=file://{tmp}/lo', '--infilter=HTML (StarWriter)',
                        '--convert-to', 'odt:writer8', '--outdir', str(MANUAL), str(odt_src)], check=True, capture_output=True)
    page.unlink()


if __name__ == '__main__':
    for r in ROLES:
        to_md(r)
        if '--export' in sys.argv:
            export(r)
        else:
            (MANUAL / f'manual-de-usuario-{r}.html').write_text(to_html(r), encoding='utf-8')
