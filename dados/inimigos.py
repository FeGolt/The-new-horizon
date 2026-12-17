from modelos.inimigo import Inimigo


inimigos = {
    "Goblin": {
        "vida": 12,
        "ca": 11,
        "dano": 4,
        "agilidade": 14,
        "bonus_ataque": 2,
        "xp": 35,
        "ouro": 10
    },

    "Lobo": {
        "vida": 16,
        "ca": 12,
        "dano": 5,
        "agilidade": 16,
        "bonus_ataque": 3,
        "xp": 40,
        "ouro": 0
    },

    "Esqueleto": {
        "vida": 18,
        "ca": 12,
        "dano": 5,
        "agilidade": 10,
        "bonus_ataque": 2,
        "xp": 45,
        "ouro": 8
    },

    "Orc": {
        "vida": 25,
        "ca": 13,
        "dano": 8,
        "agilidade": 10,
        "bonus_ataque": 4,
        "xp": 70,
        "ouro": 20
    },

    "Troll": {
        "vida": 40,
        "ca": 14,
        "dano": 10,
        "agilidade": 8,
        "bonus_ataque": 5,
        "xp": 120,
        "ouro": 35
    },
    "Bandido": {"vida": 13, "ca": 11, "dano": 4, "agilidade": 12, "bonus_ataque": 2, "xp": 30, "ouro": 8},
    "Cultista": {"vida": 18, "ca": 12, "dano": 5, "agilidade": 12, "bonus_ataque": 3, "xp": 45, "ouro": 12},
    "Guardião de Prata": {"vida": 36, "ca": 13, "dano": 6, "agilidade": 12, "bonus_ataque": 4, "xp": 120, "ouro": 35},
    "Kohan": {"vida": 75, "ca": 15, "dano": 8, "agilidade": 14, "bonus_ataque": 6, "xp": 0, "ouro": 0}
}


def criar_inimigo(nome):
    dados = inimigos[nome]

    return Inimigo(
        nome=nome,
        **dados
    ) 
