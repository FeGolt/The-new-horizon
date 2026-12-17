from sistemas.inventario import menu_inventario
from sistemas.comercio import comerciar
from sistemas.salvamento import salvar_jogo

def acampamento(jogador):
    while True:
        print("\n" + "=" * 50); print("ACAMPAMENTO".center(50)); print("=" * 50)
        print(f"Descansos completos restantes: {jogador.descansos}")
        print("[1] Descansar  [2] Ficha  [3] Habilidades  [4] Inventário")
        print("[5] Comerciante  [6] Salvar  [7] Continuar jornada")
        escolha = input("> ").strip()
        if escolha == "1":
            if jogador.descansos > 0:
                jogador.descansos -= 1; jogador.vida = jogador.vida_maxima; jogador.mana = jogador.mana_maxima
                print("Você descansou e recuperou vida e mana.")
            else: print("Seus descansos completos acabaram.")
        elif escolha == "2": jogador.exibir_ficha()
        elif escolha == "3": print("Habilidades: " + ", ".join(jogador.habilidades))
        elif escolha == "4": menu_inventario(jogador)
        elif escolha == "5":
            print("[1] Vendedor de poções [2] Comerciante de equipamentos [3] Ferreiro")
            tipos = ["Vendedor de poções", "Comerciante de equipamentos", "Ferreiro"]
            valor = input("> ").strip()
            if valor.isdecimal() and 1 <= int(valor) <= 3: comerciar(jogador, tipos[int(valor)-1])
        elif escolha == "6": salvar_jogo(jogador)
        elif escolha == "7": return
        else: print("Opção inválida.")
