import random

from dados.classes import habilidades_desbloqueaveis
from dados.habilidades import habilidades

from sistemas.atributos import (
    distribuir_atributos,
    calcular_vida,
    calcular_mana,
    calcular_ca
)


xp_por_nivel = {
    2: 100,
    3: 250,
    4: 450,
    5: 700
}


def escolher_nova_habilidade(jogador):
    disponiveis = []

    for nome in habilidades_desbloqueaveis[jogador.classe]:
        if nome not in jogador.habilidades:
            disponiveis.append(nome)

    if not disponiveis:
        return

    opcoes = random.sample(
        disponiveis,
        min(3, len(disponiveis))
    )

    while True:
        print("\nESCOLHA UMA NOVA HABILIDADE")

        for numero, nome in enumerate(opcoes, start=1):
            dados = habilidades[nome]

            print(f"\n[{numero}] {nome}")

            if "dano" in dados:
                quantidade, lados = dados["dano"]
                print(f"    Dano: {quantidade}D{lados}")

            if "cura" in dados:
                quantidade, lados = dados["cura"]
                print(f"    Cura: {quantidade}D{lados}")

            if "invocacao" in dados:
                print(f"    Invoca: {dados['invocacao']}")

            if dados.get("mana", 0) > 0:
                print(f"    Mana: {dados['mana']}")

            if dados.get("cooldown", 0) > 0:
                print(f"    Cooldown: {dados['cooldown']}")

            if "efeito" in dados:
                print(f"    Efeito: {dados['efeito']}")

        escolha = input("\nEscolha: ")

        if escolha.isdecimal():
            escolha = int(escolha)

            if 1 <= escolha <= len(opcoes):
                nova_habilidade = opcoes[escolha - 1]

                jogador.habilidades.append(nova_habilidade)

                print(f"\nVocê aprendeu {nova_habilidade}!")

                return

        print("Opção inválida!")


def subir_nivel(jogador):
    jogador.nivel += 1

    print("\n" + "=" * 60)
    print("SUBIU DE NÍVEL!".center(60))
    print("=" * 60)

    print(f"Você alcançou o nível {jogador.nivel}!")

    jogador.atributos = distribuir_atributos(
        jogador.atributos,
        pontos=3,
        limite=20
    )

    escolher_nova_habilidade(jogador)

    jogador.recalcular_atributos_derivados()

    jogador.vida = jogador.vida_maxima
    jogador.mana = jogador.mana_maxima

    print("\nSua vida e mana foram completamente restauradas!")


def verificar_nivel(jogador):
    while jogador.nivel < 5:
        proximo_nivel = jogador.nivel + 1

        xp_necessaria = xp_por_nivel[proximo_nivel]

        if jogador.xp >= xp_necessaria:
            subir_nivel(jogador)

        else:
            break
