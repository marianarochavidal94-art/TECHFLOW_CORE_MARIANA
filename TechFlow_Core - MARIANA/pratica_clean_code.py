PRAZO_ALTA = 2
PRAZO_MEDIA = 5
PRAZO_BAIXA = 10


def calcular_prazo(prioridade, dias):
    if prioridade == "alta":
        prazo_dias = PRAZO_ALTA
    elif prioridade == "media":
        prazo_dias = PRAZO_MEDIA
    else:
        prazo_dias = PRAZO_BAIXA

    print("Prioridade:", prioridade)
    print("Prazo:", prazo_dias, "dias")

    for dia in range(1, prazo_dias + 1):
        print("Dia:", dia)


calcular_prazo("alta", 2)
calcular_prazo("media", 3)
calcular_prazo("baixa", 4)