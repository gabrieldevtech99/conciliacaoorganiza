"""Parser de extratos bancários em PDF (Banco Inter)."""

import re
from datetime import datetime

import pdfplumber


# Padrão típico de linha do extrato Inter:
# DD/MM/AAAA  DESCRIÇÃO  -1.234,56  ou  1.234,56
_LINE_RE = re.compile(
    r"(\d{2}/\d{2}/\d{4})\s+"   # data
    r"(.+?)\s+"                  # descrição
    r"(-?\s*[\d.,]+)\s*$"        # valor (pode ter sinal negativo)
)


def _parse_valor(txt: str) -> float:
    """Converte '1.234,56' ou '-1.234,56' para float."""
    txt = txt.replace(" ", "").replace(".", "").replace(",", ".")
    return float(txt)


def parse_pdf(filepath: str) -> list[dict]:
    """Lê extrato PDF e retorna lista de transações padronizadas."""
    transacoes = []

    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            for line in text.split("\n"):
                m = _LINE_RE.search(line.strip())
                if not m:
                    continue
                data_str, descricao, valor_str = m.groups()
                try:
                    data = datetime.strptime(data_str, "%d/%m/%Y").date()
                except ValueError:
                    continue
                valor = _parse_valor(valor_str)
                transacoes.append({
                    "data": data,
                    "descricao": descricao.strip(),
                    "valor": valor,
                    "tipo": "C" if valor >= 0 else "D",
                })

    transacoes.sort(key=lambda t: t["data"])
    return transacoes
