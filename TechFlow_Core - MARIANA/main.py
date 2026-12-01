from utils import (
    limpar_tela,
    exibir_cabecalho,
    validar_texto,
    validar_prioridade,
    formatar_cep
)

from gerenciador_demandas import menu


def main():
    limpar_tela()
    exibir_cabecalho("TECHFLOW CORE")
    menu()


if __name__ == "__main__":
    main()