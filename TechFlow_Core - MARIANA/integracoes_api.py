
import json
from urllib.request import urlopen
from urllib.error import URLError, HTTPError


def consultar_cep(cep):
    """Consulta um endereço na API ViaCEP."""

    cep = "".join(caractere for caractere in cep if caractere.isdigit())

    if len(cep) != 8:
        print("Erro: o CEP deve conter 8 números.")
        return None

    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = None

    try:
        resposta = urlopen(url, timeout=10)
        dados = json.loads(resposta.read().decode("utf-8"))

        if dados.get("erro"):
            print("Erro: CEP não encontrado.")
            return None

        return dados

    except (HTTPError, URLError, TimeoutError, ValueError) as erro:
        print("Não foi possível consultar o CEP:", erro)
        return None

    finally:
        if resposta is not None:
            resposta.close()


def consultar_cotacao_dolar():
    """Consulta a cotação atual do dólar em reais."""

    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

    try:
        with urlopen(url, timeout=10) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        cotacao = dados["USDBRL"]

        return {
            "valor": float(cotacao["bid"]),
            "data": cotacao["create_date"]
        }

    except (HTTPError, URLError, TimeoutError, ValueError, KeyError) as erro:
        print("Erro ao consultar a cotação:", erro)
        return None


if __name__ == "__main__":
    resultado_cep = consultar_cep("01001000")
    print("Resultado do CEP:", resultado_cep)

    resultado_dolar = consultar_cotacao_dolar()
    print("Cotação do dólar:", resultado_dolar)
