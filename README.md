# Conciliação Bancária — Organiza Relacionamento

Automação de conciliação bancária para extratos do **Banco Inter**.

## Instalação

```bash
pip install -r requirements.txt
```

## Uso

```bash
python main.py --input extrato.ofx --mes 3 --ano 2025 --output saida.xlsx
```

### Argumentos

| Argumento  | Obrigatório | Descrição                                     |
|------------|-------------|-----------------------------------------------|
| `--input`  | Sim         | Caminho do extrato (.ofx ou .pdf)             |
| `--mes`    | Sim         | Mês de referência (1-12)                      |
| `--ano`    | Sim         | Ano de referência (ex: 2025)                  |
| `--output` | Não         | Caminho do .xlsx de saída (gerado automaticamente se omitido) |

## Estrutura do projeto

```
automacao-conciliacao/
  main.py              # CLI principal
  rules.py             # Regras de classificação
  classifier.py        # Motor de classificação
  xlsx_generator.py    # Gerador de planilha
  parsers/
    ofx_parser.py      # Parser de arquivos OFX
    pdf_parser.py      # Parser de extratos PDF
  requirements.txt
```

## Planilha gerada

A planilha contém 3 abas:

1. **Mês atual** - Lançamentos detalhados com classificação
2. **Ano (Sintético)** - Resumo por categoria e mês
3. **Empréstimos a PJs** - Controle de empréstimos e ressarcimentos

## Personalizando regras

Edite o arquivo `rules.py` para adicionar/alterar regras de classificação.
