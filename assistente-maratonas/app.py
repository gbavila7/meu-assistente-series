from flask import Flask, jsonify
from assistente import AssistenteMaratonas

app = Flask(__name__)


@app.route("/")
def home():
    assistente = AssistenteMaratonas()
    resultados = assistente.buscar_series_favoritas()
    return jsonify(resultados)


if __name__ == "__main__":
    app.run(debug=True) 