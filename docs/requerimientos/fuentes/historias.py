"""Genera docs/requerimientos/Historias_de_usuario_Alza.xlsx.

Backlog de historias de usuario en una sola tabla: una fila por historia y, en otra hoja,
una fila por criterio de aceptación (escenario Gherkin) con su Dado / Cuando / Entonces.

Los datos de cada historia salen de HU en matriz.py y los escenarios de
docs/19-historias-de-usuario.md, así que no hay una tercera copia que mantener.

Uso, desde la raíz del repositorio:
  python3 docs/requerimientos/fuentes/historias.py
Requiere openpyxl.
"""
import re
import sys
from pathlib import Path

from openpyxl import Workbook

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from matriz import (AUTOR, BORDER, CENTER, FECHA, HU, SOFT, STATUS_COLORS, PRIORITY_COLORS,  # noqa: E402
                    color_values, dropdown, fill, font, landscape, table, title)

DOCS = HERE.parents[1]
OUT = DOCS / 'requerimientos' / 'Historias_de_usuario_Alza.xlsx'
SOURCE = DOCS / '19-historias-de-usuario.md'
KEYWORDS = {'Dado': 'dado', 'Cuando': 'cuando', 'Entonces': 'entonces'}


def scenarios():
    """Devuelve {HU-xx: [(escenario, dado, cuando, entonces), ...]} leyendo los bloques gherkin."""
    text = SOURCE.read_text(encoding='utf-8')
    result = {}
    for match in re.finditer(r'^### (HU-\d+)\..*?```gherkin\n(.*?)```', text, flags=re.S | re.M):
        hu, block = match.group(1), match.group(2)
        background, items, current, last = [], [], None, None
        for raw in block.splitlines():
            line = raw.strip()
            if not line or line.startswith('Característica:'):
                continue
            if line.startswith('Antecedentes:'):
                current, last = 'antecedentes', 'dado'
                continue
            if line.startswith('Escenario:'):
                current = {'nombre': line.split(':', 1)[1].strip(), 'dado': list(background), 'cuando': [], 'entonces': []}
                items.append(current)
                last = None
                continue
            word = line.split(' ', 1)[0]
            kind = KEYWORDS.get(word, last)  # «Y», «O» y «Pero» continúan el paso anterior
            last = kind
            if current == 'antecedentes':
                background.append(line)
            elif current is not None and kind:
                current[kind].append(line)
        result[hu] = [(s['nombre'], '\n'.join(s['dado']) or '—', '\n'.join(s['cuando']) or '—', '\n'.join(s['entonces']) or '—')
                      for s in items]
    return result


def page_setup(ws):
    landscape(ws)
    ws.oddFooter.center.text = 'Alza · Historias de usuario · Página &P de &N'


def build():
    by_hu = scenarios()
    missing = [x[0] for x in HU if x[0] not in by_hu]
    if missing:
        raise SystemExit(f'Faltan escenarios en {SOURCE.name} para: {", ".join(missing)}')

    wb = Workbook()

    # ── Historias: una fila por historia ────────────────────────────────────
    ws = wb.active
    ws.title = 'Historias de usuario'
    headers = ['ID', 'Épica', 'Historia', 'Como…', 'Quiero…', 'Para…', 'Criterios de aceptación', 'N.º de escenarios',
               'Prioridad (MoSCoW)', 'Puntos', 'Estado', 'RF', 'RNF', 'Casos de uso', 'Reglas (RN)', 'Pruebas']
    rows = [[x[0], x[1], x[2], x[3], x[4], x[5], x[6], len(by_hu[x[0]]), x[7], x[8], 'Hecha', x[9], x[10], x[11], x[12], x[13]]
            for x in HU]
    title(ws, 'ALZA — HISTORIAS DE USUARIO',
          f'Backlog del producto · {len(HU)} historias · {sum(len(v) for v in by_hu.values())} criterios de aceptación · '
          f'{AUTOR} · {FECHA}', len(headers))
    group = [('HISTORIA', 1, 6), ('ACEPTACIÓN', 7, 8), ('PLANIFICACIÓN', 9, 11), ('TRAZABILIDAD', 12, 16)]
    h, last = table(ws, 3, headers, rows, [8, 18, 26, 16, 34, 34, 58, 11, 12, 8, 10, 12, 16, 14, 14, 22],
                    center_cols=(1, 8, 9, 10, 11, 12, 13, 14, 15), group=group)
    tr = last + 1
    for col, value in ((9, 'Total'), (10, f'=SUM(J{h + 1}:J{last})'), (8, f'=SUM(H{h + 1}:H{last})')):
        cell = ws.cell(row=tr, column=col, value=value)
        cell.font, cell.fill, cell.border, cell.alignment = font(10, True), fill(SOFT), BORDER, CENTER
    dropdown(ws, ['Must', 'Should', 'Could', "Won't"], f'I{h + 1}:I{last}')
    dropdown(ws, ['1', '2', '3', '5', '8', '13'], f'J{h + 1}:J{last}')
    dropdown(ws, ['Pendiente', 'En progreso', 'Hecha'], f'K{h + 1}:K{last}')
    color_values(ws, f'I{h + 1}:I{last}', PRIORITY_COLORS)
    color_values(ws, f'K{h + 1}:K{last}', STATUS_COLORS)
    ws.freeze_panes = ws.cell(row=h + 1, column=4)
    ws.auto_filter.ref = f'A{h}:P{last}'
    page_setup(ws)
    ws.print_title_rows = f'{h}:{h}'

    # ── Criterios: una fila por escenario ───────────────────────────────────
    ws = wb.create_sheet('Criterios de aceptación')
    names = {x[0]: x[2] for x in HU}
    rows, n = [], 0
    for x in HU:
        for name, given, when, then in by_hu[x[0]]:
            n += 1
            rows.append([f'CA-{n:02d}', x[0], names[x[0]], name, given, when, then, 'Cumple'])
    title(ws, 'CRITERIOS DE ACEPTACIÓN (GHERKIN)',
          'Un escenario por fila. «Y» y «O» continúan el paso anterior; los antecedentes de la historia se repiten en «Dado».', 8)
    h, last = table(ws, 3, ['ID', 'Historia', 'Nombre de la historia', 'Escenario', 'Dado (contexto)', 'Cuando (acción)',
                            'Entonces (resultado esperado)', 'Resultado'],
                    rows, [8, 9, 26, 32, 42, 42, 48, 11], center_cols=(1, 2, 8))
    dropdown(ws, ['Cumple', 'No cumple', 'Pendiente'], f'H{h + 1}:H{last}')
    color_values(ws, f'H{h + 1}:H{last}', STATUS_COLORS)
    ws.freeze_panes = ws.cell(row=h + 1, column=4)
    ws.auto_filter.ref = f'A{h}:H{last}'
    page_setup(ws)
    ws.print_title_rows = f'{h}:{h}'

    wb.save(OUT)
    print(OUT)


if __name__ == '__main__':
    build()
