from dados.racas import racas


def gerar_atributos(raca):
    atributos = {
        "forca": 10,
        "constituicao": 10,
        "agilidade": 10,
        "inteligencia": 10,
        "sabedoria": 10,
        "carisma": 10
    }

    for atributo in atributos:
        atributos[atributo] += racas[raca][atributo]

    return atributos

def exibir_atributos(atributos):
    print("=" * 60)
    print("ATRIBUTOS DO PERSONAGEM".center(60))
    print("=" * 60)

    for atributo, valor in atributos.items():
        print(f"{atributo.capitalize()}: {valor}")

def distribuir_atributos(atributos, pontos=10, limite=18):
    lista_atributos = list(atributos)

    while pontos > 0:
        print("=" * 60)
        print("DISTRIBUIÇÃO DE ATRIBUTOS".center(60))
        print("=" * 60)

        print(f"\nPontos disponíveis: {pontos}\n")

        for numero, atributo in enumerate(lista_atributos, start=1):
            print(f"[{numero}] {atributo.capitalize()}: {atributos[atributo]}")

        escolha = input("\nEscolha um atributo: ")

        if not escolha.isdigit():
            print("Opção inválida!")
            continue

        escolha = int(escolha)

        if escolha < 1 or escolha > len(lista_atributos):
            print("Atributo inválido!")
            continue

        atributo_escolhido = lista_atributos[escolha - 1]

        if atributos[atributo_escolhido] >= limite:
            print(f"Esse atributo já atingiu o limite de {limite}!")
            continue

        atributos[atributo_escolhido] += 1
        pontos -= 1

        print(f"\nVocê aumentou {atributo_escolhido} em 1 ponto!")

    print("\nTodos os pontos foram distribuídos!")

    return atributos


def calcular_modificador(valor):
    return (valor - 10) // 2

def calcular_vida(atributos, nivel):
    vida = 20 + atributos["constituicao"] + (nivel - 1) * 5

    return vida

def calcular_mana(atributos, nivel):
    mana = atributos["inteligencia"] + atributos["sabedoria"] + (nivel - 1) * 3

    return mana

def calcular_ca(atributos, bonus_armadura=0, bonus_escudo=0):
    modificador_agilidade = calcular_modificador(atributos["agilidade"])

    ca = 10 + modificador_agilidade + bonus_armadura + bonus_escudo

    return ca