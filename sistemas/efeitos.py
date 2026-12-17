efeitos = {
    "queimadura": {
        "dano": 3,
        "duracao": 3
    },

    "envenenamento": {
        "dano": 2,
        "duracao": 4
    },

    "sangramento": {
        "dano": 2,
        "duracao": 3
    }
}


def aplicar_efeito(alvo, nome_efeito):
    dados = efeitos[nome_efeito]

    for efeito in alvo.efeitos:
        if efeito["nome"] == nome_efeito:
            efeito["duracao"] = dados["duracao"]

            print(f"{nome_efeito.capitalize()} foi renovado!")

            return

    alvo.efeitos.append({
        "nome": nome_efeito,
        "dano": dados["dano"],
        "duracao": dados["duracao"]
    })

    print(f"{alvo.nome} sofreu {nome_efeito}!")


def processar_efeitos(alvo):
    for efeito in alvo.efeitos.copy():

        alvo.receber_dano(efeito["dano"])

        print(
            f"{alvo.nome} recebeu {efeito['dano']} "
            f"de dano por {efeito['nome']}!"
        )

        efeito["duracao"] -= 1

        if efeito["duracao"] <= 0:
            alvo.efeitos.remove(efeito)

            print(f"O efeito {efeito['nome']} terminou!")

        if not alvo.esta_vivo():
            break