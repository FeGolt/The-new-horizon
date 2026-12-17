import random
from dados.inimigos import criar_inimigo
from sistemas.comercio import comerciar
from sistemas.inventario import adicionar_item, usar_consumivel
from sistemas.dados import teste_atributo
from sistemas.combate import iniciar_combate

def _teste(jogador, atributo, dificuldade):
    dado, total, sucesso = teste_atributo(jogador.modificador(atributo), dificuldade)
    print(f"Teste de {atributo}: {dado} + modificador = {total} ({'sucesso' if sucesso else 'falha'}).")
    return sucesso

def executar_evento(jogador, evento=None):
    evento = evento or random.choice(range(12))
    eventos_unicos = jogador.eventos_unicos
    if evento == 0: print("Um vendedor de poções montou uma pequena banca."); comerciar(jogador, "Vendedor de poções")
    elif evento == 1: print("Um ferreiro viajante oferece seus serviços."); comerciar(jogador, "Ferreiro")
    elif evento == 2: print("Uma comerciante viaja pela estrada."); comerciar(jogador, "Comerciante de equipamentos")
    elif evento == 3:
        print("Uma garotinha pede ajuda perto da estrada.")
        if _teste(jogador, "sabedoria", 12): print("Você percebe a emboscada e encontra 15 moedas."); jogador.ouro += 15
        else: print("Era uma armadilha! Um bandido surge."); iniciar_combate(jogador, [criar_inimigo("Bandido")], False)
    elif evento == 4:
        print("Um baú abandonado está no caminho.")
        if _teste(jogador, "inteligencia", 12): print("Você identifica a criatura e a afasta, encontrando uma poção."); adicionar_item(jogador, "Poção de vida")
        else: print("O baú era um mímico! Ele recua depois de um golpe."); jogador.receber_dano(5)
    elif evento == 5:
        print("Uma fonte de água clara brota entre as pedras.")
        if _teste(jogador, "sabedoria", 11): jogador.recuperar_vida(8); jogador.recuperar_mana(6); print("A água restaura suas forças.")
        else: jogador.receber_dano(3); print("A água amarga causa 3 de dano.")
    elif evento == 6:
        print("Um aventureiro ferido pede auxílio.")
        escolha = input("[1] Ajudar com uma poção [2] Seguir caminho: ").strip()
        if escolha == "1" and usar_consumivel(jogador, "Poção de vida"): jogador.ouro += 15; print("O aventureiro agradece com 15 moedas.")
        elif escolha == "1": print("Você não tem uma poção de vida.")
        else: print("Você segue viagem.")
    elif evento == 7:
        print("Um altar esquecido guarda uma energia antiga.")
        if _teste(jogador, "carisma", 13): jogador.bonus_persistentes["sabedoria"] = jogador.bonus_persistentes.get("sabedoria", 0) + 1; jogador.recalcular_atributos_derivados(); print("O altar concede +1 de Sabedoria permanente.")
        else: jogador.receber_dano(4); print("Uma descarga causa 4 de dano.")
    elif evento == 8:
        print("Um cadáver na estrada ainda carrega uma bolsa.")
        if _teste(jogador, "agilidade", 11): jogador.ouro += 12; adicionar_item(jogador, "Poção de mana"); print("Você encontra 12 moedas e uma poção de mana.")
        else: jogador.receber_dano(4); print("Uma armadilha causa 4 de dano.")
    elif evento == 9:
        print("Uma criatura ferida rosna à beira do caminho.")
        print("[1] Acalmar [2] Combater [3] Ignorar")
        escolha = input("> ").strip()
        if escolha == "1" and _teste(jogador, "carisma", 12): jogador.recuperar_vida(6); print("A criatura se afasta, deixando você tratar seus ferimentos.")
        elif escolha == "2": iniciar_combate(jogador, [criar_inimigo("Lobo")], False)
        else: print("Você continua pela estrada.")
    elif evento == 10:
        print("Dois bandidos tentam fechar a passagem.")
        iniciar_combate(jogador, [criar_inimigo("Bandido")], False)
    elif evento == 11:
        if "viajante_misterioso" in eventos_unicos: print("O viajante misterioso já passou por esta estrada."); return
        eventos_unicos.append("viajante_misterioso")
        print("Um viajante encapuzado oferece um fragmento prateado por 10 moedas.")
        escolha = input("[1] Comprar [2] Recusar: ").strip()
        if escolha == "1" and jogador.ouro >= 10: jogador.ouro -= 10; adicionar_item(jogador, "Fragmento prateado"); print("Você guardou o fragmento.")
        elif escolha == "1": print("Ouro insuficiente.")
        else: print("O viajante desaparece entre as árvores.")
