from sistemas.criacao_personagem import criar_personagem
from sistemas.combate import iniciar_combate
from sistemas.acampamento import acampamento
from sistemas.eventos import executar_evento
from sistemas.salvamento import carregar_jogo
from sistemas.inventario import adicionar_item, equipar_item
from dados.inimigos import criar_inimigo

BATALHAS = [["Goblin"], ["Lobo"], ["Goblin", "Goblin"], ["Esqueleto"], ["Orc"], ["Bandido", "Bandido"], ["Esqueleto", "Goblin"], ["Troll"], ["Guardião de Prata"], ["Cultista", "Cultista"]]

def inimigos_da_batalha(indice):
    inimigos = [criar_inimigo(nome) for nome in BATALHAS[indice - 1]]
    escala = 1 + max(0, indice - 2) * 0.08
    for inimigo in inimigos:
        inimigo.vida_maxima = inimigo.vida = int(inimigo.vida * escala)
        inimigo.dano = max(3, int(inimigo.dano * (1 + max(0, indice - 3) * 0.04)))
    return inimigos

def executar_batalha(jogador, indice):
    if indice == 5:
        print("\nUm Guardião de Prata bloqueia a passagem!")
        inimigos = [criar_inimigo("Guardião de Prata")]
    elif indice <= 10:
        inimigos = inimigos_da_batalha(indice)
        print(f"\nBATALHA {indice} DE 10")
    else:
        inimigos = [criar_inimigo("Kohan")]
        print("\nO dragão Kohan desperta diante de você!")
    return iniciar_combate(jogador, inimigos, batalha_principal=True)

def jornada(jogador):
    print("\nNas estradas de Cídia, sinais de uma força sombria apontam para o despertar de Kohan.")
    while jogador.esta_vivo() and jogador.progresso_campanha < 11:
        if jogador.evento_pendente:
            executar_evento(jogador)
            jogador.evento_pendente = False
            if not jogador.esta_vivo():
                print("Os ferimentos foram fatais. Sua jornada terminou.")
                return
        indice = jogador.progresso_campanha + 1
        resultado = executar_batalha(jogador, indice)
        if resultado == "fugiu":
            jogador.tentativa_batalha = True
            jogador.batalha_sem_fuga = indice
            print("Você voltou ao acampamento. A mesma batalha aguarda sua próxima tentativa.")
            acampamento(jogador)
            continue
        if not resultado:
            print("Sua jornada terminou. O último salvamento continua disponível.")
            return
        jogador.progresso_campanha += 1
        jogador.tentativa_batalha = False
        jogador.batalha_sem_fuga = None
        if indice == 11:
            print("\nKohan foi derrotado. Cídia ganhou uma nova esperança!")
            return
        if indice == 5: print("O Guardião de Prata cai, encerrando o confronto com o mini boss.")
        if indice <= 10:
            jogador.evento_pendente = True
            acampamento(jogador)
            if not jogador.esta_vivo(): return

def menu_principal():
    while True:
        print("=" * 60); print("THE NEW HORIZON".center(60)); print("O Despertar de Kohan".center(60)); print("=" * 60)
        print("[1] Novo jogo\n[2] Carregar jogo\n[3] Sair")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "1":
            jogador = criar_personagem()
            jogador.inventario = []
            inicial = {"Guerreiro": ("Espada simples", "Armadura de couro"), "Mago": ("Cajado", "Vestes reforçadas"), "Arqueiro": ("Arco curto", "Armadura de couro"), "Assassino": ("Adaga", "Armadura de couro"), "Paladino": ("Espada simples", "Armadura de couro"), "Necromante": ("Cajado", "Vestes reforçadas"), "Bárbaro": ("Machado de mão", "Armadura de couro"), "Druida": ("Bastão druídico", "Vestes reforçadas"), "Monge": ("Adaga", "Vestes reforçadas"), "Feiticeiro": ("Cajado", "Vestes reforçadas")}
            for item in ("Poção de vida", "Poção de vida", "Poção de mana", *inicial[jogador.classe]):
                adicionar_item(jogador, item)
            if jogador.classe in ("Guerreiro", "Paladino"): adicionar_item(jogador, "Escudo de madeira")
            for equipamento in inicial[jogador.classe]: equipar_item(jogador, equipamento)
            if jogador.classe in ("Guerreiro", "Paladino"): equipar_item(jogador, "Escudo de madeira")
            jornada(jogador)
        elif escolha == "2":
            jogador = carregar_jogo()
            if jogador: jornada(jogador)
        elif escolha == "3":
            print("Saindo do jogo..."); return
        else: print("Opção inválida.")

if __name__ == "__main__":
    menu_principal()
