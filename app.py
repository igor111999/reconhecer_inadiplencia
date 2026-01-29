from flask import Flask
from flask import request, jsonify, render_template
from models import Formulario


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/receber", methods=["POST"])
def receber():
    dados = request.get_json()

    Formulario.criar(dados)

    return jsonify({"status": "salvo com sucesso"})


@app.route("/listar")
def listar():
    dados = Formulario.listar()
    return jsonify(dados)


if __name__ == "__main__":
    app.run(debug=True)
