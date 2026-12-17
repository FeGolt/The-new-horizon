import random


def rolar_dado(lados):
    return random.randint(1, lados)


def rolar_d20():
    return rolar_dado(20)


def rolar_dano(quantidade, lados):
    total = 0

    for _ in range(quantidade):
        total += rolar_dado(lados)

    return total


def teste_atributo(modificador, dificuldade):
    resultado = rolar_d20()
    total = resultado + modificador

    sucesso = total >= dificuldade

    return resultado, total, sucesso