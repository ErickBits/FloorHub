"""Genera docs/requerimientos/Matriz_de_requerimientos_Alza.xlsx.

Uso (desde la raíz del repositorio):
    uv run --with openpyxl python docs/requerimientos/fuentes/matriz.py

Los datos salen de docs/01 (RF, RNF), docs/07 (RN y pruebas), docs/10 (CU) y docs/19 (HU).
Si cambia un requisito, edítalo aquí y vuelve a generar el archivo.
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(__file__).resolve().parents[1] / 'Matriz_de_requerimientos_Alza.xlsx'

VERSION = '2.1'
FECHA = '01/12/2026'
AUTOR = 'Erick Santiago Tamayo Garcia'

# ─── Estilo ──────────────────────────────────────────────────────────────────
FONT = 'Arial'
BRAND, DEEP, SOFT, LINE, INK2 = 'C2410C', '3A1D13', 'FDF0E7', 'E3D8CD', '5A4A3F'
BAND = 'FAF8F5'
thin = Side(style='thin', color=LINE)
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
CENTER = Alignment(horizontal='center', vertical='top', wrap_text=True)


def font(size=10, bold=False, color='1F1712', italic=False):
    return Font(name=FONT, size=size, bold=bold, color=color, italic=italic)


def fill(hex_):
    return PatternFill('solid', start_color=hex_, end_color=hex_)


def title(ws, text, subtitle, width):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=width)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=width)
    ws['A1'] = text
    ws['A1'].font = font(15, True, 'FFFFFF')
    ws['A1'].fill = fill(DEEP)
    ws['A1'].alignment = Alignment(vertical='center', indent=1)
    ws['A2'] = subtitle
    ws['A2'].font = font(9, False, INK2, italic=True)
    ws['A2'].alignment = Alignment(vertical='center', indent=1, wrap_text=True)
    ws.row_dimensions[1].height = 30
    ws.row_dimensions[2].height = 30


def table(ws, row, headers, rows, widths, center_cols=(), group=None):
    """Escribe una tabla con encabezado, bandas, bordes, filtro y congelado. Devuelve la última fila."""
    if group:  # fila de grupos sobre el encabezado: [(texto, col_inicio, col_fin)]
        for text, c1, c2 in group:
            ws.merge_cells(start_row=row, start_column=c1, end_row=row, end_column=c2)
            cell = ws.cell(row=row, column=c1, value=text)
            cell.font = font(9, True, BRAND)
            cell.fill = fill(SOFT)
            cell.alignment = Alignment(horizontal='center', vertical='center')
            for c in range(c1, c2 + 1):
                ws.cell(row=row, column=c).border = BORDER
        row += 1
    for c, h in enumerate(headers, 1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.font = font(10, True, 'FFFFFF')
        cell.fill = fill(BRAND)
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = BORDER
    ws.row_dimensions[row].height = 32
    header_row = row
    for i, values in enumerate(rows):
        r = row + 1 + i
        for c, v in enumerate(values, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.font = font()
            cell.alignment = CENTER if c in center_cols else WRAP
            cell.border = BORDER
            if i % 2:
                cell.fill = fill(BAND)
    for c, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(c)].width = w
    last = row + len(rows)
    ws.auto_filter.ref = f'A{header_row}:{get_column_letter(len(headers))}{last}'
    ws.freeze_panes = ws.cell(row=header_row + 1, column=2)
    return header_row, last


def landscape(ws):
    ws.page_setup.orientation = 'landscape'
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.oddFooter.center.text = 'Alza · Matriz de requerimientos · Página &P de &N'
    ws.oddFooter.center.font = FONT


def dropdown(ws, options, ref):
    dv = DataValidation(type='list', formula1='"' + ','.join(options) + '"', allow_blank=True)
    dv.error = 'Elige un valor de la lista'
    dv.errorTitle = 'Valor no válido'
    ws.add_data_validation(dv)
    dv.add(ref)


def color_values(ws, ref, mapping):
    for value, (bg, fg) in mapping.items():
        ws.conditional_formatting.add(
            ref, CellIsRule(operator='equal', formula=[f'"{value}"'], fill=fill(bg), font=Font(name=FONT, color=fg, bold=True)))


PRIORITY_COLORS = {'Alta': ('FDE7EC', 'B4123A'), 'Media': ('FEF3C7', '92400E'), 'Baja': ('E0F2FE', '075985'),
                   'Must': ('FDE7EC', 'B4123A'), 'Should': ('FEF3C7', '92400E'), 'Could': ('E0F2FE', '075985')}
STATUS_COLORS = {'Verificado': ('DCFCE7', '166534'), 'Hecha': ('DCFCE7', '166534'), 'Aprobado': ('DCFCE7', '166534'),
                 'Cumple': ('DCFCE7', '166534'), 'Implementado': ('E0E7FF', '3730A3'), 'En progreso': ('FEF3C7', '92400E'),
                 'Pendiente': ('F3F4F6', '374151'), 'Fallido': ('FDE7EC', 'B4123A'), 'No cumple': ('FDE7EC', 'B4123A')}

# ─── Datos ───────────────────────────────────────────────────────────────────
# (código, módulo, subproceso, nombre, descripción, actor, prioridad, complejidad, horas,
#  HU, CU, RN, RI, criterio de aceptación, endpoint/evento, componente, verificación, pruebas)
RF = [
    ('RF-01', 'M1. Acceso', 'P1. Autenticación', 'Iniciar sesión',
     'Autenticar con correo y contraseña y abrir las páginas del rol del usuario.', 'Todos', 'Alta', 'Media', 8,
     'HU-01', 'CU-01', 'RN-04', 'RI-01',
     'Con credenciales válidas entrega un JWT de 8 h y la vista del rol; con cualquier credencial inválida responde el mismo 401; más de 10 intentos por minuto dan 429.',
     'POST /api/auth/login · GET /api/auth/me', 'services/auth.js · shared/scope.js', 'Prueba automática', 'PA-01, PA-02, PA-03, PA-04'),
    ('RF-02', 'M1. Acceso', 'P1. Autenticación', 'Cerrar sesión',
     'Terminar la sesión de la ventana actual y volver al inicio de sesión.', 'Todos', 'Alta', 'Baja', 2,
     'HU-02', 'CU-02', '—', 'RI-02',
     'Al pulsar «Salir» se borra el token de la ventana, se cierra el WebSocket y se muestra el inicio de sesión.',
     '— (cliente)', 'apps/web: App.jsx · Shell.jsx · useSocket.js', 'Verificación manual', '—'),
    ('RF-03', 'M1. Acceso', 'P1. Autenticación', 'Sesión por ventana',
     'Mantener una sesión independiente en cada ventana o pestaña del navegador.', 'Todos', 'Baja', 'Baja', 2,
     'HU-01', 'CU-01', '—', 'RI-02',
     'Dos pestañas pueden tener sesiones de usuarios distintos sin interferir (token en sessionStorage).',
     '— (cliente)', 'apps/web: session (sessionStorage)', 'Verificación manual', '—'),
    ('RF-04', 'M2. Administración', 'P2. Usuarios', 'Crear usuarios',
     'Registrar nombre, correo único, contraseña, rol y, si es agente, su equipo.', 'Administrador', 'Alta', 'Media', 6,
     'HU-03', 'CU-15', 'RN-01, RN-02, RN-03', 'RI-03',
     'Crea el usuario con hash bcrypt; correo repetido da 409; rol y equipo incoherentes dan 422; la respuesta nunca incluye password_hash.',
     'POST /api/admin/users', 'services/users.js', 'Prueba automática', 'PA-07, PD-05'),
    ('RF-05', 'M2. Administración', 'P2. Usuarios', 'Editar usuarios',
     'Modificar nombre, rol, equipo y contraseña de un usuario existente.', 'Administrador', 'Alta', 'Media', 5,
     'HU-04', 'CU-15', 'RN-03', 'RI-03',
     'Guarda solo los campos enviados; contraseña vacía no se cambia; edición vacía da 400 y usuario inexistente 404.',
     'PATCH /api/admin/users/:id', 'services/users.js', 'Prueba automática', 'PD-02, PD-05'),
    ('RF-06', 'M2. Administración', 'P2. Usuarios', 'Activar o desactivar usuarios',
     'Impedir o restablecer el acceso sin borrar el historial.', 'Administrador', 'Alta', 'Baja', 3,
     'HU-05', 'CU-16', 'RN-04', 'RI-04',
     'Al desactivar, el token deja de funcionar de inmediato y el WebSocket se cierra; el historial se conserva.',
     'PATCH /api/admin/users/:id', 'services/users.js · shared/cache.js', 'Prueba automática', 'PA-06'),
    ('RF-07', 'M2. Administración', 'P2. Usuarios', 'Buscar usuarios',
     'Filtrar el listado por nombre, correo, equipo y rol.', 'Administrador', 'Media', 'Baja', 3,
     'HU-06', 'CU-15', '—', 'RI-03',
     'La búsqueda ignora tildes y mayúsculas; el filtro por rol muestra solo ese rol.',
     'GET /api/admin/users', 'apps/web: AdminView.jsx', 'Verificación manual', '—'),
    ('RF-08', 'M2. Administración', 'P3. Estructura', 'Gestionar campañas',
     'Crear, renombrar, activar y desactivar campañas.', 'Administrador', 'Alta', 'Baja', 4,
     'HU-07', 'CU-17', '—', 'RI-05',
     'Crea (201), lista y edita campañas; se desactivan en lugar de borrarse; solo el administrador accede (403 para otros roles).',
     'GET/POST /api/admin/campaigns · PATCH /:id', 'services/campaigns.js', 'Prueba automática', 'PA-05, PD-01, PD-02'),
    ('RF-09', 'M2. Administración', 'P3. Estructura', 'Gestionar equipos',
     'Crear equipos dentro de una campaña, renombrarlos, activarlos y desactivarlos.', 'Administrador', 'Alta', 'Media', 5,
     'HU-08', 'CU-18', 'RN-05', 'RI-06',
     'Crea equipos (201) con nombre único dentro de la campaña y los lista con sus supervisores.',
     'GET/POST /api/admin/teams · PATCH /:id', 'services/teams.js', 'Prueba automática', 'PD-03'),
    ('RF-10', 'M2. Administración', 'P3. Estructura', 'Asignar supervisores',
     'Asignar uno o varios supervisores a un equipo y retirarlos.', 'Administrador', 'Alta', 'Media', 6,
     'HU-09', 'CU-19', 'RN-06', 'RI-07',
     'El alcance del supervisor cambia de inmediato (/me lo refleja); asignar a alguien que no es supervisor da 404.',
     'PUT /api/admin/teams/:id/supervisors', 'services/teams.js · gateway', 'Prueba automática', 'PD-04'),
    ('RF-11', 'M3. Comunicados', 'P4. Publicación', 'Publicar comunicados',
     'Crear comunicados informativos o críticos dirigidos a una campaña, un equipo o un agente.', 'Supervisor', 'Alta', 'Alta', 12,
     'HU-10', 'CU-07', 'RN-08, RN-09, RN-10, RN-11', 'RI-08',
     'Guarda comunicado, destinos y audiencia en una transacción; crítico sin intervalo da 400; audiencia vacía da 422; el contenido publicado es inmutable.',
     'POST /api/announcements', 'services/announcements.js', 'Prueba automática', 'PC-02, PC-06, PC-11'),
    ('RF-12', 'M3. Comunicados', 'P4. Publicación', 'Restringir destinatarios',
     'Permitir publicar solo dentro de los equipos que supervisa.', 'Sistema', 'Alta', 'Media', 4,
     'HU-11', 'CU-07', 'RN-07', 'RI-08',
     'Un destino fuera del alcance da 403 y no se crea nada; el directorio solo ofrece campañas, equipos y agentes propios.',
     'POST /api/announcements · GET /api/directory', 'services/announcements.js · shared/scope.js', 'Prueba automática', 'PC-02, PC-04, PD-06'),
    ('RF-13', 'M3. Comunicados', 'P4. Publicación', 'Entrega en tiempo real',
     'Mostrar el comunicado a los destinatarios conectados sin recargar la página.', 'Sistema', 'Alta', 'Alta', 10,
     'HU-12', 'CU-03', '—', 'RI-09',
     'El evento llega a clientes de cualquier réplica del gateway y nunca a otros equipos; la bandeja se actualiza al instante.',
     'Evento announcement:new', 'gateway/server.js · Redis Pub/Sub', 'Prueba automática', 'PG-01, PG-02, PG-03, PC-07'),
    ('RF-14', 'M3. Comunicados', 'P5. Confirmación', 'Confirmar lectura',
     'Registrar «Leí y entendí» con fecha y hora, sin posibilidad de modificarlo.', 'Agente', 'Alta', 'Media', 6,
     'HU-13', 'CU-04', 'RN-12', 'RI-10',
     'Confirmar dos veces conserva la fecha original; un no destinatario recibe 404; nadie puede editar ni borrar confirmaciones.',
     'POST /api/announcements/:id/ack', 'services/announcements.js · triggers PostgreSQL', 'Prueba automática', 'PC-03, PC-05, PC-09, PC-10'),
    ('RF-15', 'M3. Comunicados', 'P5. Confirmación', 'Seguimiento de confirmación',
     'Mostrar el porcentaje de confirmación, quién confirmó y quién falta.', 'Supervisor', 'Alta', 'Media', 6,
     'HU-14', 'CU-08', '—', 'RI-11',
     'Porcentaje = round(confirmados / destinatarios visibles × 100), con listas de confirmados y pendientes.',
     'GET /api/announcements/:id/status', 'services/announcements.js', 'Prueba automática', 'PC-01'),
    ('RF-16', 'M3. Comunicados', 'P5. Confirmación', 'Recordatorios automáticos',
     'Reenviar los comunicados críticos a quien no ha confirmado, cada N minutos y hasta 5 rondas.', 'Sistema', 'Alta', 'Alta', 14,
     'HU-15', 'CU-13', 'RN-13', 'RI-12',
     'Solo notifica a pendientes; un trabajo repetido no notifica dos veces; se detiene a las 5 rondas o si todos confirmaron; el reconciliador recupera trabajos perdidos.',
     'Evento announcement:reminder', 'worker/jobs.js · BullMQ', 'Prueba automática', 'PW-01, PW-02, PW-03, PW-04, PW-05'),
    ('RF-17', 'M4. Cola de ayuda', 'P6. Solicitudes', 'Levantar la mano',
     'Crear una solicitud de ayuda con tipo y resumen; máximo una activa por agente.', 'Agente', 'Alta', 'Media', 6,
     'HU-16', 'CU-05', 'RN-15', 'RI-13',
     'Una segunda solicitud activa da 409; más de 10 por minuto da 429; entradas inválidas dan 400; el texto se guarda tal cual.',
     'POST /api/help-requests', 'services/helpRequests.js', 'Prueba automática', 'PH-05, PH-08, PH-09, PH-10'),
    ('RF-18', 'M4. Cola de ayuda', 'P6. Solicitudes', 'Prioridad automática',
     'Asignar la prioridad según el tipo: cliente difícil 3, aprobación 2, duda de proceso 1.', 'Sistema', 'Alta', 'Baja', 2,
     'HU-16', 'CU-05', 'RN-14', 'RI-13',
     'El servidor ignora la prioridad que envíe el cliente y aplica la del tipo.',
     'POST /api/help-requests', 'services/helpRequests.js (PRIORITY_BY_TYPE)', 'Prueba automática', 'PH-04'),
    ('RF-19', 'M4. Cola de ayuda', 'P7. Atención', 'Cola de ayuda',
     'Listar las solicitudes de los equipos del supervisor por prioridad y antigüedad.', 'Supervisor', 'Alta', 'Media', 6,
     'HU-17', 'CU-10', 'RN-16', 'RI-14',
     'Ordena por estado, prioridad descendente y antigüedad; no muestra solicitudes de otros equipos.',
     'GET /api/help-requests', 'services/helpRequests.js (QUEUE_ORDER)', 'Prueba automática', 'PH-03, PH-06'),
    ('RF-20', 'M4. Cola de ayuda', 'P7. Atención', 'Tomar solicitud',
     'Asignar la solicitud a un único supervisor; si otro la tomó antes, avisar.', 'Supervisor', 'Alta', 'Alta', 8,
     'HU-18', 'CU-11', 'RN-17', 'RI-15',
     'De 10 peticiones simultáneas, 1 recibe 200 y 9 reciben 409; un supervisor de otro equipo recibe 404.',
     'POST /api/help-requests/:id/claim', 'services/helpRequests.js (claimRequest)', 'Prueba automática', 'PH-01, PH-06'),
    ('RF-21', 'M4. Cola de ayuda', 'P7. Atención', 'Resolver solicitud',
     'Cerrar la solicitud y calcular los tiempos de espera y de atención.', 'Supervisor', 'Alta', 'Media', 4,
     'HU-19', 'CU-12', 'RN-18', 'RI-15',
     'Recorre pendiente → en atención → resuelta y registra wait_seconds y resolution_seconds; otro supervisor recibe 409.',
     'POST /api/help-requests/:id/resolve', 'services/helpRequests.js (resolveRequest)', 'Prueba automática', 'PH-02, PH-07'),
    ('RF-22', 'M4. Cola de ayuda', 'P7. Atención', 'Seguimiento del agente',
     'Notificar en vivo al agente cuando su solicitud se toma o se resuelve.', 'Sistema', 'Media', 'Media', 4,
     'HU-20', 'CU-06', '—', 'RI-09',
     'Los eventos llegan solo a la sala del agente dueño de la solicitud.',
     'Eventos help:claimed · help:resolved', 'gateway (sala user:{id})', 'Prueba automática', 'PG-03'),
    ('RF-23', 'M4. Cola de ayuda', 'P7. Atención', 'Historial reciente',
     'Mostrar las solicitudes resueltas de las últimas 24 horas.', 'Agente, Supervisor', 'Baja', 'Baja', 2,
     'HU-17, HU-20', 'CU-06, CU-10', 'RN-19', 'RI-14',
     'Las secciones de resueltas solo muestran las de las últimas 24 horas.',
     'GET /api/help-requests', 'services/helpRequests.js · apps/web', 'Verificación manual', '—'),
    ('RF-24', 'M5. Supervisión e interfaz', 'P8. Presencia', 'Presencia',
     'Mostrar qué agentes de los equipos del supervisor están conectados.', 'Supervisor', 'Media', 'Alta', 10,
     'HU-22', 'CU-09', 'RN-20', 'RI-16',
     'Informa conexión y desconexión; con varias pestañas sigue conectado hasta cerrar la última; sin heartbeat en 45 s pasa a desconectado.',
     'GET /api/presence · evento presence:changed', 'services/presence.js · gateway · worker (sweepPresence)', 'Prueba automática', 'PD-07, PG-04, PG-05, PW-06'),
    ('RF-25', 'M5. Supervisión e interfaz', 'P9. Interfaz', 'Selectores con buscador',
     'Permitir escribir para filtrar campañas, equipos, supervisores y destinatarios.', 'Todos', 'Media', 'Media', 6,
     'HU-23', 'CU-07, CU-15, CU-18', '—', 'RI-17',
     'Filtran sin distinguir tildes, se navegan con teclado y rechazan valores que no están en la lista.',
     'GET /api/directory · /api/admin/*', 'apps/web: SearchSelect.jsx', 'Verificación manual', '—'),
    ('RF-26', 'M4. Cola de ayuda', 'P10. Conversación', 'Conversación de la solicitud',
     'Permitir que el agente y el supervisor que tomó la solicitud intercambien mensajes en vivo mientras está «En atención»; al resolverla, la conversación queda como historial.',
     'Agente, Supervisor', 'Media', 'Media', 8,
     'HU-21', 'CU-20', 'RN-21', 'RI-18',
     'Los mensajes se guardan en orden y llegan en vivo; tras resolver, escribir da 409; nadie ajeno puede escribir.',
     'POST /api/help-requests/:id/replies · evento help:replied', 'services/helpRequests.js (replyToRequest) · HelpReplies.jsx', 'Prueba automática', 'PH-11'),
]

# (código, descripción, característica, subcaracterística, criterio, verificación, evidencia)
RNF = [
    ('RNF-01', 'Las contraseñas nunca se guardan en texto plano.', 'Seguridad', 'Confidencialidad', 'Hash bcrypt con 10 rondas; la API nunca devuelve password_hash.', 'Prueba automática', 'PA-01, PD-05'),
    ('RNF-02', 'El acceso caduca al terminar el turno.', 'Seguridad', 'Autenticidad', 'JWT HS256 de 8 h; un usuario desactivado pierde el acceso de inmediato.', 'Prueba automática', 'PA-04, PA-06'),
    ('RNF-03', 'Protección contra fuerza bruta y abuso.', 'Seguridad', 'Resistencia', 'Máx. 10 logins por minuto (IP y correo) y 10 solicitudes de ayuda por minuto; responde 429.', 'Prueba automática', 'PA-03, PH-09'),
    ('RNF-04', 'Cada persona solo ve y hace lo que su rol permite.', 'Seguridad', 'Confidencialidad', 'Control por rol en cada petición REST y en las salas de WebSocket.', 'Prueba automática', 'PA-05, PH-06, PC-05, PG-03'),
    ('RNF-05', 'Cabeceras de protección en el navegador.', 'Seguridad', 'Integridad', 'CSP, X-Frame-Options DENY y X-Content-Type-Options nosniff.', 'Inspección', 'Configuración de Nginx y helmet'),
    ('RNF-06', 'Privilegios mínimos en la base de datos.', 'Seguridad', 'Integridad', 'La aplicación usa floorhub_app; las migraciones usan el rol dueño.', 'Prueba automática', 'PC-09'),
    ('RNF-07', 'Las confirmaciones son prueba de auditoría.', 'Seguridad', 'No repudio', 'Tabla de solo inserción con triggers; contenido publicado inmutable.', 'Prueba automática', 'PC-09, PC-10, PC-11'),
    ('RNF-08', 'No se pierde historial.', 'Fiabilidad', 'Recuperabilidad', 'ON DELETE RESTRICT; los usuarios se desactivan.', 'Inspección', 'db/migrations/001_initial_schema.sql'),
    ('RNF-09', 'Una solicitud no puede quedar con dos responsables.', 'Adecuación funcional', 'Corrección', 'UPDATE condicional atómico; de 10 peticiones simultáneas, 1 gana y 9 reciben 409.', 'Prueba automática', 'PH-01'),
    ('RNF-10', 'Los cambios se ven sin recargar la página.', 'Eficiencia de desempeño', 'Comportamiento temporal', 'Eventos por WebSocket distribuidos con Redis Pub/Sub.', 'Prueba automática', 'PG-02'),
    ('RNF-11', 'El servicio soporta la caída de una réplica.', 'Fiabilidad', 'Disponibilidad', 'API y gateway con mín. 2 réplicas y HPA hasta 3 al 70 % de CPU.', 'Inspección', 'deploy/k8s (Deployment y HPA)'),
    ('RNF-12', 'Un reinicio de Redis no pierde recordatorios.', 'Fiabilidad', 'Tolerancia a fallos', 'Reconciliador cada 60 s desde PostgreSQL; el cliente recarga al reconectar.', 'Prueba automática', 'PW-05'),
    ('RNF-13', 'Crecer agregando réplicas.', 'Eficiencia de desempeño', 'Capacidad', 'Servicios sin estado; Redis coordina las réplicas del gateway.', 'Prueba automática', 'PG-02'),
    ('RNF-14', 'Uso cómodo durante turnos largos.', 'Usabilidad', 'Estética de la interfaz', 'Tema claro y oscuro con contraste WCAG AA (≥ 4,5:1), módulos en la barra superior con indicadores en vivo, textos en español.', 'Verificación manual', 'Doc. 14 · HU-24'),
    ('RNF-15', 'Encontrar registros entre cientos.', 'Usabilidad', 'Operabilidad', 'Buscadores sin distinción de tildes en listados y selectores.', 'Verificación manual', 'Doc. 14 · HU-06, HU-23'),
    ('RNF-16', 'Uso con teclado y lectores de pantalla.', 'Usabilidad', 'Accesibilidad', 'Selectores navegables con teclado, roles ARIA, foco visible, estados con texto y animaciones que respetan «reducir movimiento».', 'Verificación manual', 'Doc. 14 · HU-23, HU-24'),
    ('RNF-17', 'Funciona en distintos dispositivos.', 'Compatibilidad', 'Interoperabilidad', 'Navegadores actuales; por debajo de 760 px la barra superior pasa a dos filas y el contenido a una columna.', 'Verificación manual', 'Doc. 14 · HU-24'),
    ('RNF-18', 'Mismo sistema en cualquier entorno.', 'Portabilidad', 'Instalabilidad', 'Contenedores Docker: Compose, minikube y Amazon EKS.', 'Inspección', 'docker-compose.yml · deploy/'),
    ('RNF-19', 'Cambios seguros y verificables.', 'Mantenibilidad', 'Capacidad de prueba', '50 pruebas automáticas aprobadas y CI con lint, pruebas y build.', 'Prueba automática', 'Suite completa (hoja Pruebas)'),
    ('RNF-20', 'Diagnosticar fallos rápidamente.', 'Mantenibilidad', 'Analizabilidad', 'Logs JSON (pino) y /health y /livez en cada servicio.', 'Prueba automática', 'PA-08, PG-06'),
    ('RNF-21', 'Operar con presupuesto reducido.', 'Eficiencia de desempeño', 'Utilización de recursos', 'Costo estimado 8,16 USD frente a un límite de 30 USD, con alertas y make destroy.', 'Inspección', 'Doc. 17 · deploy/terraform'),
]

# (id, épica, título, rol, quiero, para, criterios, prioridad, puntos, RF, RNF, CU, RN, pruebas)
HU = [
    ('HU-01', 'E1. Acceso', 'Iniciar sesión según mi rol', 'Usuario', 'entrar con mi correo y mi contraseña', 'ver solo las páginas que corresponden a mi rol',
     '• Credenciales válidas abren la vista del rol por 8 h\n• Mismo mensaje para correo inexistente, contraseña errada o usuario inactivo\n• Más de 10 intentos por minuto: «Demasiados intentos»\n• Sesión independiente por pestaña',
     'Must', 5, 'RF-01, RF-03', 'RNF-01, RNF-02, RNF-03', 'CU-01', 'RN-04', 'PA-01, PA-02, PA-03, PA-04'),
    ('HU-02', 'E1. Acceso', 'Cerrar sesión', 'Usuario', 'cerrar mi sesión', 'que nadie use mi cuenta cuando dejo el puesto',
     '• «Salir» vuelve al inicio de sesión\n• La ventana deja de guardar el token\n• La conexión en vivo se cierra',
     'Must', 1, 'RF-02', '—', 'CU-02', '—', '—'),
    ('HU-03', 'E2. Administración', 'Crear usuarios', 'Administrador', 'crear las cuentas del personal con su rol y su equipo', 'que cada persona entre con los permisos correctos sin un registro abierto',
     '• Crea el usuario y muestra «Usuario creado»\n• Correo repetido (sin distinguir mayúsculas): «Ya existe un registro con esos datos»\n• Agente sin equipo o supervisor con equipo: rechazado\n• La respuesta no incluye el hash',
     'Must', 3, 'RF-04', 'RNF-01', 'CU-15', 'RN-01, RN-02, RN-03', 'PA-07, PD-05'),
    ('HU-04', 'E2. Administración', 'Editar usuarios', 'Administrador', 'cambiar el nombre, el rol, el equipo o la contraseña de un usuario', 'mantener el directorio al día cuando alguien cambia de puesto',
     '• Guarda los cambios y muestra «Usuario actualizado»\n• Contraseña vacía no se cambia\n• Edición vacía: 400; usuario inexistente: 404',
     'Must', 3, 'RF-05', '—', 'CU-15', 'RN-03', 'PD-02, PD-05'),
    ('HU-05', 'E2. Administración', 'Desactivar y reactivar usuarios', 'Administrador', 'desactivar a quien deja la empresa en lugar de borrarlo', 'cortar su acceso al instante sin perder su historial',
     '• Al desactivar, el token deja de funcionar y el WebSocket se cierra\n• El historial se conserva\n• Al reactivar puede volver a entrar',
     'Must', 2, 'RF-06', 'RNF-02, RNF-08', 'CU-16', 'RN-04', 'PA-06'),
    ('HU-06', 'E2. Administración', 'Buscar y filtrar usuarios', 'Administrador', 'buscar usuarios por nombre, correo o equipo y filtrar por rol', 'encontrar a una persona entre cientos sin recorrer toda la lista',
     '• La búsqueda ignora tildes y mayúsculas («munoz» encuentra «Muñoz»)\n• El filtro por rol muestra solo ese rol',
     'Should', 2, 'RF-07', 'RNF-15', 'CU-15', '—', '—'),
    ('HU-07', 'E2. Administración', 'Gestionar campañas', 'Administrador', 'crear, renombrar, activar y desactivar campañas', 'reflejar los clientes que atiende el BPO',
     '• Crea la campaña y aparece en el listado\n• Desactivar no borra la campaña',
     'Must', 2, 'RF-08', 'RNF-08', 'CU-17', '—', 'PD-01, PD-02'),
    ('HU-08', 'E2. Administración', 'Gestionar equipos', 'Administrador', 'crear equipos dentro de una campaña', 'organizar a los agentes como trabajan en el piso',
     '• Crea el equipo y lo lista con sus supervisores\n• Nombre repetido en la misma campaña: rechazado',
     'Must', 3, 'RF-09', '—', 'CU-18', 'RN-05', 'PD-03'),
    ('HU-09', 'E2. Administración', 'Asignar supervisores a un equipo', 'Administrador', 'asignar y retirar supervisores de un equipo', 'que cada supervisor vea y atienda solo a la gente que coordina',
     '• El alcance del supervisor cambia sin volver a iniciar sesión\n• Asignar a alguien que no es supervisor: 404',
     'Must', 3, 'RF-10', '—', 'CU-19', 'RN-06', 'PD-04'),
    ('HU-10', 'E3. Comunicados', 'Publicar un comunicado', 'Supervisor', 'publicar un comunicado informativo o crítico para una campaña, un equipo o agentes concretos', 'que los cambios de proceso lleguen a todos por un solo canal',
     '• Título hasta 200 y cuerpo hasta 5 000 caracteres\n• Crítico sin intervalo de recordatorio: 400\n• Sin destinos o sin agentes activos: rechazado con mensaje\n• La audiencia queda fija al publicar\n• El contenido publicado no se puede modificar',
     'Must', 8, 'RF-11', 'RNF-07', 'CU-07', 'RN-08, RN-09, RN-10, RN-11', 'PC-02, PC-06, PC-11'),
    ('HU-11', 'E3. Comunicados', 'Publicar solo dentro de mi alcance', 'Responsable de la operación', 'que un supervisor solo pueda publicar a sus propios equipos', 'que no se mezclen instrucciones entre campañas de clientes distintos',
     '• Publicar a un equipo ajeno: 403 y no se crea nada\n• Una campaña alcanza solo a sus equipos\n• Los selectores solo ofrecen lo permitido',
     'Must', 3, 'RF-12', 'RNF-04', 'CU-07', 'RN-07', 'PC-02, PC-04, PD-06'),
    ('HU-12', 'E3. Comunicados', 'Recibir comunicados al instante', 'Agente', 'ver los comunicados nuevos sin recargar la página', 'aplicar el proceso correcto con el siguiente cliente',
     '• Llega sin recargar, aunque el agente esté en otra réplica del gateway\n• No llega a otros equipos\n• Al reconectar, la bandeja se recarga',
     'Must', 5, 'RF-13', 'RNF-10, RNF-11, RNF-13', 'CU-03', 'RN-11', 'PG-01, PG-02, PG-03, PC-07, PC-08'),
    ('HU-13', 'E3. Comunicados', 'Confirmar que leí un comunicado', 'Agente', 'marcar «Leí y entendí»', 'dejar constancia de que conozco el cambio y que dejen de recordármelo',
     '• Confirmar dos veces conserva la fecha original\n• Un comunicado ajeno: «Comunicado no encontrado»\n• Nadie puede editar ni borrar la confirmación',
     'Must', 3, 'RF-14', 'RNF-07', 'CU-04', 'RN-12', 'PC-03, PC-05, PC-09, PC-10'),
    ('HU-14', 'E3. Comunicados', 'Seguir quién confirmó', 'Supervisor', 'ver en vivo el porcentaje de confirmación, quién confirmó y quién falta', 'hablar solo con quien no se ha enterado',
     '• 0 % al publicar; 50 % cuando confirma uno de dos\n• Listas de confirmados y pendientes\n• Otro supervisor solo ve a sus agentes',
     'Must', 3, 'RF-15', '—', 'CU-08', '—', 'PC-01'),
    ('HU-15', 'E3. Comunicados', 'Recordatorios de comunicados críticos', 'Supervisor', 'que el sistema insista a quien no ha confirmado un comunicado crítico', 'no tener que perseguir a cada agente',
     '• Solo recibe recordatorio quien no ha confirmado\n• Se detiene si todos confirman, a las 5 rondas o al vencer\n• Un trabajo repetido no notifica dos veces\n• Un reinicio de Redis no pierde recordatorios',
     'Must', 8, 'RF-16', 'RNF-12', 'CU-13', 'RN-09, RN-13', 'PW-01, PW-02, PW-03, PW-04, PW-05'),
    ('HU-16', 'E4. Cola de ayuda', 'Levantar la mano', 'Agente', 'pedir ayuda indicando el tipo y un resumen', 'que un supervisor me atienda sin levantarme del puesto',
     '• La prioridad la decide el servidor (3, 2 o 1 según el tipo)\n• Una segunda solicitud activa: «Ya tienes una solicitud activa»\n• Más de 10 por minuto: «Demasiados intentos»\n• Un resumen malicioso se guarda como texto',
     'Must', 5, 'RF-17, RF-18', 'RNF-03', 'CU-05', 'RN-14, RN-15', 'PH-04, PH-05, PH-08, PH-09, PH-10'),
    ('HU-17', 'E4. Cola de ayuda', 'Ver la cola de ayuda ordenada', 'Supervisor', 'ver las solicitudes de mis equipos ordenadas por prioridad y antigüedad', 'atender primero lo más urgente',
     '• «Cliente difícil» antes que «Duda de proceso»\n• No aparecen solicitudes de otros equipos\n• «Resueltas (24 h)» muestra solo las últimas 24 horas',
     'Must', 5, 'RF-19, RF-23', '—', 'CU-10', 'RN-16, RN-19', 'PH-03, PH-06'),
    ('HU-18', 'E4. Cola de ayuda', 'Tomar una solicitud sin duplicar la atención', 'Supervisor', 'tomar una solicitud de la cola', 'que el agente sepa quién lo va a ayudar y ningún otro supervisor la atienda a la vez',
     '• Con clics simultáneos solo uno queda como responsable\n• El otro ve «Otro supervisor ya tomó esta solicitud»\n• Un supervisor de otro equipo: 404',
     'Must', 5, 'RF-20', 'RNF-09', 'CU-11', 'RN-17', 'PH-01, PH-06'),
    ('HU-19', 'E4. Cola de ayuda', 'Resolver una solicitud y medir tiempos', 'Supervisor', 'cerrar la solicitud cuando termino', 'liberar al agente y registrar los tiempos de espera y de atención',
     '• La solicitud queda «Resuelta» con segundos de espera y de atención\n• Solo quien la tomó puede resolverla (otro: 409)',
     'Must', 2, 'RF-21', '—', 'CU-12', 'RN-18', 'PH-02, PH-07'),
    ('HU-20', 'E4. Cola de ayuda', 'Seguir el estado de mi solicitud', 'Agente', 'ver en vivo si mi solicitud está pendiente, quién la tomó y cuándo se resolvió', 'saber si sigo esperando o ya me van a ayudar',
     '• Ve «En atención» con el nombre del supervisor sin recargar\n• Ve «Tu solicitud quedó resuelta»\n• Historial de las últimas 24 horas',
     'Should', 3, 'RF-22, RF-23', '—', 'CU-06', 'RN-19', 'PG-03, PH-02'),
    ('HU-21', 'E4. Cola de ayuda', 'Conversar mientras me atienden', 'Agente y supervisor', 'intercambiar mensajes dentro de la solicitud', 'resolver la duda sin cambiar de herramienta',
     '• Los mensajes llegan en vivo y en orden\n• Al resolver, la conversación queda como historial y ya no se puede escribir\n• Nadie ajeno a la solicitud puede escribir',
     'Should', 5, 'RF-26', '—', 'CU-20', 'RN-21', 'PH-11'),
    ('HU-22', 'E5. Supervisión e interfaz', 'Ver quién de mi equipo está conectado', 'Supervisor', 'ver qué agentes de mis equipos están conectados', 'saber con quién cuento en el turno',
     '• Pasa a «Agentes conectados» al abrir y a «Desconectados» al cerrar\n• Con dos pestañas sigue conectado hasta cerrar la última\n• Sin señales de vida en 45 s pasa a desconectado',
     'Should', 5, 'RF-24', '—', 'CU-09', 'RN-20', 'PD-07, PG-04, PG-05, PW-06'),
    ('HU-23', 'E5. Supervisión e interfaz', 'Buscar escribiendo en los selectores', 'Usuario', 'escribir para filtrar campañas, equipos, supervisores y destinatarios', 'elegir rápido aunque haya cientos de opciones',
     '• Filtra sin tildes («retencion» encuentra «Retención»)\n• Se navega con flechas y Enter\n• Valor fuera de la lista: «Elige una opción de la lista»',
     'Should', 3, 'RF-25', 'RNF-15, RNF-16', 'CU-07, CU-15, CU-18', '—', '—'),
    ('HU-24', 'E5. Supervisión e interfaz', 'Interfaz cómoda para turnos largos', 'Usuario', 'una interfaz con tema claro y oscuro, accesible y que funcione en el celular', 'trabajar varias horas sin cansar la vista y desde cualquier dispositivo',
     '• Tema claro y oscuro con contraste WCAG AA\n• Por debajo de 760 px: barra en dos filas y contenido en una columna\n• Respeta «reducir movimiento»\n• Estados con texto además del color',
     'Should', 5, '—', 'RNF-14, RNF-16, RNF-17', '—', '—', '—'),
]

# (código, regla, dónde se garantiza)
RN = [
    ('RN-01', 'El correo es único sin distinguir mayúsculas.', 'Índice único lower(email) y normalización con zod'),
    ('RN-02', 'La contraseña tiene entre 8 y 72 caracteres.', 'zod (password)'),
    ('RN-03', 'Un agente pertenece exactamente a un equipo; supervisores y administradores no tienen team_id.', 'CHECK users_team_matches_role'),
    ('RN-04', 'Un usuario inactivo no puede iniciar sesión ni seguir usando su token.', 'login y authenticateToken'),
    ('RN-05', 'El nombre de un equipo es único dentro de su campaña.', 'UNIQUE (campaign_id, name)'),
    ('RN-06', 'Solo un usuario con rol supervisor puede asignarse como supervisor de un equipo.', 'PUT /admin/teams/:id/supervisors'),
    ('RN-07', 'Un supervisor solo publica a sus equipos, a campañas donde supervisa al menos un equipo o a agentes de sus equipos.', 'assertTargetsAllowed'),
    ('RN-08', 'Un comunicado necesita al menos un destino y debe alcanzar al menos a un agente activo.', 'zod y error empty_audience'),
    ('RN-09', 'Un comunicado es crítico si y solo si tiene intervalo de recordatorio (1 a 240 minutos).', 'zod y CHECK announcements_reminder_matches_priority'),
    ('RN-10', 'El título, el cuerpo, la prioridad, el autor y la fecha de un comunicado publicado no cambian.', 'Trigger announcements_immutable_content'),
    ('RN-11', 'La audiencia se calcula y se guarda al publicar (foto fija).', 'announcement_recipients'),
    ('RN-12', 'Solo un destinatario puede confirmar; la confirmación es única e inmutable.', 'FK a announcement_recipients, PK compuesta y triggers'),
    ('RN-13', 'Los recordatorios llegan solo a quien no ha confirmado, hasta 5 rondas, y se detienen si todos confirmaron o el comunicado venció.', 'sendReminder'),
    ('RN-14', 'La prioridad la asigna el servidor: cliente difícil = 3, aprobación = 2, duda de proceso = 1.', 'PRIORITY_BY_TYPE'),
    ('RN-15', 'Un agente tiene como máximo una solicitud pendiente o en atención.', 'Índice único parcial help_requests_one_active_per_agent_idx'),
    ('RN-16', 'La cola se ordena por estado, prioridad descendente y antigüedad.', 'QUEUE_ORDER'),
    ('RN-17', 'Una solicitud solo la toma un supervisor de su equipo, y solo uno.', "UPDATE … WHERE status = 'pending' AND team_id = ANY($3)"),
    ('RN-18', 'Solo quien tomó la solicitud puede resolverla.', 'UPDATE … WHERE claimed_by = $2'),
    ('RN-19', 'Las solicitudes resueltas se muestran solo durante 24 horas.', 'listRequests'),
    ('RN-20', 'Un agente está conectado si envió un heartbeat en los últimos 45 segundos.', 'onlineUsers y sweepPresence'),
    ('RN-21', 'Solo el agente dueño y quien tomó la solicitud conversan, y solo mientras está «En atención».', 'replyToRequest (UPDATE condicional)'),
]

# (código, requisito de información, datos, origen)
RI = [
    ('RI-01', 'Credenciales y sesión', 'Correo, contraseña (hash), estado, token JWT (sub, exp)', 'users · JWT'),
    ('RI-02', 'Token de la ventana', 'Token JWT de la sesión actual', 'sessionStorage del navegador'),
    ('RI-03', 'Datos del usuario', 'Correo, nombre completo, rol y equipo', 'users'),
    ('RI-04', 'Estado del usuario', 'Activo o inactivo', 'users.is_active'),
    ('RI-05', 'Campaña', 'Nombre y estado', 'campaigns'),
    ('RI-06', 'Equipo', 'Campaña, nombre y estado', 'teams'),
    ('RI-07', 'Supervisores del equipo', 'Equipo y lista de supervisores', 'team_supervisors'),
    ('RI-08', 'Comunicado y destinos', 'Título, cuerpo, prioridad, intervalo, vencimiento y destinos', 'announcements · announcement_targets'),
    ('RI-09', 'Eventos en vivo', 'Tipo de evento y carga útil por sala', 'Socket.IO (salas user, team y team:supervisors)'),
    ('RI-10', 'Confirmación', 'Comunicado, agente y fecha de confirmación', 'announcement_acks'),
    ('RI-11', 'Estado de confirmación', 'Total, confirmados, pendientes y porcentaje', 'announcement_recipients + announcement_acks'),
    ('RI-12', 'Recordatorios', 'Rondas enviadas, próximo recordatorio y contador por agente', 'announcements · announcement_recipients'),
    ('RI-13', 'Solicitud de ayuda', 'Tipo, prioridad y resumen (hasta 500 caracteres)', 'help_requests'),
    ('RI-14', 'Cola e historial', 'Solicitudes con agente, tipo, estado y tiempo de espera', 'help_requests'),
    ('RI-15', 'Atención', 'Supervisor, hora de toma, hora de resolución y tiempos', 'help_requests'),
    ('RI-16', 'Presencia', 'Agentes del equipo y última señal de vida', 'Redis presence:team:{id}'),
    ('RI-17', 'Opciones de los selectores', 'Campañas, equipos, supervisores y agentes permitidos', '/api/directory · /api/admin/*'),
    ('RI-18', 'Conversación de la solicitud', 'Solicitud, autor, texto (hasta 1 000 caracteres) y fecha', 'help_request_replies'),
]

# (id, suite, caso de prueba, resultado esperado)
PRUEBAS = [
    ('PA-01', 'Autenticación y autorización', 'Inicia sesión y devuelve al usuario sin su hash', '200 con token; /me no incluye password_hash'),
    ('PA-02', 'Autenticación y autorización', 'Rechaza credenciales incorrectas con el mismo mensaje', '401 idéntico para correo inexistente y contraseña errada'),
    ('PA-03', 'Autenticación y autorización', 'Limita los intentos de login', 'Los primeros intentos dan 401 y el último 429'),
    ('PA-04', 'Autenticación y autorización', 'Exige un token válido', '401 sin token o con token falso'),
    ('PA-05', 'Autenticación y autorización', 'Bloquea las rutas de administración a otros roles', '403 para un usuario que no es administrador'),
    ('PA-06', 'Autenticación y autorización', 'Un usuario desactivado pierde el acceso de inmediato', 'Su token deja de funcionar'),
    ('PA-07', 'Autenticación y autorización', 'Valida las reglas de rol y equipo', '422 si el rol y el equipo no son coherentes'),
    ('PA-08', 'Autenticación y autorización', '/health informa del estado de sus dependencias', '200 con checks'),
    ('PH-01', 'Cola de ayuda', 'Dos supervisores nunca toman la misma solicitud al mismo tiempo', 'De 10 peticiones simultáneas, 1 recibe 200 y 9 reciben 409'),
    ('PH-02', 'Cola de ayuda', 'Recorre pendiente, en atención y resuelta, y mide los tiempos', 'Estados y tiempos correctos'),
    ('PH-03', 'Cola de ayuda', 'Ordena la cola por prioridad y luego por antigüedad', 'Cliente difícil antes que duda de proceso'),
    ('PH-04', 'Cola de ayuda', 'El servidor ignora una prioridad enviada por el agente', 'Prioridad según el tipo'),
    ('PH-05', 'Cola de ayuda', 'Solo permite una solicitud activa por agente', '409 en la segunda'),
    ('PH-06', 'Cola de ayuda', 'Un supervisor de otro equipo no ve ni toma la solicitud', 'No aparece en su cola; 404 al tomarla'),
    ('PH-07', 'Cola de ayuda', 'Solo quien atiende la solicitud puede resolverla', '409 para otro supervisor'),
    ('PH-08', 'Cola de ayuda', 'Valida las entradas', '400 con datos inválidos o un id que no es UUID'),
    ('PH-09', 'Cola de ayuda', 'Limita la creación de solicitudes', '429 al superar el límite'),
    ('PH-10', 'Cola de ayuda', 'Una inyección SQL se trata como texto', 'El texto se guarda tal cual y la tabla sigue intacta'),
    ('PH-11', 'Cola de ayuda', 'El agente y quien tomó la solicitud conversan hasta que se resuelve', 'Las respuestas se guardan en orden; tras resolver, 409'),
    ('PC-01', 'Comunicados y auditoría', 'Calcula el porcentaje de confirmación con la lista de pendientes', 'Porcentaje, confirmados y pendientes correctos'),
    ('PC-02', 'Comunicados y auditoría', 'Una campaña alcanza a sus equipos y no a los de otra', 'Audiencia limitada a la campaña'),
    ('PC-03', 'Comunicados y auditoría', 'Confirmar dos veces conserva la fecha original', 'Misma acknowledgedAt'),
    ('PC-04', 'Comunicados y auditoría', 'Impide publicar fuera del alcance del supervisor', '403'),
    ('PC-05', 'Comunicados y auditoría', 'Impide confirmar o consultar comunicados ajenos', '404'),
    ('PC-06', 'Comunicados y auditoría', 'Un comunicado crítico exige intervalo de recordatorio', '400'),
    ('PC-07', 'Comunicados y auditoría', 'La caché se invalida cuando llega un comunicado nuevo', 'La bandeja muestra el nuevo de inmediato'),
    ('PC-08', 'Comunicados y auditoría', 'La app sigue funcionando si la consulta no puede usar Redis', 'Responde desde PostgreSQL'),
    ('PC-09', 'Comunicados y auditoría', 'El rol de la aplicación no puede editar ni borrar confirmaciones', 'permission denied en UPDATE, DELETE y TRUNCATE'),
    ('PC-10', 'Comunicados y auditoría', 'Los triggers lo impiden incluso al dueño de las tablas', 'restrict_violation'),
    ('PC-11', 'Comunicados y auditoría', 'El contenido de un comunicado publicado no se puede cambiar', 'restrict_violation'),
    ('PD-01', 'Administración, directorio y presencia', 'Crea, lista y edita campañas', '201 al crear; aparece en el listado; 200 al desactivar'),
    ('PD-02', 'Administración, directorio y presencia', 'Rechaza ediciones vacías o de registros inexistentes', '400 empty_update; 404 para equipo o usuario inexistente'),
    ('PD-03', 'Administración, directorio y presencia', 'Crea equipos y los lista con sus supervisores', '201; el listado incluye los supervisores de cada equipo'),
    ('PD-04', 'Administración, directorio y presencia', 'Reasigna supervisores y actualiza su alcance de inmediato', '/me refleja el nuevo equipo; 404 si se asigna a un agente'),
    ('PD-05', 'Administración, directorio y presencia', 'Edita usuarios sin exponer el hash de la contraseña', '200 sin password_hash en la respuesta'),
    ('PD-06', 'Administración, directorio y presencia', 'El directorio solo muestra lo que el supervisor puede elegir', 'Solo sus campañas, equipos y agentes; 403 para un agente'),
    ('PD-07', 'Administración, directorio y presencia', 'La presencia lista a los agentes del equipo con su estado', 'Agentes de sus equipos con online'),
    ('PG-01', 'Tiempo real (gateway)', 'Rechaza conexiones sin un token válido', 'Error unauthorized en el handshake'),
    ('PG-02', 'Tiempo real (gateway)', 'Un evento publicado por la API llega a clientes de cualquier réplica', 'Ambos clientes lo reciben'),
    ('PG-03', 'Tiempo real (gateway)', 'Un agente no recibe eventos de otro equipo', 'No llega ningún evento'),
    ('PG-04', 'Tiempo real (gateway)', 'Informa la presencia al conectar y al desconectar', 'presence:changed con online true y false'),
    ('PG-05', 'Tiempo real (gateway)', 'Con dos pestañas sigue conectado hasta cerrar la última', 'No se marca desconectado al cerrar la primera'),
    ('PG-06', 'Tiempo real (gateway)', '/health responde', '200'),
    ('PW-01', 'Trabajos del worker', 'Recuerda solo a quien no ha confirmado y programa la siguiente ronda', 'Notifica solo a pendientes'),
    ('PW-02', 'Trabajos del worker', 'Un trabajo repetido no notifica dos veces', 'La segunda ejecución envía 0'),
    ('PW-03', 'Trabajos del worker', 'Se detiene al alcanzar el máximo de rondas', 'next_reminder_at = NULL'),
    ('PW-04', 'Trabajos del worker', 'Deja de recordar cuando todos confirmaron', 'next_reminder_at = NULL'),
    ('PW-05', 'Trabajos del worker', 'Reconstruye desde PostgreSQL los recordatorios perdidos con un reinicio de Redis', 'Se reencolan'),
    ('PW-06', 'Trabajos del worker', 'Expira la presencia de quien dejó de enviar heartbeats', 'Se emite online: false'),
    ('PW-07', 'Trabajos del worker', 'Genera el resumen diario', 'Devuelve los conteos'),
]

CU = [
    ('CU-01', 'Iniciar sesión'), ('CU-02', 'Cerrar sesión'), ('CU-03', 'Consultar comunicados'), ('CU-04', 'Confirmar lectura'),
    ('CU-05', 'Levantar la mano'), ('CU-06', 'Seguir mis solicitudes'), ('CU-07', 'Publicar comunicado'),
    ('CU-08', 'Estado de confirmación'), ('CU-09', 'Ver presencia'), ('CU-10', 'Gestionar cola'), ('CU-11', 'Tomar solicitud'),
    ('CU-12', 'Resolver solicitud'), ('CU-13', 'Enviar recordatorios'), ('CU-14', 'Resumen diario'), ('CU-15', 'Gestionar usuarios'),
    ('CU-16', 'Activar o desactivar'), ('CU-17', 'Gestionar campañas'), ('CU-18', 'Gestionar equipos'),
    ('CU-19', 'Asignar supervisores'), ('CU-20', 'Conversar sobre la solicitud'),
]

# Clases de diseño por RF (de la v1.1 de la matriz y docs/11).
CLASES = ['User', 'Campaign', 'Team', 'Announcement', 'AnnouncementTarget', 'AnnouncementRecipient', 'AnnouncementAck',
          'HelpRequest', 'HelpRequestReply', 'AnnouncementsService', 'HelpRequestsService', 'Gateway', 'Jobs (worker)', 'Scope (JWT)']
CLASES_RF = {
    'RF-01': ['User', 'Scope (JWT)'], 'RF-02': [], 'RF-03': ['Scope (JWT)'], 'RF-04': ['User', 'Team'], 'RF-05': ['User', 'Team'],
    'RF-06': ['User', 'Scope (JWT)'], 'RF-07': ['User'], 'RF-08': ['Campaign'], 'RF-09': ['Campaign', 'Team'],
    'RF-10': ['User', 'Team', 'Gateway'],
    'RF-11': ['Announcement', 'AnnouncementTarget', 'AnnouncementRecipient', 'AnnouncementsService'],
    'RF-12': ['AnnouncementsService', 'Scope (JWT)'], 'RF-13': ['AnnouncementRecipient', 'Gateway'],
    'RF-14': ['AnnouncementAck', 'AnnouncementsService'], 'RF-15': ['AnnouncementRecipient', 'AnnouncementAck', 'AnnouncementsService'],
    'RF-16': ['Announcement', 'AnnouncementRecipient', 'Jobs (worker)'], 'RF-17': ['HelpRequest', 'HelpRequestsService'],
    'RF-18': ['HelpRequest', 'HelpRequestsService'], 'RF-19': ['HelpRequest', 'HelpRequestsService'],
    'RF-20': ['HelpRequest', 'HelpRequestsService'], 'RF-21': ['HelpRequest', 'HelpRequestsService'],
    'RF-22': ['HelpRequest', 'Gateway'], 'RF-23': ['HelpRequest', 'HelpRequestsService'], 'RF-24': ['Gateway', 'Jobs (worker)'],
    'RF-25': [], 'RF-26': ['User', 'HelpRequest', 'HelpRequestReply', 'HelpRequestsService', 'Gateway'],
}

CAMBIOS = [
    ('1.0', '10/11/2026', AUTOR, 'Versión inicial: 25 RF, 21 RNF, 20 RN, 17 RI y trazabilidad con 19 casos de uso y 13 clases. Las horas son estimaciones referenciales.'),
    ('1.1', '20/11/2026', AUTOR, 'Se agrega RF-26 (conversación de la solicitud), CU-20, RN-21, RI-18 y la clase HelpRequestReply. RNF-14 y RNF-17 describen el nuevo diseño; RNF-19 pasa a 50 pruebas.'),
    ('2.0', '23/11/2026', AUTOR, 'Rediseño profesional: portada con índice y convenciones, resumen con indicadores calculados, 24 historias de usuario (92 puntos) enlazadas a RF, RNF, CU, RN y pruebas, criterio de aceptación y método de verificación por requisito, catálogo de 50 casos de prueba, trazabilidad bidireccional y listas desplegables para mantener la matriz. Se genera con docs/requerimientos/fuentes/matriz.py.'),
    (VERSION, FECHA, AUTOR, 'El producto pasa a llamarse Alza. Se agrega la hoja «Alcance futuro» con 8 requisitos funcionales y 4 no funcionales fuera del alcance actual, con su justificación, el motivo por el que quedaron fuera y su prioridad. El backlog de historias también se publica aparte en Historias_de_usuario_Alza.xlsx.'),
]


# (código, tipo, requisito, por qué hace falta, por qué quedó fuera, prioridad)
FUTURO = [
    ('RF-F01', 'Funcional', 'Segundo factor de autenticación (TOTP) para supervisores y administradores',
     'Una contraseña filtrada daría acceso a publicar comunicados o a gestionar usuarios', 'Requiere enrolamiento y recuperación de códigos; no cabía en el tiempo del proyecto', 'Media'),
    ('RF-F02', 'Funcional', 'Registro de auditoría de las acciones del administrador',
     'Hoy queda quién confirmó y quién atendió, pero no quién creó, editó o desactivó un usuario o un equipo', 'Se priorizó la auditoría de confirmaciones, que es el núcleo del negocio', 'Media'),
    ('RF-F03', 'Funcional', 'Notificaciones push del navegador con la app en segundo plano',
     'Un agente con otra ventana al frente puede no ver un comunicado crítico hasta el siguiente recordatorio', 'Necesita service worker, HTTPS permanente y gestión de permisos', 'Media'),
    ('RF-F04', 'Funcional', 'Analítica histórica de tiempos de espera y atención por equipo y semana, exportable',
     'El resumen diario solo queda en los logs; la gerencia necesita tendencias', 'Fuera del alcance acordado: el proyecto cubre la operación en vivo', 'Baja'),
    ('RF-F05', 'Funcional', 'Adjuntar capturas o archivos en el chat de la solicitud',
     'Muchas consultas se explican mejor con una captura de la pantalla del cliente', 'Exige almacenamiento de objetos, límites de tamaño y escaneo de archivos', 'Baja'),
    ('RF-F06', 'Funcional', 'Plantillas de comunicados y publicación programada',
     'Los cambios recurrentes (inicio de campaña, cambios de turno) se redactan cada vez', 'No era necesario para validar el flujo de confirmación', 'Baja'),
    ('RF-F07', 'Funcional', 'Integración con la telefonía o el CRM para abrir una solicitud desde la llamada activa',
     'Evitaría copiar a mano los datos del cliente en el resumen', 'Depende de las herramientas de cada BPO; no hay una API común', 'Baja'),
    ('RF-F08', 'Funcional', 'Aplicación móvil nativa para supervisores en el piso',
     'El supervisor camina por el piso y no siempre tiene un computador cerca', 'La web ya es adaptable al celular; una app nativa duplica el mantenimiento', 'Baja'),
    ('RNF-F01', 'No funcional', 'Copias automáticas con retención de 7 días, PITR y base Multi-AZ',
     'Hoy una falla de la zona o de la base implica perder los datos del día', 'La demo es efímera y se destruye el mismo día para no superar 30 USD', 'Alta'),
    ('RNF-F02', 'No funcional', 'Escaneo de dependencias e imágenes en la integración continua',
     'Una vulnerabilidad en una librería pasaría sin aviso', 'CI cubre lint, pruebas y build; el escaneo se dejó para la siguiente iteración', 'Media'),
    ('RNF-F03', 'No funcional', 'Dominio propio con HTTPS permanente (www.AlzaHubBPO.com)',
     'Los manuales ya usan esa dirección; sslip.io cambia en cada despliegue', 'Requiere registrar el dominio y apuntarlo al balanceador', 'Media'),
    ('RNF-F04', 'No funcional', 'Rate limiting que no deje pasar peticiones si Redis falla',
     'Hoy, con Redis caído, no hay límite de intentos de inicio de sesión', 'Se eligió no bloquear la operación; la alternativa es un límite en memoria por réplica', 'Baja'),
]


def count_ids(col, row):
    """Cuenta los códigos separados por comas de una celda; «—» o vacío cuenta 0."""
    c = f'{col}{row}'
    return f'=IF(OR({c}="",{c}="—"),0,LEN({c})-LEN(SUBSTITUTE({c},",",""))+1)'


def build():
    wb = Workbook()

    # ── Portada ──────────────────────────────────────────────────────────────
    ws = wb.active
    ws.title = 'Portada'
    ws.sheet_view.showGridLines = False
    ws.column_dimensions['A'].width = 3
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 95
    ws.merge_cells('B2:C2')
    ws['B2'] = 'Alza'
    ws['B2'].font = font(26, True, DEEP)
    ws.merge_cells('B3:C3')
    ws['B3'] = 'Matriz de requerimientos e historias de usuario'
    ws['B3'].font = font(15, False, BRAND)
    ws.row_dimensions[2].height = 38
    ws.row_dimensions[3].height = 24
    info = [
        ('Proyecto', 'Alza, plataforma interna en tiempo real para el piso de operaciones de un BPO'),
        ('Objetivo', 'Publicar comunicados con confirmación de lectura auditable y atender solicitudes de ayuda en una cola con un único responsable.'),
        ('Estándares', 'IEEE 830 (requisitos funcionales) · ISO/IEC 25010 (no funcionales) · Historias de usuario con criterios BDD (Gherkin) · Priorización MoSCoW'),
        ('Versión', VERSION),
        ('Fecha', FECHA),
        ('Autor', AUTOR),
        ('Fuente de verdad', 'Repositorio Alza: migraciones de db/migrations, rutas de apps/api/src/routes y pruebas de apps/*/test'),
        ('Documentos relacionados', '01 · Especificación (SRS) · 07 · Reglas de negocio y pruebas · 10 · Casos de uso · 19 · Historias de usuario'),
    ]
    r = 5
    for k, v in info:
        ws.cell(row=r, column=2, value=k).font = font(10, True, INK2)
        c = ws.cell(row=r, column=3, value=v)
        c.font = font(10)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        ws.cell(row=r, column=2).alignment = Alignment(vertical='top')
        r += 1

    r += 1
    ws.cell(row=r, column=2, value='Contenido').font = font(12, True, DEEP)
    r += 1
    sheets = [
        ('Resumen', 'Indicadores calculados: totales, prioridad, esfuerzo, cobertura y estado de las pruebas.'),
        ('RF', 'Requisitos funcionales (IEEE 830) con criterio de aceptación, reglas, información, estimación, verificación y estado.'),
        ('RNF', 'Requisitos no funcionales clasificados por ISO/IEC 25010, con métrica, método de verificación y evidencia.'),
        ('Historias de usuario', 'Backlog de 24 historias: Como / quiero / para, criterios de aceptación, MoSCoW y puntos.'),
        ('Reglas de negocio', 'Catálogo RN y el mecanismo técnico que las garantiza.'),
        ('Requisitos de información', 'Datos que necesita cada requisito y de dónde salen.'),
        ('Trazabilidad', 'RF → HU → CU → RN → RI → componente → prueba, con conteo de cobertura.'),
        ('Matriz RF × CU × Clases', 'Matriz cruzada de requisitos contra casos de uso y clases de diseño.'),
        ('Pruebas', 'Catálogo de los 50 casos de prueba automáticos y su resultado.'),
        ('Alcance futuro', 'Requisitos que quedaron fuera del alcance actual, por qué hacen falta y su prioridad.'),
        ('Control de cambios', 'Historial de versiones de esta matriz.'),
    ]
    for name, desc in sheets:
        c = ws.cell(row=r, column=2, value=name)
        c.hyperlink = f"#'{name}'!A1"
        c.font = Font(name=FONT, size=10, color=BRAND, underline='single')
        ws.cell(row=r, column=3, value=desc).font = font(10)
        r += 1

    r += 1
    ws.cell(row=r, column=2, value='Convenciones').font = font(12, True, DEEP)
    r += 1
    legend = [
        ('Prioridad (RF)', 'Alta = imprescindible · Media = importante · Baja = deseable'),
        ('Prioridad (HU, MoSCoW)', 'Must = Alta · Should = Media · Could = Baja · Won\'t = fuera de esta versión'),
        ('Complejidad', 'Baja · Media · Alta. Las horas son estimaciones referenciales de desarrollo, no registro de tiempo.'),
        ('Puntos de historia', 'Fibonacci (1, 2, 3, 5, 8, 13): 1 ≈ hasta 2 h · 2 ≈ 3–4 h · 3 ≈ 5–6 h · 5 ≈ 8–10 h · 8 ≈ 12–14 h'),
        ('Verificación', 'Prueba automática (Vitest contra PostgreSQL y Redis reales) · Verificación manual (doc. 14) · Inspección (código o configuración)'),
        ('Estado del RF', 'Pendiente → En progreso → Implementado → Verificado. «Verificado» exige prueba automática aprobada o verificación manual registrada.'),
        ('Cómo mantenerla', 'Las columnas Prioridad, Complejidad, Verificación y Estado tienen listas desplegables. Los totales y conteos son fórmulas: no se escriben a mano. Para regenerar el archivo completo: uv run --with openpyxl python docs/requerimientos/fuentes/matriz.py'),
    ]
    for k, v in legend:
        ws.cell(row=r, column=2, value=k).font = font(10, True, INK2)
        ws.cell(row=r, column=2).alignment = Alignment(vertical='top')
        c = ws.cell(row=r, column=3, value=v)
        c.font = font(10)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        r += 1
    ws.page_setup.orientation = 'portrait'
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True

    # ── RF ───────────────────────────────────────────────────────────────────
    ws = wb.create_sheet('RF')
    headers = ['Código', 'Módulo', 'Subproceso', 'Requisito', 'Descripción', 'Actor', 'Prioridad', 'Complejidad',
               'Horas est.', 'Historias', 'Casos de uso', 'Reglas (RN)', 'Información (RI)', 'Criterio de aceptación',
               'Endpoint / evento', 'Componente', 'Verificación', 'Pruebas', 'N.º pruebas', 'Estado']
    rows = []
    for x in RF:
        status = 'Verificado'
        rows.append([x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[9], x[10], x[11], x[12], x[13],
                     x[14], x[15], x[16], x[17], None, status])
    title(ws, 'REQUISITOS FUNCIONALES — IEEE 830',
          'Cada requisito enlaza con sus historias, casos de uso, reglas, datos, componentes y pruebas. Horas: estimación referencial.', len(headers))
    group = [('IDENTIFICACIÓN', 1, 6), ('PLANIFICACIÓN', 7, 9), ('TRAZABILIDAD', 10, 13), ('ACEPTACIÓN Y DISEÑO', 14, 16), ('VERIFICACIÓN', 17, 20)]
    h, last = table(ws, 3, headers, rows,
                    [9, 17, 16, 24, 40, 14, 10, 11, 9, 12, 13, 15, 12, 48, 26, 28, 15, 22, 9, 12],
                    center_cols=(1, 7, 8, 9, 10, 11, 12, 13, 17, 19, 20), group=group)
    for rr in range(h + 1, last + 1):
        ws.cell(row=rr, column=19, value=count_ids('R', rr))
    tr = last + 1
    ws.cell(row=tr, column=8, value='Total').font = font(10, True)
    ws.cell(row=tr, column=9, value=f'=SUM(I{h + 1}:I{last})').font = font(10, True)
    ws.cell(row=tr, column=18, value='Total').font = font(10, True)
    ws.cell(row=tr, column=19, value=f'=SUM(S{h + 1}:S{last})').font = font(10, True)
    for c in (8, 9, 18, 19):
        ws.cell(row=tr, column=c).fill = fill(SOFT)
        ws.cell(row=tr, column=c).border = BORDER
        ws.cell(row=tr, column=c).alignment = CENTER
    dropdown(ws, ['Alta', 'Media', 'Baja'], f'G{h + 1}:G{last}')
    dropdown(ws, ['Alta', 'Media', 'Baja'], f'H{h + 1}:H{last}')
    dropdown(ws, ['Prueba automática', 'Verificación manual', 'Inspección'], f'Q{h + 1}:Q{last}')
    dropdown(ws, ['Pendiente', 'En progreso', 'Implementado', 'Verificado'], f'T{h + 1}:T{last}')
    color_values(ws, f'G{h + 1}:G{last}', PRIORITY_COLORS)
    color_values(ws, f'T{h + 1}:T{last}', STATUS_COLORS)
    ws.freeze_panes = ws.cell(row=h + 1, column=5)
    landscape(ws)
    ws.print_title_rows = f'{h}:{h}'
    rf_first, rf_last = h + 1, last

    # ── RNF ──────────────────────────────────────────────────────────────────
    ws = wb.create_sheet('RNF')
    headers = ['Código', 'Requisito', 'Característica ISO 25010', 'Subcaracterística', 'Métrica / criterio de aceptación',
               'Verificación', 'Evidencia', 'Estado']
    rows = [[*x, 'Cumple'] for x in RNF]
    title(ws, 'REQUISITOS NO FUNCIONALES — ISO/IEC 25010',
          'Cada requisito tiene una métrica comprobable y la evidencia que demuestra que se cumple.', len(headers))
    h, last = table(ws, 3, headers, rows, [10, 40, 22, 22, 55, 18, 30, 11], center_cols=(1, 6, 8))
    dropdown(ws, ['Prueba automática', 'Verificación manual', 'Inspección'], f'F{h + 1}:F{last}')
    dropdown(ws, ['Pendiente', 'Cumple', 'No cumple'], f'H{h + 1}:H{last}')
    color_values(ws, f'H{h + 1}:H{last}', STATUS_COLORS)
    landscape(ws)
    ws.print_title_rows = f'{h}:{h}'
    rnf_first, rnf_last = h + 1, last

    # ── Historias de usuario ─────────────────────────────────────────────────
    ws = wb.create_sheet('Historias de usuario')
    headers = ['ID', 'Épica', 'Historia', 'Como…', 'Quiero…', 'Para…', 'Criterios de aceptación', 'Prioridad (MoSCoW)',
               'Puntos', 'RF', 'RNF', 'Casos de uso', 'Reglas (RN)', 'Pruebas', 'Estado']
    rows = [[x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[9], x[10], x[11], x[12], x[13], 'Hecha'] for x in HU]
    title(ws, 'HISTORIAS DE USUARIO — BACKLOG DEL PRODUCTO',
          'Formato Como / quiero / para. Los escenarios Gherkin completos están en docs/19-historias-de-usuario.md.', len(headers))
    group = [('HISTORIA', 1, 6), ('ACEPTACIÓN', 7, 7), ('PLANIFICACIÓN', 8, 9), ('TRAZABILIDAD', 10, 14)]
    h, last = table(ws, 3, headers, rows, [8, 18, 26, 16, 34, 34, 58, 12, 8, 12, 16, 14, 14, 22, 10],
                    center_cols=(1, 8, 9, 10, 11, 12, 13, 15), group=group)
    tr = last + 1
    ws.cell(row=tr, column=8, value='Total').font = font(10, True)
    ws.cell(row=tr, column=9, value=f'=SUM(I{h + 1}:I{last})').font = font(10, True)
    for c in (8, 9):
        ws.cell(row=tr, column=c).fill = fill(SOFT)
        ws.cell(row=tr, column=c).border = BORDER
        ws.cell(row=tr, column=c).alignment = CENTER
    dropdown(ws, ['Must', 'Should', 'Could', "Won't"], f'H{h + 1}:H{last}')
    dropdown(ws, ['1', '2', '3', '5', '8', '13'], f'I{h + 1}:I{last}')
    dropdown(ws, ['Pendiente', 'En progreso', 'Hecha'], f'O{h + 1}:O{last}')
    color_values(ws, f'H{h + 1}:H{last}', PRIORITY_COLORS)
    color_values(ws, f'O{h + 1}:O{last}', STATUS_COLORS)
    ws.freeze_panes = ws.cell(row=h + 1, column=4)
    landscape(ws)
    ws.print_title_rows = f'{h}:{h}'
    hu_first, hu_last = h + 1, last

    # ── Reglas de negocio ────────────────────────────────────────────────────
    ws = wb.create_sheet('Reglas de negocio')
    rn_rf = {}
    for x in RF:
        for code in x[11].split(', '):
            if code != '—':
                rn_rf.setdefault(code, []).append(x[0])
    rows = [[code, rule, where, ', '.join(rn_rf.get(code, [])) or '—'] for code, rule, where in RN]
    title(ws, 'REGLAS DE NEGOCIO (RN)', 'Reglas que el sistema nunca debe romper y dónde se garantizan (validación, servicio o PostgreSQL).', 4)
    h, last = table(ws, 3, ['Código', 'Regla de negocio', 'Dónde se garantiza', 'Requisitos (RF)'], rows, [10, 70, 50, 16], center_cols=(1, 4))
    landscape(ws)

    # ── Requisitos de información ────────────────────────────────────────────
    ws = wb.create_sheet('Requisitos de información')
    ri_rf = {}
    for x in RF:
        for code in x[12].split(', '):
            ri_rf.setdefault(code, []).append(x[0])
    rows = [[code, name, data, origin, ', '.join(ri_rf.get(code, [])) or '—'] for code, name, data, origin in RI]
    title(ws, 'REQUISITOS DE INFORMACIÓN (RI)', 'Datos que necesita cada requisito y la tabla, almacén o canal de donde salen.', 5)
    h, last = table(ws, 3, ['Código', 'Requisito de información', 'Datos', 'Origen', 'Requisitos (RF)'], rows,
                    [10, 30, 55, 45, 22], center_cols=(1, 5))
    landscape(ws)

    # ── Trazabilidad ─────────────────────────────────────────────────────────
    ws = wb.create_sheet('Trazabilidad')
    headers = ['Requisito', 'Nombre', 'Historias', 'Casos de uso', 'Reglas (RN)', 'Información (RI)', 'Componente',
               'Pruebas', 'N.º HU', 'N.º CU', 'N.º pruebas', 'Cobertura']
    rows = [[x[0], x[3], x[9], x[10], x[11], x[12], x[15], x[17], None, None, None, None] for x in RF]
    title(ws, 'TRAZABILIDAD — REQUISITO → HISTORIA → CASO DE USO → PRUEBA',
          'Cobertura: «Completa» si el RF tiene historia, caso de uso y prueba automática; «Manual» si se verifica a mano; «Incompleta» si falta algo.', len(headers))
    h, last = table(ws, 3, headers, rows, [11, 28, 13, 15, 18, 12, 36, 28, 8, 8, 10, 12], center_cols=(1, 3, 4, 5, 6, 9, 10, 11, 12))
    for rr in range(h + 1, last + 1):
        ws.cell(row=rr, column=9, value=count_ids('C', rr))
        ws.cell(row=rr, column=10, value=count_ids('D', rr))
        ws.cell(row=rr, column=11, value=count_ids('H', rr))
        ws.cell(row=rr, column=12, value=(
            f'=IF(AND(I{rr}>0,J{rr}>0,K{rr}>0),"Completa",'
            f'IF(AND(I{rr}>0,J{rr}>0,INDEX(RF!$Q${rf_first}:$Q${rf_last},MATCH(A{rr},RF!$A${rf_first}:$A${rf_last},0))="Verificación manual"),"Manual","Incompleta"))'))
    color_values(ws, f'L{h + 1}:L{last}', {'Completa': ('DCFCE7', '166534'), 'Manual': ('FEF3C7', '92400E'), 'Incompleta': ('FDE7EC', 'B4123A')})
    landscape(ws)
    ws.print_title_rows = f'{h}:{h}'
    tz_first, tz_last = h + 1, last

    # ── Matriz RF × CU × Clases ──────────────────────────────────────────────
    ws = wb.create_sheet('Matriz RF × CU × Clases')
    cu_heads = [f'{c} {n}' for c, n in CU]
    headers = ['Requisito'] + cu_heads + ['N.º CU'] + CLASES + ['N.º clases']
    n_cu, n_cl = len(CU), len(CLASES)
    rows = []
    for x in RF:
        cus = x[10].split(', ')
        row = [x[0]] + ['x' if c in cus else None for c, _ in CU] + [None]
        row += ['x' if cl in CLASES_RF[x[0]] else None for cl in CLASES] + [None]
        rows.append(row)
    title(ws, 'MATRIZ CRUZADA — REQUISITOS × CASOS DE USO × CLASES DE DISEÑO',
          '«x» marca la relación. La fila «Total» cuenta cuántos requisitos usa cada caso de uso o clase.', len(headers))
    group = [('CASOS DE USO', 2, n_cu + 2), ('CLASES DE DISEÑO', n_cu + 3, n_cu + n_cl + 3)]
    h, last = table(ws, 3, headers, rows, [11] + [6] * n_cu + [7] + [6] * n_cl + [8],
                    center_cols=tuple(range(1, len(headers) + 1)), group=group)
    ws.row_dimensions[h].height = 150
    for c in range(2, len(headers) + 1):
        ws.cell(row=h, column=c).alignment = Alignment(text_rotation=90, horizontal='center', vertical='bottom', wrap_text=True)
    cu_a, cu_b = get_column_letter(2), get_column_letter(n_cu + 1)
    cl_a, cl_b = get_column_letter(n_cu + 3), get_column_letter(n_cu + n_cl + 2)
    for rr in range(h + 1, last + 1):
        ws.cell(row=rr, column=n_cu + 2, value=f'=COUNTIF({cu_a}{rr}:{cu_b}{rr},"x")')
        ws.cell(row=rr, column=n_cu + n_cl + 3, value=f'=COUNTIF({cl_a}{rr}:{cl_b}{rr},"x")')
    tr = last + 1
    ws.cell(row=tr, column=1, value='Total').font = font(10, True)
    for c in range(2, len(headers) + 1):
        col = get_column_letter(c)
        if c in (n_cu + 2, n_cu + n_cl + 3):
            val = f'=SUM({col}{h + 1}:{col}{last})'
        else:
            val = f'=COUNTIF({col}{h + 1}:{col}{last},"x")'
        cell = ws.cell(row=tr, column=c, value=val)
        cell.font = font(10, True)
    for c in range(1, len(headers) + 1):
        ws.cell(row=tr, column=c).fill = fill(SOFT)
        ws.cell(row=tr, column=c).border = BORDER
        ws.cell(row=tr, column=c).alignment = CENTER
    ws.conditional_formatting.add(f'B{h + 1}:{get_column_letter(len(headers))}{last}',
                                  CellIsRule(operator='equal', formula=['"x"'], fill=fill('E0E7FF'), font=Font(name=FONT, bold=True, color='3730A3')))
    landscape(ws)

    # ── Pruebas ──────────────────────────────────────────────────────────────
    ws = wb.create_sheet('Pruebas')
    headers = ['ID', 'Suite', 'Caso de prueba', 'Resultado esperado', 'Requisitos (RF)', 'Resultado']
    test_rf = {}
    for x in RF:
        for t in x[17].split(', '):
            if t != '—':
                test_rf.setdefault(t, []).append(x[0])
    rows = [[t, s, c, e, ', '.join(test_rf.get(t, [])) or '— (soporte)', 'Aprobado'] for t, s, c, e in PRUEBAS]
    title(ws, 'CATÁLOGO DE PRUEBAS AUTOMÁTICAS',
          'Ejecución del 13/11/2026 · Vitest 5.1.0 contra PostgreSQL 17 y Redis 8 reales · 50 de 50 aprobadas · reproducible con npx vitest run.', len(headers))
    h, last = table(ws, 3, headers, rows, [9, 30, 55, 50, 18, 12], center_cols=(1, 5, 6))
    dropdown(ws, ['Aprobado', 'Fallido', 'Pendiente'], f'F{h + 1}:F{last}')
    color_values(ws, f'F{h + 1}:F{last}', STATUS_COLORS)
    landscape(ws)
    ws.print_title_rows = f'{h}:{h}'
    pr_first, pr_last = h + 1, last

    # ── Alcance futuro ───────────────────────────────────────────────────────
    ws = wb.create_sheet('Alcance futuro')
    headers = ['Código', 'Tipo', 'Requisito', 'Por qué hace falta', 'Por qué quedó fuera', 'Prioridad', 'Estado']
    rows = [list(x) + ['Pendiente'] for x in FUTURO]
    title(ws, 'ALCANCE FUTURO', 'Requisitos identificados que no forman parte de esta versión. Se toman como punto de partida de la siguiente iteración.', len(headers))
    h, last = table(ws, 3, headers, rows, [10, 13, 46, 52, 52, 11, 12], center_cols=(1, 2, 6, 7))
    dropdown(ws, ['Alta', 'Media', 'Baja'], f'F{h + 1}:F{last}')
    dropdown(ws, ['Pendiente', 'En progreso', 'Implementado'], f'G{h + 1}:G{last}')
    color_values(ws, f'F{h + 1}:F{last}', PRIORITY_COLORS)
    color_values(ws, f'G{h + 1}:G{last}', STATUS_COLORS)
    landscape(ws)
    ws.print_title_rows = f'{h}:{h}'

    # ── Control de cambios ───────────────────────────────────────────────────
    ws = wb.create_sheet('Control de cambios')
    title(ws, 'CONTROL DE CAMBIOS', 'Toda modificación de requisitos se registra aquí con su versión.', 4)
    table(ws, 3, ['Versión', 'Fecha', 'Autor', 'Cambio'], [list(x) for x in CAMBIOS], [10, 12, 30, 100], center_cols=(1, 2))
    landscape(ws)

    # ── Resumen (al final para conocer los rangos; se mueve a la posición 2) ─
    ws = wb.create_sheet('Resumen', 1)
    ws.sheet_view.showGridLines = False
    title(ws, 'RESUMEN DE LA MATRIZ', 'Todos los valores son fórmulas sobre las demás hojas: se actualizan solos al editar la matriz.', 6)
    for col, w in zip('ABCDEF', [30, 14, 14, 4, 30, 14]):
        ws.column_dimensions[col].width = w

    RFr = lambda col: f'RF!${col}${rf_first}:${col}${rf_last}'
    HUr = lambda col: f"'Historias de usuario'!${col}${hu_first}:${col}${hu_last}"
    RNFr = lambda col: f'RNF!${col}${rnf_first}:${col}${rnf_last}'
    PRr = lambda col: f'Pruebas!${col}${pr_first}:${col}${pr_last}'
    TZr = lambda col: f'Trazabilidad!${col}${tz_first}:${col}${tz_last}'

    def block(r0, c0, heading, items, fmt=None):
        hc = ws.cell(row=r0, column=c0, value=heading)
        hc.font = font(10, True, 'FFFFFF')
        hc.fill = fill(BRAND)
        ws.cell(row=r0, column=c0 + 1).fill = fill(BRAND)
        for i, (label, formula, *f) in enumerate(items, 1):
            a = ws.cell(row=r0 + i, column=c0, value=label)
            b = ws.cell(row=r0 + i, column=c0 + 1, value=formula)
            a.font = font(10)
            b.font = font(10, True, DEEP)
            b.alignment = Alignment(horizontal='right')
            if f:
                b.number_format = f[0]
            for cell in (a, b):
                cell.border = BORDER
                if i % 2 == 0:
                    cell.fill = fill(BAND)
        return r0 + len(items) + 2

    left = 4
    left = block(left, 1, 'Totales', [
        ('Requisitos funcionales', f'=COUNTA({RFr("A")})'),
        ('Requisitos no funcionales', f'=COUNTA({RNFr("A")})'),
        ('Historias de usuario', f'=COUNTA({HUr("A")})'),
        ('Reglas de negocio', f"=COUNTA('Reglas de negocio'!$A$4:$A${3 + len(RN)})"),
        ('Requisitos de información', f"=COUNTA('Requisitos de información'!$A$4:$A${3 + len(RI)})"),
        ('Casos de uso', len(CU)),
        ('Casos de prueba automáticos', f'=COUNTA({PRr("A")})'),
    ])
    left = block(left, 1, 'RF por prioridad', [
        ('Alta', f'=COUNTIF({RFr("G")},"Alta")'),
        ('Media', f'=COUNTIF({RFr("G")},"Media")'),
        ('Baja', f'=COUNTIF({RFr("G")},"Baja")'),
    ])
    modules = sorted({x[1] for x in RF})
    left = block(left, 1, 'RF por módulo', [
        *[(m, f'=COUNTIF({RFr("B")},"{m}")') for m in modules],
        ('Horas estimadas (total)', f'=SUM({RFr("I")})', '0 "h"'),
    ])
    # Las celdas de módulo vacías en RF no existen (cada fila lleva su módulo), así que COUNTIF es exacto.

    right = 4
    epics = sorted({x[1] for x in HU})
    right = block(right, 5, 'Puntos de historia por épica', [
        *[(e, f'=SUMIF({HUr("B")},"{e}",{HUr("I")})') for e in epics],
        ('Total de puntos', f'=SUM({HUr("I")})'),
    ])
    right = block(right, 5, 'HU por prioridad (MoSCoW)', [
        ('Must', f'=COUNTIF({HUr("H")},"Must")'),
        ('Should', f'=COUNTIF({HUr("H")},"Should")'),
        ('Could', f'=COUNTIF({HUr("H")},"Could")'),
    ])
    right = block(right, 5, 'Cobertura y calidad', [
        ('RF con historia de usuario', f'=COUNTIF({TZr("I")},">0")/COUNTA({RFr("A")})', '0%'),
        ('RF con prueba automática', f'=COUNTIF({RFr("Q")},"Prueba automática")/COUNTA({RFr("A")})', '0%'),
        ('RF con cobertura completa', f'=COUNTIF({TZr("L")},"Completa")', '0'),
        ('RF verificados manualmente', f'=COUNTIF({TZr("L")},"Manual")', '0'),
        ('RF con cobertura incompleta', f'=COUNTIF({TZr("L")},"Incompleta")', '0'),
        ('RF verificados', f'=COUNTIF({RFr("T")},"Verificado")/COUNTA({RFr("A")})', '0%'),
        ('HU terminadas', f'=COUNTIF({HUr("O")},"Hecha")/COUNTA({HUr("A")})', '0%'),
        ('RNF que cumplen', f'=COUNTIF({RNFr("H")},"Cumple")/COUNTA({RNFr("A")})', '0%'),
        ('Pruebas aprobadas', f'=COUNTIF({PRr("F")},"Aprobado")/COUNTA({PRr("A")})', '0%'),
    ])
    ws.cell(row=max(left, right), column=1,
            value='Nota: «Casos de uso» es un valor fijo (20, de docs/10-casos-de-uso.md); el resto se calcula.').font = font(9, False, INK2, italic=True)
    ws.page_setup.orientation = 'portrait'
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True

    for sheet in wb.worksheets:
        sheet.sheet_properties.tabColor = DEEP if sheet.title in ('Portada', 'Resumen') else BRAND

    wb.properties.title = 'Matriz de requerimientos — Alza'
    wb.properties.creator = AUTOR
    wb.save(OUT)
    print(OUT)


if __name__ == '__main__':
    build()
