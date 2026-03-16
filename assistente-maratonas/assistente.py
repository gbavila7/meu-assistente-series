import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")


class AssistenteMaratonas:
    def __init__(self):
        self.api_key = API_KEY
        self.url_base = "http://www.omdbapi.com/"

    def buscar_serie(self, nome_da_serie):
        params = {
            "apikey": self.api_key,
            "t": nome_da_serie
        }

        try:
            resposta = requests.get(self.url_base, params=params, timeout=10)
            dados = resposta.json()

            if dados.get("Response") == "False":
                mensagem = dados.get("Error", "Erro desconhecido.")

                if "api key" in mensagem.lower() or "invalid" in mensagem.lower():
                    return {
                        "titulo": nome_da_serie,
                        "erro": "Falha de autenticação da API."
                    }

                return {
                    "titulo": nome_da_serie,
                    "erro": "Série não encontrada."
                }

            return {
                "titulo": dados.get("Title"),
                "ano": dados.get("Year"),
                "nota": dados.get("imdbRating")
            }

        except requests.exceptions.RequestException:
            return {
                "titulo": nome_da_serie,
                "erro": "Falha de conexão com a API."
            }

    def buscar_series_favoritas(self):
        minha_lista = ["Breaking Bad", "Naruto", "Round 6", "SerieQueNaoExiste"]

        resultados_finais = []

        for serie in minha_lista:
            resultado = self.buscar_serie(serie)
            resultados_finais.append(resultado)

        return resultados_finais