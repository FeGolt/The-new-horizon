from dados.equipamentos import equipamentos, armas_por_classe, armaduras_por_classe
from dados.itens import itens


def adicionar_item(jogador, nome, quantidade=1):
    for entrada in jogador.inventario:
        if entrada["nome"] == nome:
            entrada["quantidade"] += quantidade
            return
    jogador.inventario.append({"nome": nome, "quantidade": quantidade})


def quantidade_item(jogador, nome):
    return sum(i["quantidade"] for i in jogador.inventario if i["nome"] == nome)


def remover_item(jogador, nome, quantidade=1):
    for entrada in jogador.inventario:
        if entrada["nome"] == nome and entrada["quantidade"] >= quantidade:
            entrada["quantidade"] -= quantidade
            if entrada["quantidade"] == 0:
                jogador.inventario.remove(entrada)
            return True
    return False


def exibir_inventario(jogador):
    print("\nINVENTÁRIO")
    if not jogador.inventario:
        print("Vazio.")
    for entrada in jogador.inventario:
        print(f"{entrada['nome']} x{entrada['quantidade']}")
    print("\nEquipados:")
    for espaco, nome in jogador.equipamentos.items():
        print(f"{espaco.capitalize()}: {nome or 'vazio'}")


def equipar_item(jogador, nome):
    if nome not in equipamentos or not remover_item(jogador, nome):
        return False, "Item não encontrado no inventário."
    dados = equipamentos[nome]
    espaco = dados["tipo"]
    if espaco == "arma" and nome not in armas_por_classe[jogador.classe]:
        adicionar_item(jogador, nome)
        return False, "Sua classe não pode usar essa arma."
    if espaco == "armadura" and dados.get("categoria") not in armaduras_por_classe[jogador.classe]:
        adicionar_item(jogador, nome)
        return False, "Sua classe não pode usar essa armadura."
    if espaco == "escudo" and jogador.classe not in ("Guerreiro", "Paladino"):
        adicionar_item(jogador, nome)
        return False, "Somente Guerreiros e Paladinos podem usar escudos."
    antigo = jogador.equipamentos[espaco]
    if antigo:
        adicionar_item(jogador, antigo)
    jogador.equipamentos[espaco] = nome
    jogador.recalcular_atributos_derivados()
    return True, f"{nome} equipado."


def desequipar_item(jogador, espaco):
    if espaco not in jogador.equipamentos or not jogador.equipamentos[espaco]:
        return False
    adicionar_item(jogador, jogador.equipamentos[espaco])
    jogador.equipamentos[espaco] = None
    jogador.recalcular_atributos_derivados()
    return True


def usar_consumivel(jogador, nome):
    if nome not in itens or itens[nome]["tipo"] != "consumivel" or quantidade_item(jogador, nome) == 0:
        return False
    dados = itens[nome]
    recurso_atual = jogador.vida if dados["efeito"] == "vida" else jogador.mana
    recurso_maximo = jogador.vida_maxima if dados["efeito"] == "vida" else jogador.mana_maxima
    if recurso_atual >= recurso_maximo:
        print("Esse recurso já está cheio.")
        return False
    remover_item(jogador, nome)
    if dados["efeito"] == "vida":
        jogador.recuperar_vida(dados["quantidade"])
    else:
        jogador.recuperar_mana(dados["quantidade"])
    print(f"Você usou {nome}.")
    return True


def menu_inventario(jogador):
    while True:
        exibir_inventario(jogador)
        print("[1] Usar poção  [2] Equipar  [3] Desequipar  [0] Voltar")
        escolha = input("> ").strip()
        if escolha == "0": return
        if escolha == "1":
            opcoes = [i["nome"] for i in jogador.inventario if i["nome"] in itens and itens[i["nome"]]["tipo"] == "consumivel"]
            if opcoes:
                for n, item in enumerate(opcoes, 1): print(f"[{n}] {item}")
                valor = input("> ")
                if valor.isdecimal() and 1 <= int(valor) <= len(opcoes): usar_consumivel(jogador, opcoes[int(valor)-1])
            else: print("Você não possui poções.")
        elif escolha == "2":
            opcoes = [i["nome"] for i in jogador.inventario if i["nome"] in equipamentos]
            if opcoes:
                for n, item in enumerate(opcoes, 1): print(f"[{n}] {item}")
                valor = input("> ")
                if valor.isdecimal() and 1 <= int(valor) <= len(opcoes): print(equipar_item(jogador, opcoes[int(valor)-1])[1])
            else: print("Você não possui equipamentos para equipar.")
        elif escolha == "3":
            espacos = [e for e, n in jogador.equipamentos.items() if n]
            for n, espaco in enumerate(espacos, 1): print(f"[{n}] {espaco}: {jogador.equipamentos[espaco]}")
            valor = input("> ")
            if valor.isdecimal() and 1 <= int(valor) <= len(espacos): desequipar_item(jogador, espacos[int(valor)-1])
