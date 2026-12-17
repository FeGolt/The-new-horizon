from dados.racas import racas
from dados.classes import classes
from modelos.personagem import Personagem
from sistemas.atributos import gerar_atributos, distribuir_atributos

def escolher_raca():
    lista_racas = list(racas)

    while True:
        print("=" * 60)
        print("ESCOLHA SUA RAÇA".center(60))
        print("=" * 60)

        for numero, raca in enumerate(lista_racas, start=1):
            print(f"[{numero}] {raca}")

        escolha = input("\nEscolha uma raça: ")

        if escolha.isdigit():
            escolha = int(escolha)

            if 1 <= escolha <= len(lista_racas):
                raca_escolhida = lista_racas[escolha - 1]

                print(f"\nVocê escolheu: {raca_escolhida}")

                return raca_escolhida

        print("\nOpção inválida. Tente novamente.\n")


def escolher_classe():
    lista_classes = list(classes)

    while True:
        print("=" * 60)
        print("ESCOLHA SUA CLASSE".center(60))
        print("=" * 60)

        for numero, classe in enumerate(lista_classes, start=1):
            print(f"[{numero}] {classe}")
            print(f"    {classes[classe]['descricao']}")

        escolha = input("\nEscolha uma classe: ")

        if escolha.isdigit():
            escolha = int(escolha)

            if 1 <= escolha <= len(lista_classes):
                classe_escolhida = lista_classes[escolha - 1]

                print(f"\nVocê escolheu: {classe_escolhida}")

                return classe_escolhida

        print("\nOpção inválida. Tente novamente.\n")

def escolher_nome():
    while True:
        nome = input("Digite o nome do seu personagem: ").strip()

        if nome != "":
            return nome

        print("O nome não pode estar vazio!")

def criar_personagem():
    nome = escolher_nome()
    raca = escolher_raca()
    classe = escolher_classe()

    atributos = gerar_atributos(raca)
    atributos = distribuir_atributos(atributos)

    jogador = Personagem(nome, raca, classe, atributos)

    print("\nPersonagem criado com sucesso!")

    jogador.exibir_ficha()

    return jogador