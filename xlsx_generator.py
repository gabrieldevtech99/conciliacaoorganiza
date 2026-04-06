"""Gerador de planilha .xlsx de conciliação bancária."""

from collections import defaultdict
from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side, numbers
from openpyxl.utils import get_column_letter

from rules import ALL_CATEGORIES, MESES_PT

# ---------- Estilos ----------

_FONT = Font(name="Arial", size=10)
_FONT_BOLD = Font(name="Arial", size=10, bold=True)
_FONT_TITLE = Font(name="Arial", size=12, bold=True)

_FILL_HEADER = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")
_FILL_ALT = PatternFill(start_color="F5F5F5", end_color="F5F5F5", fill_type="solid")

_FONT_CREDIT = Font(name="Arial", size=10, color="006400")
_FONT_DEBIT = Font(name="Arial", size=10, color="8B0000")

_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

_ALIGN_CENTER = Alignment(horizontal="center", vertical="center")
_ALIGN_LEFT = Alignment(horizontal="left", vertical="center")
_ALIGN_RIGHT = Alignment(horizontal="right", vertical="center")

_NUM_FMT_BRL = '#,##0.00;-#,##0.00'
_DATE_FMT = "DD/MM/YYYY"


def _auto_width(ws):
    """Ajusta largura das colunas com base no conteúdo."""
    for col_cells in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col_cells[0].column)
        for cell in col_cells:
            if cell.value is not None:
                max_len = max(max_len, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = min(max_len + 4, 50)


def _style_cell(cell, font=None, fill=None, border=None, alignment=None, num_fmt=None):
    if font:
        cell.font = font
    if fill:
        cell.fill = fill
    if border:
        cell.border = border
    if alignment:
        cell.alignment = alignment
    if num_fmt:
        cell.number_format = num_fmt


# ---------- ABA 1: Mês Atual ----------

def _build_aba_mes(wb, transacoes, mes, ano):
    nome_mes = MESES_PT[mes - 1]
    ws = wb.active
    ws.title = f"{nome_mes} {ano}"

    # Título
    ws.merge_cells("A1:F1")
    title_cell = ws["A1"]
    title_cell.value = f"CONCILIAÇÃO BANCÁRIA — {nome_mes.upper()} {ano}"
    _style_cell(title_cell, font=_FONT_TITLE, alignment=_ALIGN_CENTER)

    ws.merge_cells("A2:F2")
    ws["A2"].value = "Empresa: Organiza Relacionamento  |  Banco Inter"
    _style_cell(ws["A2"], font=_FONT, alignment=_ALIGN_CENTER)

    # Cabeçalho na linha 5
    headers = ["Data", "Descrição", "Categoria", "Sub-categoria", "Crédito (R$)", "Débito (R$)"]
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=5, column=col_idx, value=header)
        _style_cell(cell, font=_FONT_BOLD, fill=_FILL_HEADER, border=_BORDER, alignment=_ALIGN_CENTER)

    # Dados a partir da linha 6
    total_credito = 0.0
    total_debito = 0.0

    for i, t in enumerate(transacoes):
        row = 6 + i
        fill = _FILL_ALT if i % 2 == 1 else None

        # Data
        cell_data = ws.cell(row=row, column=1, value=t["data"])
        _style_cell(cell_data, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_CENTER, num_fmt=_DATE_FMT)

        # Descrição
        cell_desc = ws.cell(row=row, column=2, value=t["descricao"])
        _style_cell(cell_desc, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_LEFT)

        # Categoria
        cell_cat = ws.cell(row=row, column=3, value=t["categoria"])
        _style_cell(cell_cat, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_LEFT)

        # Sub-categoria
        cell_sub = ws.cell(row=row, column=4, value=t["subcategoria"])
        _style_cell(cell_sub, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_LEFT)

        valor = abs(t["valor"])
        if t["tipo"] == "C":
            cell_cred = ws.cell(row=row, column=5, value=valor)
            _style_cell(cell_cred, font=_FONT_CREDIT, fill=fill, border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)
            ws.cell(row=row, column=6).value = None
            _style_cell(ws.cell(row=row, column=6), font=_FONT, fill=fill, border=_BORDER)
            total_credito += valor
        else:
            ws.cell(row=row, column=5).value = None
            _style_cell(ws.cell(row=row, column=5), font=_FONT, fill=fill, border=_BORDER)
            cell_deb = ws.cell(row=row, column=6, value=valor)
            _style_cell(cell_deb, font=_FONT_DEBIT, fill=fill, border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)
            total_debito += valor

    # Totais
    row_total = 6 + len(transacoes) + 1
    ws.cell(row=row_total, column=4, value="TOTAL").font = _FONT_BOLD
    ws.cell(row=row_total, column=4).border = _BORDER

    cell_tc = ws.cell(row=row_total, column=5, value=total_credito)
    _style_cell(cell_tc, font=Font(name="Arial", size=10, bold=True, color="006400"),
                border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    cell_td = ws.cell(row=row_total, column=6, value=total_debito)
    _style_cell(cell_td, font=Font(name="Arial", size=10, bold=True, color="8B0000"),
                border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    # Saldo
    row_saldo = row_total + 1
    ws.cell(row=row_saldo, column=4, value="SALDO").font = _FONT_BOLD
    ws.cell(row=row_saldo, column=4).border = _BORDER
    saldo = total_credito - total_debito
    cell_s = ws.cell(row=row_saldo, column=5, value=saldo)
    font_saldo = Font(name="Arial", size=10, bold=True, color="006400" if saldo >= 0 else "8B0000")
    _style_cell(cell_s, font=font_saldo, border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    _auto_width(ws)
    return ws


# ---------- ABA 2: Sintético Anual ----------

def _build_aba_sintetico(wb, transacoes, ano):
    ws = wb.create_sheet(title=f"{ano} (Sintético)")

    ws.merge_cells("A1:N1")
    ws["A1"].value = f"RELATÓRIO SINTÉTICO — {ano}"
    _style_cell(ws["A1"], font=_FONT_TITLE, alignment=_ALIGN_CENTER)

    # Cabeçalho: Categoria | Jan | Fev | ... | Dez | TOTAL
    headers = ["Categoria"] + [m[:3].upper() for m in MESES_PT] + ["TOTAL"]
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=5, column=col_idx, value=h)
        _style_cell(cell, font=_FONT_BOLD, fill=_FILL_HEADER, border=_BORDER, alignment=_ALIGN_CENTER)

    # Agrupa totais por categoria e mês
    totals = defaultdict(lambda: [0.0] * 12)
    for t in transacoes:
        mes_idx = t["data"].month - 1
        cat = t["categoria"]
        if t["tipo"] == "C":
            totals[cat][mes_idx] += abs(t["valor"])
        else:
            totals[cat][mes_idx] -= abs(t["valor"])

    row = 6
    for cat in ALL_CATEGORIES:
        fill = _FILL_ALT if (row - 6) % 2 == 1 else None
        cell_cat = ws.cell(row=row, column=1, value=cat)
        _style_cell(cell_cat, font=_FONT_BOLD, fill=fill, border=_BORDER, alignment=_ALIGN_LEFT)

        row_total = 0.0
        for m in range(12):
            val = totals[cat][m]
            cell = ws.cell(row=row, column=m + 2, value=val if val != 0 else None)
            font = _FONT_CREDIT if val > 0 else (_FONT_DEBIT if val < 0 else _FONT)
            _style_cell(cell, font=font, fill=fill, border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)
            row_total += val

        cell_t = ws.cell(row=row, column=14, value=row_total if row_total != 0 else None)
        font_t = _FONT_CREDIT if row_total > 0 else (_FONT_DEBIT if row_total < 0 else _FONT)
        _style_cell(cell_t, font=Font(name="Arial", size=10, bold=True, color=font_t.color),
                    fill=fill, border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)
        row += 1

    _auto_width(ws)
    return ws


# ---------- ABA 3: Empréstimos a PJs ----------

def _build_aba_emprestimos(wb, transacoes, ano):
    ws = wb.create_sheet(title="Empréstimos a PJs")

    ws.merge_cells("A1:F1")
    ws["A1"].value = f"EMPRÉSTIMOS A PJs — {ano}"
    _style_cell(ws["A1"], font=_FONT_TITLE, alignment=_ALIGN_CENTER)

    headers = ["Data", "Descrição", "Empresa (PJ)", "Empréstimo (R$)", "Ressarcimento (R$)", "Saldo"]
    for col_idx, h in enumerate(headers, 1):
        cell = ws.cell(row=5, column=col_idx, value=h)
        _style_cell(cell, font=_FONT_BOLD, fill=_FILL_HEADER, border=_BORDER, alignment=_ALIGN_CENTER)

    pj_keywords = ["PIPA", "KDM", "KAIM", "KAMEDIC", "ICARAI", "ICARAÍ",
                    "CAMPINA", "FUTURO MED", "FUTUROMED"]
    pj_txns = [t for t in transacoes if t["categoria"] == "EMPRÉSTIMO À PJs"]

    total_emp = 0.0
    total_res = 0.0

    for i, t in enumerate(pj_txns):
        row = 6 + i
        fill = _FILL_ALT if i % 2 == 1 else None

        # Data
        cell_d = ws.cell(row=row, column=1, value=t["data"])
        _style_cell(cell_d, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_CENTER, num_fmt=_DATE_FMT)

        # Descrição
        cell_desc = ws.cell(row=row, column=2, value=t["descricao"])
        _style_cell(cell_desc, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_LEFT)

        # Empresa PJ
        empresa = t["descricao"].upper()
        nome_pj = next((kw for kw in pj_keywords if kw in empresa), "OUTRA PJ")
        cell_pj = ws.cell(row=row, column=3, value=nome_pj)
        _style_cell(cell_pj, font=_FONT, fill=fill, border=_BORDER, alignment=_ALIGN_LEFT)

        valor = abs(t["valor"])
        if t["tipo"] == "D":
            ws.cell(row=row, column=4, value=valor)
            _style_cell(ws.cell(row=row, column=4), font=_FONT_DEBIT, fill=fill, border=_BORDER,
                        alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)
            _style_cell(ws.cell(row=row, column=5), font=_FONT, fill=fill, border=_BORDER)
            total_emp += valor
        else:
            _style_cell(ws.cell(row=row, column=4), font=_FONT, fill=fill, border=_BORDER)
            ws.cell(row=row, column=5, value=valor)
            _style_cell(ws.cell(row=row, column=5), font=_FONT_CREDIT, fill=fill, border=_BORDER,
                        alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)
            total_res += valor

        saldo_parcial = total_emp - total_res
        cell_s = ws.cell(row=row, column=6, value=saldo_parcial)
        font_s = _FONT_DEBIT if saldo_parcial > 0 else _FONT_CREDIT
        _style_cell(cell_s, font=font_s, fill=fill, border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    # Totais
    row_total = 6 + len(pj_txns) + 1
    ws.cell(row=row_total, column=3, value="TOTAL").font = _FONT_BOLD
    ws.cell(row=row_total, column=3).border = _BORDER

    cell_te = ws.cell(row=row_total, column=4, value=total_emp)
    _style_cell(cell_te, font=Font(name="Arial", size=10, bold=True, color="8B0000"),
                border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    cell_tr = ws.cell(row=row_total, column=5, value=total_res)
    _style_cell(cell_tr, font=Font(name="Arial", size=10, bold=True, color="006400"),
                border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    saldo_final = total_emp - total_res
    cell_sf = ws.cell(row=row_total, column=6, value=saldo_final)
    _style_cell(cell_sf, font=Font(name="Arial", size=10, bold=True,
                                   color="8B0000" if saldo_final > 0 else "006400"),
                border=_BORDER, alignment=_ALIGN_RIGHT, num_fmt=_NUM_FMT_BRL)

    _auto_width(ws)
    return ws


# ---------- Função principal ----------

def generate_xlsx(transacoes: list[dict], mes: int, ano: int, output_path: str):
    """Gera planilha .xlsx completa com 3 abas."""
    wb = Workbook()

    _build_aba_mes(wb, transacoes, mes, ano)
    _build_aba_sintetico(wb, transacoes, ano)
    _build_aba_emprestimos(wb, transacoes, ano)

    wb.save(output_path)
    return output_path
