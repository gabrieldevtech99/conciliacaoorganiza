"""Parser de arquivos OFX (Open Financial Exchange) do Banco Inter."""

from datetime import datetime
from ofxparse import OfxParser


def parse_ofx(filepath: str) -> list[dict]:
    """Lê arquivo .ofx e retorna lista de transações padronizadas.

    Cada transação é um dict com:
        - data: datetime.date
        - descricao: str (memo/histórico)
        - valor: float (positivo = crédito, negativo = débito)
        - tipo: str ("C" ou "D")
    """
    with open(filepath, "rb") as f:
        ofx = OfxParser.parse(f)

    transacoes = []
    for account in ([ofx.account] if not isinstance(ofx.account, list) else ofx.account):
        for txn in account.statement.transactions:
            valor = float(txn.amount)
            transacoes.append({
                "data": txn.date.date() if isinstance(txn.date, datetime) else txn.date,
                "descricao": (txn.memo or txn.payee or "").strip(),
                "valor": valor,
                "tipo": "C" if valor >= 0 else "D",
            })

    transacoes.sort(key=lambda t: t["data"])
    return transacoes
