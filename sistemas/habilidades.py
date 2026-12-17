from dados.habilidades import habilidades
from sistemas.dados import rolar_d20, rolar_dano
from sistemas.efeitos import aplicar_efeito
from dados.invocacoes import criar_invocacao
from dados.equipamentos import equipamentos
def usar_habilidade(jogador, nome, alvo=None):
    habilidade = habilidades[nome]

    custo_mana = habilidade.get("mana", 0)
    cooldown = habilidade.get("cooldown", 0)

    if not jogador.habilidade_disponivel(nome):
        print("Essa habilidade ainda está em cooldown!")

        return False

    if jogador.mana < custo_mana:
        print("Mana insuficiente!")

        return False

    if "invocacao" in habilidade:
        if jogador.invocacao is not None:
            if jogador.invocacao.esta_vivo():
                print("Você já possui uma criatura invocada!")
                return False
        jogador.gastar_mana(custo_mana)

        jogador.invocacao = criar_invocacao(
            habilidade["invocacao"]
        )

        print(f"\nVocê invocou {jogador.invocacao.nome}!")

        return True        

    if "dano" in habilidade and alvo is None:
        print("Selecione um alvo!")

        return False

    jogador.gastar_mana(custo_mana)

    if cooldown > 0:
        jogador.ativar_cooldown(nome, cooldown)

    print(f"\n{jogador.nome} utilizou {nome}!")

    if "cura" in habilidade:
        quantidade, lados = habilidade["cura"]

        modificador = jogador.modificador(
            habilidade["atributo"]
        )

        cura = max(1, rolar_dano(quantidade, lados) + modificador)

        jogador.recuperar_vida(cura)

        print(f"Vida: {jogador.vida}/{jogador.vida_maxima}")

        return True

    atributo = habilidade["atributo"]
    dados_arma = None
    if habilidade.get("tipo") == "basico" and jogador.equipamentos.get("arma"):
        dados_arma = equipamentos[jogador.equipamentos["arma"]]
        atributo = dados_arma["atributo"]

    modificador = jogador.modificador(atributo)

    bonus_acerto = habilidade.get("bonus_acerto", 0)

    dado = rolar_d20()

    resultado = dado + modificador + bonus_acerto

    print(f"D20: {dado}")
    print(f"Resultado: {resultado}")
    print(f"CA do alvo: {alvo.ca}")

    if dado == 1:
        print("Falha crítica!")

        return True

    if dado != 20 and resultado < alvo.ca:
        print("O ataque errou!")

        return True

    quantidade, lados = dados_arma["dano"] if dados_arma else habilidade["dano"]

    if dado == 20:
        quantidade *= 2

        print("ACERTO CRÍTICO!")

    dano = max(
        1,
        rolar_dano(quantidade, lados) + modificador
    )

    alvo.receber_dano(dano)

    print(f"Dano causado: {dano}")

    if alvo.esta_vivo():
        if "efeito" in habilidade:
            aplicar_efeito(alvo, habilidade["efeito"])

    else:
        print(f"{alvo.nome} foi derrotado!")

    return True
