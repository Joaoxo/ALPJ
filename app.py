from flask import Flask, render_template, request, redirect
import json
from datetime import datetime 
from os.path import abspath,dirname,join


endereco = dirname (abspath(__file__))
dadoscaminho = join(endereco,"dados.json")

app = Flask(__name__)

# Carregar dados
def carregar_dados():
    try:
        with open(dadoscaminho, "r") as f:
            return json.load(f)
    except:
        return {}

# Salvar dados
def salvar_dados(dados): 
    with open(dadoscaminho, "w") as f:
        json.dump(dados, f, indent=4)

@app.route("/")
def home():
    dados = carregar_dados()
    return render_template("index.html", dados=dados)

@app.route("/add", methods=["POST"])
def add():
    dados = carregar_dados()

    nome = request.form["nome"]
    cor = request.form["cor"]

    novo_id = str(len(dados) + 1)

    dados[novo_id] = {
        "nome": nome,
        "numero": int(novo_id),
        "data": datetime.now().strftime("%d/%m/%Y"),
        "cor": cor
    }

    salvar_dados(dados)
    return redirect("/")
if __name__ == "__main__":
    app.run()