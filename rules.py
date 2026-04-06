"""
Regras de classificação automática de lançamentos bancários.
Empresa: Organiza Relacionamento

Como editar:
- Cada entrada do dicionário RULES tem:
    "PALAVRA_CHAVE": ("CATEGORIA", "SUB-CATEGORIA")
- A palavra-chave é comparada com o histórico/memo do lançamento (sem distinção de maiúsculas)
- Para adicionar nova regra, basta adicionar uma linha seguindo o padrão abaixo
"""

# ---------------------------------------------------------------------------
# REGRAS DE CLASSIFICAÇÃO
# Chave: palavra que aparece no histórico/memo do extrato (case-insensitive)
# Valor: (Categoria, Sub-categoria)
# ---------------------------------------------------------------------------

RULES = {

    # -----------------------------------------------------------------------
    # CUSTOS FIXOS
    # -----------------------------------------------------------------------
    "ENEL":                         ("CUSTOS FIXOS", "ENERGIA"),
    "CAGECE":                       ("CUSTOS FIXOS", "ÁGUA"),
    "CLARO":                        ("CUSTOS FIXOS", "TELEFONE + INTERNET"),
    "TEXNET":                       ("CUSTOS FIXOS", "INTERNET"),
    "TIM":                          ("CUSTOS FIXOS", "RECARGA CELULAR"),
    "GOOGLE":                       ("CUSTOS FIXOS", "SERVIDOR DE E-MAILS"),
    "WIX":                          ("CUSTOS FIXOS", "SERVIDOR DE E-MAILS"),
    "KOMORA":                       ("CUSTOS FIXOS", "ALUGUEL"),
    "CARLOS ALBERTO":               ("CUSTOS FIXOS", "ALUGUEL"),
    "CORPVS":                       ("CUSTOS FIXOS", "MONITORAMENTO ELETRÔNICO"),
    "SETEMAQ":                      ("CUSTOS FIXOS", "ALUGUEL DE EQUIP. DE INFORMÁTICA"),
    "PROCOB":                       ("CUSTOS FIXOS", "SISTEMA DE BUSCA DE DADOS"),
    "WOOKI":                        ("CUSTOS FIXOS", "ASSINATURA SITE CONSULTAS"),
    "CENTERBOX":                    ("CUSTOS FIXOS", "COMPRA DE MANTIMENTOS PARA COPA"),
    "C&E AGUAS":                    ("CUSTOS FIXOS", "GARRAFÕES DE ÁGUA"),
    "C&E ÁGUAS":                    ("CUSTOS FIXOS", "GARRAFÕES DE ÁGUA"),
    "MARIO EMBERG":                 ("CUSTOS FIXOS", "GARRAFÕES DE ÁGUA"),
    "HAPVIDA":                      ("CUSTOS FIXOS", "PLANO DE SAÚDE"),
    "MACKSWEL":                     ("CUSTOS FIXOS", "ASSESSORIA JURÍDICA"),
    "MORORÓ":                       ("CUSTOS FIXOS", "ASSESSORIA JURÍDICA"),
    "DS CONTABILIDADE":             ("CUSTOS FIXOS", "ASSESSORIA CONTÁBIL"),
    "CLIMA FRIO":                   ("CUSTOS FIXOS", "MANUTENÇÃO AR CONDICIONADO"),

    # -----------------------------------------------------------------------
    # DEPTO. PESSOAL
    # -----------------------------------------------------------------------
    "SINDICATO":                    ("DEPTO. PESSOAL", "CONTRIBUIÇÃO ASSISTENCIAL"),
    "FGTS":                         ("DEPTO. PESSOAL", "FGTS"),
    "INSS":                         ("DEPTO. PESSOAL", "INSS E IRRF"),
    "IRRF":                         ("DEPTO. PESSOAL", "INSS E IRRF"),

    # SWILE pode ser Vale Transporte ou Vale Alimentação — diferenciado pelo valor
    # Valores até R$ 500 → Vale Transporte | Acima → Vale Alimentação
    # (lógica especial aplicada no classifier.py)
    "SWILE":                        ("DEPTO. PESSOAL", "VALE TRANSPORTE"),  # padrão; classifier ajusta

    # -----------------------------------------------------------------------
    # DEPTO. COMERCIAL
    # -----------------------------------------------------------------------
    "VIVO":                         ("DEPTO. COMERCIAL", "CELULAR"),
    "COMISSAO":                     ("DEPTO. COMERCIAL", "COMISSÃO - INDICAÇÃO"),
    "COMISSÃO":                     ("DEPTO. COMERCIAL", "COMISSÃO - INDICAÇÃO"),
    "AGENDAS":                      ("DEPTO. COMERCIAL", "AGENDAS"),
    "EXPANSSIVA":                   ("DEPTO. COMERCIAL", "AGENDAS"),
    "MARCIA THAYS":                 ("DEPTO. COMERCIAL", "COMISSÃO - INDICAÇÃO"),
    "HANNAH KAROLINE":              ("DEPTO. COMERCIAL", "COMISSÃO - INDICAÇÃO"),
    "MARIA DO SOCORRO":             ("DEPTO. COMERCIAL", "COMISSÃO - OUTROS TIPOS"),

    # -----------------------------------------------------------------------
    # DEPTO. DE MARKETING
    # -----------------------------------------------------------------------
    "RED PUBLICIDADE":              ("DEPTO. DE MARKETING", "GERENCIAMENTO DE MÍDIAS"),

    # -----------------------------------------------------------------------
    # DEPTO. DE RELACIONAMENTO
    # -----------------------------------------------------------------------
    "PROCOB RELACIONAMENTO":        ("DEPTO. DE RELACIONAMENTO", "SISTEMA DE BUSCA DE DADOS"),

    # -----------------------------------------------------------------------
    # INFORMÁTICA / TI
    # -----------------------------------------------------------------------
    "D'SALLES":                     ("INFORMÁTICA / TI", "SIPAG"),
    "DSALLES":                      ("INFORMÁTICA / TI", "SIPAG"),
    "SALLES LABS":                  ("INFORMÁTICA / TI", "SIPAG"),
    "ARRETADUZ":                    ("INFORMÁTICA / TI", "MANUTENÇÃO DE REDE INTERNA"),
    "MYWAY":                        ("INFORMÁTICA / TI", "HOSPEDAGEM"),
    "MY WAY WEBHOST":               ("INFORMÁTICA / TI", "HOSPEDAGEM"),
    "MYWAY WEBHOST":                ("INFORMÁTICA / TI", "HOSPEDAGEM"),
    "NAGEM":                        ("INFORMÁTICA / TI", "COMPRA DE COMPUTADOR"),

    # -----------------------------------------------------------------------
    # TRIBUTOS E TAXAS
    # -----------------------------------------------------------------------
    "SIMPLES NACIONAL":             ("TRIBUTOS E TAXAS", "SIMPLES NACIONAL"),
    "SIMPLES":                      ("TRIBUTOS E TAXAS", "SIMPLES NACIONAL"),
    "DAS":                          ("TRIBUTOS E TAXAS", "SIMPLES NACIONAL"),

    # -----------------------------------------------------------------------
    # BANCOS (tarifas e serviços bancários)
    # -----------------------------------------------------------------------
    "TARIFA":                       ("BANCOS", "TARIFA BANCÁRIA"),
    "SAQUE":                        ("BANCOS", "TARIFA SAQUE"),
    "TED":                          ("BANCOS", "TARIFA TED"),
    "IOF":                          ("BANCOS", "IOF"),

    # -----------------------------------------------------------------------
    # EMPRÉSTIMO À PJs
    # Débito = empréstimo saindo | Crédito = ressarcimento voltando
    # (lógica crédito/débito aplicada no classifier.py)
    # -----------------------------------------------------------------------
    "PIPA":                         ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "PIPA SERVICOS":                ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "KDM":                          ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "KAIM":                         ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "KAMEDIC":                      ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "ICARAI":                       ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "ICARAÍ":                       ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "CAMPINA":                      ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "FUTURO MED":                   ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    "FUTUROMED":                    ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),

    # -----------------------------------------------------------------------
    # DESPESAS DE PJs (despesas pagas pela empresa em nome das PJs parceiras)
    # -----------------------------------------------------------------------
    "CANUDOS":                      ("DESPESAS DE PJs", "ASSESSORIA CONTÁBIL"),

    # -----------------------------------------------------------------------
    # CAIXA (saques para fundo de caixa físico)
    # -----------------------------------------------------------------------
    "PROVISAO CAIXA":               ("CAIXA", "PROVISÃO PARA CAIXA"),
    "PROVISÃO CAIXA":               ("CAIXA", "PROVISÃO PARA CAIXA"),
    "FUNDO FIXO":                   ("CAIXA", "PROVISÃO PARA CAIXA"),

    # -----------------------------------------------------------------------
    # OUTRAS RECEITAS
    # -----------------------------------------------------------------------
    "APORTE":                       ("OUTRAS RECEITAS", "APORTE PARA INVESTIMENTOS"),
    "RENDIMENTO":                   ("OUTRAS RECEITAS", "RENDIMENTO"),
    "RESGATE":                      ("OUTRAS RECEITAS", "RESGATE"),

    # -----------------------------------------------------------------------
    # OUTRAS DESPESAS
    # -----------------------------------------------------------------------
    "PEDRO FORRO":                  ("OUTRAS DESPESAS", "PRESTAÇÃO DE SERVIÇO"),
    "BRASIL TINTAS":                ("OUTRAS DESPESAS", "MATERIAL DE CONSTRUÇÃO / ELÉTRICO / PINTURA"),
    "MATERIAL":                     ("OUTRAS DESPESAS", "MATERIAL DE ESCRITÓRIO"),

}

# ---------------------------------------------------------------------------
# REGRAS ESPECIAIS
# Lógica que depende do valor ou do tipo (crédito/débito)
# Aplicadas no classifier.py ANTES das regras normais
# ---------------------------------------------------------------------------

SPECIAL_RULES = {

    # SWILE: valor <= 500 → Vale Transporte | valor > 500 → Vale Alimentação
    "SWILE": {
        "type": "value_threshold",
        "threshold": 500.0,
        "below_or_equal": ("DEPTO. PESSOAL", "VALE TRANSPORTE"),
        "above":          ("DEPTO. PESSOAL", "VALE ALIMENTAÇÃO"),
    },

    # Empresas de PJ: crédito = ressarcimento, débito = empréstimo
    "PJ_COMPANIES": {
        "type": "credit_debit",
        "keywords": ["PIPA", "KDM", "KAIM", "KAMEDIC", "ICARAI", "ICARAÍ",
                     "CAMPINA", "FUTURO MED", "FUTUROMED"],
        "if_credit":  ("EMPRÉSTIMO À PJs", "RESSARCIMENTO DE EMPRÉSTIMO A PJs"),
        "if_debit":   ("EMPRÉSTIMO À PJs", "EMPRÉSTIMO A PJs"),
    },

    # Créditos genéricos de PFs/PJs (receita de taxa administrativa)
    "RECEITA_TAXA": {
        "type": "credit_generic",
        "exclude_keywords": ["APORTE", "RENDIMENTO", "RESGATE", "PIPA", "KDM",
                             "KAIM", "KAMEDIC", "ICARAI", "CAMPINA", "FUTURO"],
        "result": ("RECEITAS", "TAXA ADMINISTRATIVA"),
    },
}

# ---------------------------------------------------------------------------
# FALLBACK — quando nenhuma regra bate
# ---------------------------------------------------------------------------

FALLBACK_DEBIT  = ("OUTRAS DESPESAS", "A CLASSIFICAR")
FALLBACK_CREDIT = ("RECEITAS", "A CLASSIFICAR")

# ---------------------------------------------------------------------------
# CATEGORIAS VÁLIDAS (usadas na aba 2025 - relatório sintético)
# ---------------------------------------------------------------------------

ALL_CATEGORIES = [
    "RECEITAS",
    "OUTRAS RECEITAS",
    "CUSTOS FIXOS",
    "BANCOS",
    "DEPTO. PESSOAL",
    "DEPTO. DE RELACIONAMENTO E MARKETING",
    "DEPTO. DE MARKETING",
    "DEPTO. COMERCIAL",
    "TRIBUTOS E TAXAS",
    "INFORMÁTICA / TI",
    "ABERTURA / ADITIVOS / ENCERRAMENTO DE PJs",
    "OUTRAS DESPESAS",
    "EMPRÉSTIMO À PJs",
    "DESPESAS DE PJs",
    "CAIXA",
]

MESES_PT = [
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
]
