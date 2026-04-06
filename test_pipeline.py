"""Teste do pipeline completo com dados fictícios."""

import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from classifier import classify, classify_all
from xlsx_generator import generate_xlsx


def create_fake_transactions():
    """Cria transações fictícias cobrindo diversas regras."""
    return [
        # CUSTOS FIXOS
        {"data": date(2025, 3, 5), "descricao": "Pgto ENEL Energia", "valor": -320.50, "tipo": "D"},
        {"data": date(2025, 3, 7), "descricao": "Pgto CAGECE água", "valor": -85.00, "tipo": "D"},
        {"data": date(2025, 3, 10), "descricao": "CLARO telecomunicações", "valor": -199.90, "tipo": "D"},
        {"data": date(2025, 3, 10), "descricao": "HAPVIDA plano saude", "valor": -1200.00, "tipo": "D"},
        {"data": date(2025, 3, 12), "descricao": "KOMORA aluguel sala", "valor": -3500.00, "tipo": "D"},

        # DEPTO. PESSOAL
        {"data": date(2025, 3, 5), "descricao": "FGTS competencia 02/2025", "valor": -890.00, "tipo": "D"},
        {"data": date(2025, 3, 5), "descricao": "INSS GPS", "valor": -1350.00, "tipo": "D"},

        # SWILE - teste threshold
        {"data": date(2025, 3, 3), "descricao": "SWILE vale transporte", "valor": -350.00, "tipo": "D"},
        {"data": date(2025, 3, 3), "descricao": "SWILE vale alimentacao", "valor": -750.00, "tipo": "D"},

        # DEPTO. COMERCIAL
        {"data": date(2025, 3, 15), "descricao": "VIVO celular", "valor": -89.90, "tipo": "D"},
        {"data": date(2025, 3, 20), "descricao": "EXPANSSIVA agendas", "valor": -450.00, "tipo": "D"},

        # INFORMÁTICA / TI
        {"data": date(2025, 3, 8), "descricao": "D'SALLES mensalidade", "valor": -600.00, "tipo": "D"},
        {"data": date(2025, 3, 9), "descricao": "MYWAY WEBHOST hospedagem", "valor": -79.90, "tipo": "D"},

        # TRIBUTOS
        {"data": date(2025, 3, 20), "descricao": "SIMPLES NACIONAL DAS", "valor": -2100.00, "tipo": "D"},

        # BANCOS
        {"data": date(2025, 3, 1), "descricao": "TARIFA manutencao conta", "valor": -25.00, "tipo": "D"},
        {"data": date(2025, 3, 15), "descricao": "IOF operacao", "valor": -12.50, "tipo": "D"},

        # EMPRÉSTIMO À PJs - débito (empréstimo saindo)
        {"data": date(2025, 3, 10), "descricao": "TED PIPA SERVICOS", "valor": -5000.00, "tipo": "D"},
        {"data": date(2025, 3, 12), "descricao": "TED KDM consultoria", "valor": -3000.00, "tipo": "D"},

        # EMPRÉSTIMO À PJs - crédito (ressarcimento voltando)
        {"data": date(2025, 3, 25), "descricao": "TED PIPA SERVICOS ressarcimento", "valor": 2500.00, "tipo": "C"},
        {"data": date(2025, 3, 28), "descricao": "TED KAMEDIC devolucao", "valor": 1500.00, "tipo": "C"},

        # RECEITAS (taxa administrativa - crédito genérico)
        {"data": date(2025, 3, 1), "descricao": "JOAO SILVA PAGAMENTO", "valor": 850.00, "tipo": "C"},
        {"data": date(2025, 3, 5), "descricao": "MARIA SANTOS acordo", "valor": 1200.00, "tipo": "C"},
        {"data": date(2025, 3, 10), "descricao": "PEDRO ALMEIDA parcela", "valor": 620.00, "tipo": "C"},
        {"data": date(2025, 3, 18), "descricao": "ANA COSTA quitacao", "valor": 3500.00, "tipo": "C"},
        {"data": date(2025, 3, 22), "descricao": "CARLOS LIMA acordo mensal", "valor": 980.00, "tipo": "C"},

        # OUTRAS RECEITAS
        {"data": date(2025, 3, 2), "descricao": "RENDIMENTO aplicacao CDB", "valor": 150.00, "tipo": "C"},
        {"data": date(2025, 3, 30), "descricao": "RESGATE investimento", "valor": 5000.00, "tipo": "C"},

        # CAIXA
        {"data": date(2025, 3, 14), "descricao": "PROVISAO CAIXA escritorio", "valor": -500.00, "tipo": "D"},

        # DESPESAS DE PJs
        {"data": date(2025, 3, 20), "descricao": "CANUDOS contabilidade", "valor": -800.00, "tipo": "D"},

        # MARKETING
        {"data": date(2025, 3, 18), "descricao": "RED PUBLICIDADE instagram", "valor": -1500.00, "tipo": "D"},

        # SEM CLASSIFICAÇÃO (fallback)
        {"data": date(2025, 3, 25), "descricao": "TRANSFERENCIA DESCONHECIDA", "valor": -200.00, "tipo": "D"},
    ]


def test_classifier():
    """Testa a classificação de cada transação."""
    transacoes = create_fake_transactions()
    classificadas = classify_all(transacoes)

    print("=" * 90)
    print("TESTE DE CLASSIFICAÇÃO")
    print("=" * 90)

    esperados = {
        "Pgto ENEL Energia": ("CUSTOS FIXOS", "ENERGIA"),
        "Pgto CAGECE água": ("CUSTOS FIXOS", "ÁGUA"),
        "CLARO telecomunicações": ("CUSTOS FIXOS", "TELEFONE + INTERNET"),
        "HAPVIDA plano saude": ("CUSTOS FIXOS", "PLANO DE SAÚDE"),
        "KOMORA aluguel sala": ("CUSTOS FIXOS", "ALUGUEL"),
        "FGTS competencia 02/2025": ("DEPTO. PESSOAL", "FGTS"),
        "INSS GPS": ("DEPTO. PESSOAL", "INSS E IRRF"),
        "SWILE vale transporte": ("DEPTO. PESSOAL", "VALE TRANSPORTE"),  # <= 500
        "SWILE vale alimentacao": ("DEPTO. PESSOAL", "VALE ALIMENTAÇÃO"),  # > 500
        "VIVO celular": ("DEPTO. COMERCIAL", "CELULAR"),
        "EXPANSSIVA agendas": ("DEPTO. COMERCIAL", "AGENDAS"),
        "D'SALLES mensalidade": ("INFORMÁTICA / TI", "SIPAG"),
        "MYWAY WEBHOST hospedagem": ("INFORMÁTICA / TI", "HOSPEDAGEM"),
        "SIMPLES NACIONAL DAS": ("TRIBUTOS E TAXAS", "SIMPLES NACIONAL"),
        "TARIFA manutencao conta": ("BANCOS", "TARIFA BANCÁRIA"),
        "IOF operacao": ("BANCOS", "IOF"),
        "TED PIPA SERVICOS": ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),  # débito
        "TED KDM consultoria": ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),  # débito
        "TED PIPA SERVICOS ressarcimento": ("EMPRÉSTIMO À PJs", "RESSARCIMENTO DE EMPRÉSTIMO A PJs"),  # crédito
        "TED KAMEDIC devolucao": ("EMPRÉSTIMO À PJs", "RESSARCIMENTO DE EMPRÉSTIMO A PJs"),  # crédito
        "JOAO SILVA PAGAMENTO": ("RECEITAS", "TAXA ADMINISTRATIVA"),
        "MARIA SANTOS acordo": ("RECEITAS", "TAXA ADMINISTRATIVA"),
        "RENDIMENTO aplicacao CDB": ("OUTRAS RECEITAS", "RENDIMENTO"),
        "RESGATE investimento": ("OUTRAS RECEITAS", "RESGATE"),
        "PROVISAO CAIXA escritorio": ("CAIXA", "PROVISÃO PARA CAIXA"),
        "CANUDOS contabilidade": ("DESPESAS DE PJs", "ASSESSORIA CONTÁBIL"),
        "RED PUBLICIDADE instagram": ("DEPTO. DE MARKETING", "GERENCIAMENTO DE MÍDIAS"),
        "TRANSFERENCIA DESCONHECIDA": ("OUTRAS DESPESAS", "A CLASSIFICAR"),
    }

    erros = 0
    for t in classificadas:
        desc = t["descricao"]
        cat = t["categoria"]
        sub = t["subcategoria"]
        if desc in esperados:
            exp_cat, exp_sub = esperados[desc]
            status = "OK" if (cat == exp_cat and sub == exp_sub) else "FALHA"
            if status == "FALHA":
                erros += 1
                print(f"  FALHA: {desc}")
                print(f"    Esperado: {exp_cat} / {exp_sub}")
                print(f"    Obtido:   {cat} / {sub}")
            else:
                print(f"  OK: {desc} -> {cat} / {sub}")

    print(f"\n{'=' * 90}")
    if erros == 0:
        print(f"TODOS OS {len(esperados)} TESTES PASSARAM!")
    else:
        print(f"{erros} TESTE(S) FALHARAM de {len(esperados)}")
    print(f"{'=' * 90}\n")
    return erros == 0, classificadas


def test_xlsx_generation(classificadas):
    """Testa a geração da planilha."""
    output = "teste_conciliacao.xlsx"
    generate_xlsx(classificadas, mes=3, ano=2025, output_path=output)

    if os.path.isfile(output):
        size_kb = os.path.getsize(output) / 1024
        print(f"Planilha gerada: {output} ({size_kb:.1f} KB)")

        # Validação básica: abre e verifica abas
        from openpyxl import load_workbook
        wb = load_workbook(output)
        print(f"Abas encontradas: {wb.sheetnames}")

        ws1 = wb.worksheets[0]
        print(f"  Aba '{ws1.title}': {ws1.max_row} linhas, {ws1.max_column} colunas")

        ws2 = wb.worksheets[1]
        print(f"  Aba '{ws2.title}': {ws2.max_row} linhas, {ws2.max_column} colunas")

        ws3 = wb.worksheets[2]
        print(f"  Aba '{ws3.title}': {ws3.max_row} linhas, {ws3.max_column} colunas")

        # Verifica formatação
        header = ws1.cell(row=5, column=1)
        assert header.font.bold, "Cabeçalho deveria ser negrito"
        assert header.fill.start_color.rgb == "00D9D9D9", f"Cor header: {header.fill.start_color.rgb}"
        print("  Formatacao do cabecalho: OK")

        # Verifica crédito/débito
        found_credit = False
        found_debit = False
        for row in range(6, ws1.max_row):
            cell_c = ws1.cell(row=row, column=5)
            cell_d = ws1.cell(row=row, column=6)
            if cell_c.value and cell_c.font.color:
                if cell_c.font.color.rgb and "006400" in str(cell_c.font.color.rgb):
                    found_credit = True
            if cell_d.value and cell_d.font.color:
                if cell_d.font.color.rgb and "8B0000" in str(cell_d.font.color.rgb):
                    found_debit = True

        assert found_credit, "Não encontrou créditos em verde"
        assert found_debit, "Não encontrou débitos em vermelho"
        print("  Cores credito/debito: OK")

        wb.close()
        print(f"\nTODAS AS VALIDACOES DA PLANILHA PASSARAM!")
        return True
    else:
        print(f"ERRO: planilha não foi gerada!")
        return False


if __name__ == "__main__":
    ok_class, classificadas = test_classifier()
    if ok_class:
        test_xlsx_generation(classificadas)
