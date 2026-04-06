"""CLI principal para conciliação bancária — Organiza Relacionamento."""

import os
import sys

import click
from colorama import Fore, Style, init

from classifier import classify_all
from xlsx_generator import generate_xlsx
from rules import MESES_PT

init(autoreset=True)


@click.command()
@click.option("--input", "input_path", required=True,
              help="Caminho do arquivo de extrato (.ofx ou .pdf)")
@click.option("--mes", required=True, type=int,
              help="Mês de referência (1-12)")
@click.option("--ano", required=True, type=int,
              help="Ano de referência (ex: 2025)")
@click.option("--output", "output_path", default=None,
              help="Caminho do arquivo .xlsx de saída (opcional)")
def main(input_path, mes, ano, output_path):
    """Conciliação bancária automática — Organiza Relacionamento / Banco Inter."""

    if not os.path.isfile(input_path):
        click.echo(f"{Fore.RED}Erro: arquivo não encontrado: {input_path}{Style.RESET_ALL}")
        sys.exit(1)

    ext = os.path.splitext(input_path)[1].lower()

    # --- Parse ---
    click.echo(f"{Fore.CYAN}Lendo extrato: {input_path}{Style.RESET_ALL}")

    if ext == ".ofx":
        from parsers.ofx_parser import parse_ofx
        transacoes = parse_ofx(input_path)
    elif ext == ".pdf":
        from parsers.pdf_parser import parse_pdf
        transacoes = parse_pdf(input_path)
    else:
        click.echo(f"{Fore.RED}Formato não suportado: {ext}. Use .ofx ou .pdf{Style.RESET_ALL}")
        sys.exit(1)

    click.echo(f"  {Fore.GREEN}{len(transacoes)} lançamentos encontrados{Style.RESET_ALL}")

    # --- Classificação ---
    click.echo(f"{Fore.CYAN}Classificando lançamentos...{Style.RESET_ALL}")
    transacoes = classify_all(transacoes)

    classificados = sum(1 for t in transacoes if t["subcategoria"] != "A CLASSIFICAR")
    click.echo(f"  {Fore.GREEN}{classificados}/{len(transacoes)} classificados automaticamente{Style.RESET_ALL}")

    # --- Geração do XLSX ---
    if output_path is None:
        nome_mes = MESES_PT[mes - 1]
        output_path = f"Conciliacao_{nome_mes}_{ano}.xlsx"

    click.echo(f"{Fore.CYAN}Gerando planilha: {output_path}{Style.RESET_ALL}")
    generate_xlsx(transacoes, mes, ano, output_path)
    click.echo(f"{Fore.GREEN}Planilha gerada com sucesso: {output_path}{Style.RESET_ALL}")


if __name__ == "__main__":
    main()
