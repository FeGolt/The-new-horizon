import random

from sistemas.dados import rolar_d20, rolar_dano
from sistemas.atributos import calcular_modificador
from dados.habilidades import habilidades
from sistemas.habilidades import usar_habilidade
from sistemas.efeitos import processar_efeitos
from sistemas.progressao import verificar_nivel
from sistemas.dados import teste_atributo
from sistemas.inventario import usar_consumivel, adicionar_item


def calcular_iniciativa(jogador, inimigos):
    participantes = []

    iniciativa_jogador = rolar_d20() + jogador.modificador("agilidade")

    participantes.append((iniciativa_jogador, jogador))

    for inimigo in inimigos:
        modificador = calcular_modificador(inimigo.agilidade)

        iniciativa = rolar_d20() + modificador

        participantes.append((iniciativa, inimigo))

    participantes.sort(
        key=lambda participante: participante[0],
        reverse=True
    )

    print("\nORDEM DE INICIATIVA")

    for iniciativa, participante in participantes:
        print(f"{participante.nome}: {iniciativa}")

    return participantes


def exibir_combate(jogador, inimigos, rodada):
    print("\n" + "=" * 60)
    print(f"RODADA {rodada}".center(60))
    print("=" * 60)

    print(f"\n{jogador.nome} - {jogador.classe}")
    print(f"Vida: {jogador.vida}/{jogador.vida_maxima}")
    print(f"Mana: {jogador.mana}/{jogador.mana_maxima}")
    print(f"CA: {jogador.ca}")

    if jogador.invocacao is not None:
        if jogador.invocacao.esta_vivo():
            print("\nALIADO INVOCADO")
            print(jogador.invocacao.nome)

            print(
                f"Vida: {jogador.invocacao.vida}/"
                f"{jogador.invocacao.vida_maxima}"
            )

            print(f"CA: {jogador.invocacao.ca}")

    print("\nINIMIGOS")

    for inimigo in inimigos:
        if inimigo.esta_vivo():
            print(f"\n{inimigo.nome}")
            print(f"Vida: {inimigo.vida}/{inimigo.vida_maxima}")
            print(f"CA: {inimigo.ca}")


def escolher_alvo(inimigos):
    alvos = []

    for inimigo in inimigos:
        if inimigo.esta_vivo():
            alvos.append(inimigo)

    while True:
        print("\nESCOLHA SEU ALVO")

        for numero, inimigo in enumerate(alvos, start=1):
            print(
                f"[{numero}] {inimigo.nome} "
                f"- HP: {inimigo.vida}/{inimigo.vida_maxima}"
            )

        escolha = input("\nAlvo: ")

        if escolha.isdecimal():
            escolha = int(escolha)

            if 1 <= escolha <= len(alvos):
                return alvos[escolha - 1]

        print("Alvo inválido!")


def ataque_inimigo(inimigo, alvo):
    dado = rolar_d20()

    bonus = inimigo.bonus_ataque
    if getattr(inimigo, "ataque_reduzido", 0):
        bonus -= inimigo.ataque_reduzido
        inimigo.ataque_reduzido = 0
    resultado = dado + bonus

    print(f"\n{inimigo.nome} atacou {alvo.nome}!")
    print(f"D20: {dado}")
    print(f"Resultado: {resultado}")

    if dado == 1:
        print("O inimigo sofreu uma falha crítica!")
        return

    if dado == 20:
        dano = inimigo.dano * 2

        print("ACERTO CRÍTICO DO INIMIGO!")

    elif resultado >= alvo.ca:
        dano = inimigo.dano

        print("O inimigo acertou o ataque!")

    else:
        print("O inimigo errou o ataque!")
        return

    alvo.receber_dano(dano)

    print(f"Dano recebido: {dano}")
    print(f"Vida restante: {alvo.vida}/{alvo.vida_maxima}")

    if not alvo.esta_vivo():
        print(f"{alvo.nome} foi derrotado!")


def menu_ataques(jogador, inimigos):
    while True:
        print("\nHABILIDADES")
        print("-" * 60)

        for numero, nome in enumerate(jogador.habilidades, start=1):
            habilidade = habilidades[nome]

            mana = habilidade.get("mana", 0)
            cooldown = jogador.cooldowns.get(nome, 0)

            status = ""

            if mana > 0:
                status += f" | Mana: {mana}"

            if cooldown > 0:
                status += f" | Indisponível: {cooldown} turnos"

            print(f"[{numero}] {nome}{status}")

        print("[0] Voltar")

        escolha = input("\nEscolha uma habilidade: ")

        if escolha == "0":
            return False

        if not escolha.isdecimal():
            print("Opção inválida!")
            continue

        escolha = int(escolha)

        if not 1 <= escolha <= len(jogador.habilidades):
            print("Opção inválida!")
            continue

        nome = jogador.habilidades[escolha - 1]

        habilidade = habilidades[nome]

        if not jogador.habilidade_disponivel(nome):
            print("Habilidade em cooldown!")
            continue

        if jogador.mana < habilidade.get("mana", 0):
            print("Mana insuficiente!")
            continue

        alvo = None

        if "dano" in habilidade:
            alvo = escolher_alvo(inimigos)

        if usar_habilidade(jogador, nome, alvo):
            return True


def turno_jogador(jogador, inimigos):
    jogador.atualizar_cooldowns()

    while True:
        print("\n" + "-" * 60)
        print(f"TURNO DE {jogador.nome.upper()}")
        print("-" * 60)

        print("[1] Ataques")
        print("[2] Ações")
        print("[3] Itens")

        escolha = input("\nEscolha: ")

        if escolha == "1":
            if menu_ataques(jogador, inimigos):
                return

        elif escolha == "2":
            resultado = menu_acoes(jogador, inimigos)
            if resultado is not False:
                return resultado

        elif escolha == "3":
            if menu_itens(jogador):
                return True

        else:
            print("Opção inválida!")


def menu_itens(jogador):
    opcoes = [e["nome"] for e in jogador.inventario if e["nome"] in ("Poção de vida", "Poção de mana")]
    if not opcoes:
        print("Você não possui consumíveis.")
        return False
    for numero, nome in enumerate(opcoes, 1): print(f"[{numero}] {nome}")
    print("[0] Voltar")
    escolha = input("> ").strip()
    if escolha == "0": return False
    if escolha.isdecimal() and 1 <= int(escolha) <= len(opcoes):
        return usar_consumivel(jogador, opcoes[int(escolha) - 1])
    print("Opção inválida.")
    return False


def menu_acoes(jogador, inimigos):
    print("[1] Fugir  [2] Apaziguar  [3] Insultar  [0] Voltar")
    escolha = input("> ").strip()
    if escolha == "0": return False
    if escolha not in ("1", "2", "3"):
        print("Opção inválida.")
        return False
    if escolha == "1":
        if jogador.batalha_sem_fuga == jogador.progresso_campanha + 1:
            print("Você já fugiu desta batalha e precisa enfrentá-la até o fim.")
            return False
        dado, total, sucesso = teste_atributo(jogador.modificador("agilidade"), 13)
        print(f"Teste de agilidade: {dado} + modificador = {total}.")
        if sucesso:
            print("Você escapou do combate.")
            return "fugiu"
        print("A fuga falhou e você perdeu o turno.")
        return True
    alvo = escolher_alvo(inimigos)
    dado, total, sucesso = teste_atributo(jogador.modificador("carisma"), 13 if escolha == "2" else 12)
    print(f"Teste de carisma: {dado} + modificador = {total}.")
    if escolha == "2":
        if not alvo.apaziguavel:
            print(f"{alvo.nome} não aceita negociar.")
        elif sucesso:
            alvo.vida = 0; alvo.apaziguado = True
            moeda = min(12, max(3, alvo.ouro // 2)); jogador.ouro += moeda
            print(f"{alvo.nome} recuou. Você recebeu {moeda} moedas.")
        else: print("A criatura recusou a proposta.")
    elif sucesso:
        alvo.ataque_reduzido = 1
        print(f"{alvo.nome} perdeu a concentração; seu próximo ataque terá -1.")
    else: print("A provocação não surtiu efeito.")
    return True


def turno_invocacao(jogador, inimigos):
    invocacao = jogador.invocacao

    if invocacao is None:
        return

    if not invocacao.esta_vivo():
        return

    if invocacao.efeitos:
        processar_efeitos(invocacao)

    if not invocacao.esta_vivo():
        print(f"{invocacao.nome} foi derrotado!")
        return

    alvos = [
        inimigo for inimigo in inimigos
        if inimigo.esta_vivo()
    ]

    if not alvos:
        return

    alvo = random.choice(alvos)

    dado = rolar_d20()

    resultado = dado + invocacao.bonus_ataque

    print(f"\n{invocacao.nome} atacou {alvo.nome}!")
    print(f"D20: {dado}")

    if dado == 1:
        print("A invocação errou criticamente!")
        return

    if dado != 20 and resultado < alvo.ca:
        print("A invocação errou o ataque!")
        return

    quantidade, lados = invocacao.dano

    if dado == 20:
        quantidade *= 2
        print("ACERTO CRÍTICO!")

    dano = rolar_dano(quantidade, lados)

    alvo.receber_dano(dano)

    print(f"Dano causado pela invocação: {dano}")

    if not alvo.esta_vivo():
        print(f"{alvo.nome} foi derrotado!")


def iniciar_combate(jogador, inimigos, batalha_principal=True):
    jogador.cooldowns.clear()
    jogador.invocacao = None

    print("\n" + "=" * 60)
    print("COMBATE INICIADO!".center(60))
    print("=" * 60)

    ordem = calcular_iniciativa(jogador, inimigos)

    rodada = 1

    while jogador.esta_vivo() and any(
        inimigo.esta_vivo() for inimigo in inimigos
    ):
        exibir_combate(jogador, inimigos, rodada)

        for iniciativa, participante in ordem:

            if not jogador.esta_vivo():
                break

            if not any(inimigo.esta_vivo() for inimigo in inimigos):
                break

            if not participante.esta_vivo():
                continue

            if participante.efeitos:
                processar_efeitos(participante)

            if not participante.esta_vivo():
                print(f"{participante.nome} foi derrotado!")
                continue

            if participante is jogador:
                resultado_turno = turno_jogador(jogador, inimigos)
                if resultado_turno == "fugiu":
                    jogador.invocacao = None
                    return "fugiu"

                turno_invocacao(jogador, inimigos)

            else:
                if (participante.nome in ("Goblin", "Lobo", "Bandido")
                        and not participante.comportamento_tentado
                        and participante.vida <= participante.vida_maxima // 3):
                    participante.comportamento_tentado = True
                    resultado_social = rolar_d20()
                    if resultado_social <= 5:
                        participante.retirado = True
                        participante.apaziguado = True
                        print(f"{participante.nome} perdeu a coragem e fugiu do combate!")
                        continue
                    if resultado_social == 6 and participante.apaziguavel:
                        participante.retirado = True
                        participante.apaziguado = True
                        print(f"{participante.nome} pediu misericórdia e foi poupado.")
                        continue
                alvo = jogador

                if jogador.invocacao is not None:
                    if jogador.invocacao.esta_vivo():
                        alvo = random.choice([
                            jogador,
                            jogador.invocacao
                        ])

                ataque_inimigo(participante, alvo)

        rodada += 1

    jogador.invocacao = None

    if jogador.esta_vivo():
        print("\n" + "=" * 60)
        print("VITÓRIA!".center(60))
        print("=" * 60)

        xp_total = sum(inimigo.xp for inimigo in inimigos if not getattr(inimigo, "apaziguado", False))
        ouro_total = sum(inimigo.ouro for inimigo in inimigos if not getattr(inimigo, "apaziguado", False))

        jogador.xp += xp_total
        jogador.ouro += ouro_total
        espolios = {"Goblin": "Orelhas de Goblin", "Lobo": "Presas de Lobo", "Esqueleto": "Ossos de Esqueleto", "Orc": "Presas de Orc", "Troll": "Peles de Troll"}
        for inimigo in inimigos:
            item = espolios.get(inimigo.nome)
            if item and not getattr(inimigo, "apaziguado", False): adicionar_item(jogador, item)

        print(f"Experiência recebida: {xp_total}")
        print(f"Ouro recebido: {ouro_total}")

        verificar_nivel(jogador)

        if batalha_principal:
            jogador.recuperar_apos_combate()

            print("\nVocê recuperou até 30% da vida e mana máximas.")

        print(f"Vida: {jogador.vida}/{jogador.vida_maxima}")
        print(f"Mana: {jogador.mana}/{jogador.mana_maxima}")

        return True

    else:
        print("\n" + "=" * 60)
        print("VOCÊ MORREU".center(60))
        print("=" * 60)

        return False
