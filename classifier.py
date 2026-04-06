"""Classificador de lançamentos bancários usando regras do rules.py."""

from rules import RULES, SPECIAL_RULES, FALLBACK_DEBIT, FALLBACK_CREDIT


def classify(transacao: dict) -> dict:
    """Classifica uma transação e adiciona campos 'categoria' e 'subcategoria'.

    Ordem de aplicação:
    1. SPECIAL_RULES (valor threshold, crédito/débito PJ, crédito genérico)
    2. RULES (match por palavra-chave)
    3. FALLBACK
    """
    descricao = transacao["descricao"].upper()
    valor = abs(transacao["valor"])
    is_credit = transacao["tipo"] == "C"

    # --- SPECIAL RULE: SWILE (threshold de valor) ---
    swile_rule = SPECIAL_RULES["SWILE"]
    if "SWILE" in descricao:
        if valor <= swile_rule["threshold"]:
            cat, sub = swile_rule["below_or_equal"]
        else:
            cat, sub = swile_rule["above"]
        return {**transacao, "categoria": cat, "subcategoria": sub}

    # --- SPECIAL RULE: PJ_COMPANIES (crédito = ressarcimento, débito = empréstimo) ---
    pj_rule = SPECIAL_RULES["PJ_COMPANIES"]
    for kw in pj_rule["keywords"]:
        if kw in descricao:
            if is_credit:
                cat, sub = pj_rule["if_credit"]
            else:
                cat, sub = pj_rule["if_debit"]
            return {**transacao, "categoria": cat, "subcategoria": sub}

    # --- SPECIAL RULE: RECEITA_TAXA (créditos genéricos) ---
    taxa_rule = SPECIAL_RULES["RECEITA_TAXA"]
    if is_credit:
        excluded = any(kw in descricao for kw in taxa_rule["exclude_keywords"])
        if not excluded:
            # Verifica se não casa com nenhuma regra normal antes de aplicar
            matched_normal = False
            for keyword in RULES:
                if keyword.upper() in descricao:
                    matched_normal = True
                    break
            if not matched_normal:
                cat, sub = taxa_rule["result"]
                return {**transacao, "categoria": cat, "subcategoria": sub}

    # --- RULES normais (match por palavra-chave, mais longa primeiro) ---
    sorted_keys = sorted(RULES.keys(), key=len, reverse=True)
    for keyword in sorted_keys:
        if keyword.upper() in descricao:
            cat, sub = RULES[keyword]
            return {**transacao, "categoria": cat, "subcategoria": sub}

    # --- FALLBACK ---
    if is_credit:
        cat, sub = FALLBACK_CREDIT
    else:
        cat, sub = FALLBACK_DEBIT

    return {**transacao, "categoria": cat, "subcategoria": sub}


def classify_all(transacoes: list[dict]) -> list[dict]:
    """Classifica uma lista de transações."""
    return [classify(t) for t in transacoes]
