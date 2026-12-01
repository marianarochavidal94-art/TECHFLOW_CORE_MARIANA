
from integracoes_api import consultar_cotacao_dolar

demandas = []


def cadastrar_demanda():
    id_demanda = input("Digite o ID: ").strip()
    titulo = input("Digite o título: ").strip()
    solicitante = input("Digite o solicitante: ").strip()
    prioridade = input("Digite a prioridade: ").strip().lower()
    cep = input("Digite o CEP: ").strip()
    cidade = input("Digite a cidade: ").strip()
    valor = input("Digite o valor estimado em reais: ").strip()

    if not all([id_demanda, titulo, solicitante, prioridade,
                cep, cidade, valor]):
        print("Erro: todos os campos são obrigatórios!")
        return

    if prioridade not in ("alta", "media", "baixa"):
        print("Erro: prioridade deve ser alta, media ou baixa!")
        return

    if not cep.isdigit() or len(cep) != 8:
        print("Erro: o CEP deve conter exatamente 8 números!")
        return

    try:
        valor = float(valor.replace(",", "."))
        if valor < 0:
            print("Erro: o valor não pode ser negativo!")
            return
    except ValueError:
        print("Erro: informe um valor numérico válido!")
        return

    for demanda in demandas:
        if demanda["id"] == id_demanda:
            print("Erro: ID já cadastrado!")
            return

    valor_dolar = None
    cotacao = consultar_cotacao_dolar()

    if cotacao:
        valor_dolar = valor / cotacao["valor"]

    nova_demanda = {
        "id": id_demanda,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "valor_estimado_brl": valor,
        "valor_estimado_usd": valor_dolar,
        "status": "Aberta"
    }

    demandas.append(nova_demanda)
    print("Demanda cadastrada com sucesso!")

    if valor_dolar is not None:
        print(f"Valor em dólar: US$ {valor_dolar:.2f}")
    else:
        print("Cotação indisponível. O valor em reais foi salvo.")


def exibir_demanda(demanda):
    print("--------------------")
    print("ID:", demanda["id"])
    print("Título:", demanda["titulo"])
    print("Solicitante:", demanda["solicitante"])
    print("Prioridade:", demanda["prioridade"])
    print("CEP:", demanda["cep"])
    print("Cidade:", demanda["cidade"])
    print(f'Valor em reais: R$ {demanda["valor_estimado_brl"]:.2f}')

    if demanda["valor_estimado_usd"] is not None:
        print(f'Valor em dólar: US$ {demanda["valor_estimado_usd"]:.2f}')
    else:
        print("Valor em dólar: cotação indisponível")

    print("Status:", demanda["status"])


def listar_demandas():
    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    for demanda in demandas:
        exibir_demanda(demanda)


def filtrar_por_prioridade():
    prioridade_busca = input(
        "Digite a prioridade (alta, media ou baixa): "
    ).strip().lower()

    if prioridade_busca not in ("alta", "media", "baixa"):
        print("Prioridade inválida!")
        return

    encontradas = [
        demanda for demanda in demandas
        if demanda["prioridade"] == prioridade_busca
    ]

    if not encontradas:
        print("Nenhuma demanda encontrada nessa prioridade.")
        return

    for demanda in encontradas:
        exibir_demanda(demanda)


def pesquisar_demanda():
    id_busca = input("Digite o ID da demanda: ")

    for demanda in demandas:
        if demanda["id"] == id_busca:
            print("Demanda encontrada!")
            exibir_demanda(demanda)
            return

    print("Demanda não encontrada.")


def atualizar_status():
    id_busca = input("Digite o ID da demanda: ")

    for demanda in demandas:
        if demanda["id"] == id_busca:
            novo_status = input("Digite o novo status: ").strip()

            if not novo_status:
                print("Erro: o status não pode ficar vazio!")
                return

            demanda["status"] = novo_status
            print("Status atualizado com sucesso!")
            return

    print("Demanda não encontrada.")


def excluir_demanda():
    id_busca = input("Digite o ID da demanda que deseja excluir: ")

    for demanda in demandas:
        if demanda["id"] == id_busca:
            demandas.remove(demanda)
            print("Demanda excluída com sucesso!")
            return

    print("Demanda não encontrada.")


def menu():
    try:
        while True:
            print("\n===== TECHFLOW CORE =====")
            print("1 - Cadastrar demanda")
            print("2 - Listar demandas")
            print("3 - Pesquisar demanda")
            print("4 - Atualizar status")
            print("5 - Excluir demanda")
            print("6 - Filtrar por prioridade")
            print("0 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                cadastrar_demanda()
            elif opcao == "2":
                listar_demandas()
            elif opcao == "3":
                pesquisar_demanda()
            elif opcao == "4":
                atualizar_status()
            elif opcao == "5":
                excluir_demanda()
            elif opcao == "6":
                filtrar_por_prioridade()
            elif opcao == "0":
                print("Encerrando o TechFlow Core...")
                break
            else:
                print("Opção inválida!")

    except (KeyboardInterrupt, EOFError):
        print("\nExecução interrompida pelo usuário.")

    finally:
        print("Finalizando o menu do TechFlow Core.")


if __name__ == "__main__":
    menu()
