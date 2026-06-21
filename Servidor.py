from flask import Flask, jsonify

app = Flask(__name__)

dados = {
    "vaga_01": "ocupada",
    "vaga_02": "livre",
    "vaga_03": "livre"
}

@app.route("/vagas")
def vagas():
    return jsonify(dados)

if __name__ == "__main__":
    app.run(debug=True)
