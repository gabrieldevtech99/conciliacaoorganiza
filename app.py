"""Interface web Flask para conciliação bancária."""

import os
import sys
import tempfile
import uuid
from datetime import datetime

from flask import Flask, render_template, request, send_file, flash, redirect, url_for

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from classifier import classify_all
from xlsx_generator import generate_xlsx
from rules import MESES_PT

app = Flask(__name__)
app.secret_key = os.urandom(24)

UPLOAD_FOLDER = os.path.join(tempfile.gettempdir(), "conciliacao_uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"ofx", "pdf"}


def _allowed(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET"])
def index():
    now = datetime.now()
    return render_template("index.html", meses=MESES_PT,
                           mes_atual=now.month, ano_atual=now.year)


@app.route("/processar", methods=["POST"])
def processar():
    # --- Validações ---
    file = request.files.get("arquivo")
    if not file or file.filename == "":
        flash("Selecione um arquivo OFX ou PDF.", "error")
        return redirect(url_for("index"))

    if not _allowed(file.filename):
        flash("Formato não suportado. Use .ofx ou .pdf.", "error")
        return redirect(url_for("index"))

    mes = request.form.get("mes", type=int)
    ano = request.form.get("ano", type=int)
    if not mes or not ano or mes < 1 or mes > 12:
        flash("Mês ou ano inválido.", "error")
        return redirect(url_for("index"))

    # --- Salva upload temporário ---
    ext = file.filename.rsplit(".", 1)[1].lower()
    tmp_input = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4().hex}.{ext}")
    file.save(tmp_input)

    try:
        # --- Parse ---
        if ext == "ofx":
            from parsers.ofx_parser import parse_ofx
            transacoes = parse_ofx(tmp_input)
        else:
            from parsers.pdf_parser import parse_pdf
            transacoes = parse_pdf(tmp_input)

        if not transacoes:
            flash("Nenhum lançamento encontrado no arquivo. Verifique o formato.", "error")
            return redirect(url_for("index"))

        # --- Classificar ---
        transacoes = classify_all(transacoes)

        # --- Gerar XLSX ---
        nome_mes = MESES_PT[mes - 1]
        output_name = f"Conciliacao_{nome_mes}_{ano}.xlsx"
        tmp_output = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4().hex}.xlsx")
        generate_xlsx(transacoes, mes, ano, tmp_output)

        return send_file(tmp_output, as_attachment=True, download_name=output_name,
                         mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    except Exception as e:
        flash(f"Erro ao processar: {e}", "error")
        return redirect(url_for("index"))

    finally:
        if os.path.exists(tmp_input):
            os.remove(tmp_input)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
