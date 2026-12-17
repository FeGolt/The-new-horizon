from modelos.invocacao import Invocacao


invocacoes = {
    "Esqueleto": {
        "vida": 12,
        "ca": 11,
        "dano": (1, 6),
        "bonus_ataque": 2
    },

    "Esqueleto Guerreiro": {
        "vida": 25,
        "ca": 14,
        "dano": (1, 10),
        "bonus_ataque": 4
    },

    "Lobo": {
        "vida": 15,
        "ca": 12,
        "dano": (1, 6),
        "bonus_ataque": 3
    },

    "Urso": {
        "vida": 30,
        "ca": 13,
        "dano": (1, 12),
        "bonus_ataque": 4
    }
}


def criar_invocacao(nome):
    return Invocacao(nome=nome, **invocacoes[nome])