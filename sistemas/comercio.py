from dados.equipamentos import equipamentos
from dados.itens import itens
from sistemas.inventario import adicionar_item, remover_item

CATALOGOS = {
    "Vendedor de poções": ["Poção de vida", "Poção de mana"],
    "Comerciante de equipamentos": ["Espada simples", "Arco curto", "Cajado", "Armadura de couro", "Anel de vigor"],
    "Ferreiro": ["Machado de mão", "Cota de malha", "Escudo de madeira", "Armadura de placas"]
}

def preco_item(nome):
    return equipamentos.get(nome, itens.get(nome, {})).get("preco", 0)

def comerciar(jogador, tipo="Comerciante de equipamentos"):
    catalogo = CATALOGOS[tipo]
    while True:
        print(f"\n{tipo} | Ouro: {jogador.ouro}")
        for n, nome in enumerate(catalogo, 1): print(f"[{n}] Comprar {nome} - {preco_item(nome)} ouro")
        print("[V] Vender item  [0] Sair")
        escolha = input("> ").strip().lower()
        if escolha == "0": return
        if escolha == "v":
            vendaveis = [e["nome"] for e in jogador.inventario if e["nome"] in itens or e["nome"] in equipamentos]
            for n, nome in enumerate(vendaveis, 1): print(f"[{n}] {nome} - {max(1, preco_item(nome)//2)} ouro")
            valor = input("Item para vender (0 volta): ").strip()
            if valor == "0": continue
            if valor.isdecimal() and 1 <= int(valor) <= len(vendaveis):
                nome = vendaveis[int(valor)-1]
                if remover_item(jogador, nome):
                    recebido = max(1, preco_item(nome)//2); jogador.ouro += recebido
                    print(f"Item vendido por {recebido} ouro.")
            continue
        if escolha.isdecimal() and 1 <= int(escolha) <= len(catalogo):
            nome = catalogo[int(escolha)-1]; preco = preco_item(nome)
            if jogador.ouro < preco: print("Ouro insuficiente."); continue
            jogador.ouro -= preco; adicionar_item(jogador, nome); print(f"Você comprou {nome}.")
