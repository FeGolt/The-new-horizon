habilidades = {
    # GUERREIRO

    "Corte de Espada": {
        "tipo": "basico",
        "atributo": "forca",
        "dano": (1, 8)
    },

    "Golpe Poderoso": {
        "tipo": "fisico",
        "atributo": "forca",
        "dano": (2, 8),
        "cooldown": 2
    },

    "Corte Profundo": {
        "tipo": "fisico",
        "atributo": "forca",
        "dano": (1, 10),
        "cooldown": 3,
        "efeito": "sangramento"
    },

    # MAGO

    "Disparo Arcano": {
        "tipo": "basico",
        "atributo": "inteligencia",
        "dano": (1, 6)
    },

    "Bola de Fogo": {
        "tipo": "magico",
        "atributo": "inteligencia",
        "dano": (2, 8),
        "mana": 6,
        "efeito": "queimadura"
    },

    "Mísseis Arcanos": {
        "tipo": "magico",
        "atributo": "inteligencia",
        "dano": (3, 4),
        "mana": 4
    },

    # ARQUEIRO

    "Disparo de Flecha": {
        "tipo": "basico",
        "atributo": "agilidade",
        "dano": (1, 8)
    },

    "Disparo Preciso": {
        "tipo": "fisico",
        "atributo": "agilidade",
        "dano": (2, 6),
        "bonus_acerto": 3,
        "cooldown": 2
    },

    "Flecha Venenosa": {
        "tipo": "fisico",
        "atributo": "agilidade",
        "dano": (1, 8),
        "cooldown": 3,
        "efeito": "envenenamento"
    },

    # ASSASSINO

    "Golpe de Adaga": {
        "tipo": "basico",
        "atributo": "agilidade",
        "dano": (1, 6)
    },

    "Ataque Furtivo": {
        "tipo": "fisico",
        "atributo": "agilidade",
        "dano": (3, 6),
        "cooldown": 3
    },

    "Corte Sangrento": {
        "tipo": "fisico",
        "atributo": "agilidade",
        "dano": (1, 8),
        "cooldown": 2,
        "efeito": "sangramento"
    },

    # PALADINO

    "Golpe Divino": {
        "tipo": "magico",
        "atributo": "forca",
        "dano": (2, 8),
        "mana": 5
    },

    "Luz Restauradora": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "cura": (2, 6),
        "mana": 6
    },

    # NECROMANTE

    "Disparo Sombrio": {
        "tipo": "basico",
        "atributo": "inteligencia",
        "dano": (1, 6)
    },

    "Toque da Morte": {
        "tipo": "magico",
        "atributo": "inteligencia",
        "dano": (2, 8),
        "mana": 5
    },

    "Invocar Esqueleto": {
        "tipo": "magico",
        "mana": 8,
        "invocacao": "Esqueleto"
    },

    # BÁRBARO

    "Golpe de Machado": {
        "tipo": "basico",
        "atributo": "forca",
        "dano": (1, 10)
    },

    "Golpe Brutal": {
        "tipo": "fisico",
        "atributo": "forca",
        "dano": (2, 10),
        "cooldown": 3
    },

    "Corte Selvagem": {
        "tipo": "fisico",
        "atributo": "forca",
        "dano": (2, 6),
        "cooldown": 2,
        "efeito": "sangramento"
    },

    # DRUIDA

    "Golpe de Bastão": {
        "tipo": "basico",
        "atributo": "forca",
        "dano": (1, 6)
    },

    "Espinhos Venenosos": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "dano": (2, 6),
        "mana": 5,
        "efeito": "envenenamento"
    },

    "Invocar Lobo": {
        "tipo": "magico",
        "mana": 8,
        "invocacao": "Lobo"
    },

    # MONGE

    "Soco": {
        "tipo": "basico",
        "atributo": "agilidade",
        "dano": (1, 6)
    },

    "Chute Giratório": {
        "tipo": "fisico",
        "atributo": "agilidade",
        "dano": (2, 8),
        "cooldown": 3
    },

    "Punhos Velozes": {
        "tipo": "fisico",
        "atributo": "agilidade",
        "dano": (3, 4),
        "cooldown": 2
    },

    # FEITICEIRO

    "Disparo Mágico": {
        "tipo": "basico",
        "atributo": "sabedoria",
        "dano": (1, 6)
    },

    "Chamas Caóticas": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "dano": (2, 8),
        "mana": 6,
        "efeito": "queimadura"
    },

    "Explosão Mágica": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "dano": (3, 6),
        "mana": 8
    }
}
def cadastrar_habilidade(
    nome, tipo, atributo, dano,
    mana=0, cooldown=0, efeito=None
):
    habilidades[nome] = {
        "tipo": tipo,
        "atributo": atributo,
        "dano": dano,
        "mana": mana,
        "cooldown": cooldown
    }

    if efeito is not None:
        habilidades[nome]["efeito"] = efeito


# GUERREIRO

cadastrar_habilidade("Estocada", "fisico", "forca", (2, 6), cooldown=2)
cadastrar_habilidade("Corte Duplo", "fisico", "forca", (3, 6), cooldown=3)
cadastrar_habilidade("Golpe do Veterano", "fisico", "forca", (2, 10), cooldown=3)
cadastrar_habilidade("Ataque Devastador", "fisico", "forca", (3, 8), cooldown=4)
cadastrar_habilidade("Investida", "fisico", "forca", (2, 8), cooldown=2)
cadastrar_habilidade("Lâmina Mortal", "fisico", "forca", (2, 8), cooldown=3, efeito="sangramento")

# MAGO

cadastrar_habilidade("Raio Arcano", "magico", "inteligencia", (2, 6), mana=4)
cadastrar_habilidade("Lança de Gelo", "magico", "inteligencia", (2, 8), mana=5)
cadastrar_habilidade("Relâmpago", "magico", "inteligencia", (3, 6), mana=7)
cadastrar_habilidade("Chama Arcana", "magico", "inteligencia", (2, 8), mana=7, efeito="queimadura")
cadastrar_habilidade("Desintegração", "magico", "inteligencia", (3, 10), mana=12)
cadastrar_habilidade("Meteoro", "magico", "inteligencia", (4, 8), mana=14, efeito="queimadura")

# ARQUEIRO

cadastrar_habilidade("Flecha Perfurante", "fisico", "agilidade", (2, 8), cooldown=2)
cadastrar_habilidade("Tiro Duplo", "fisico", "agilidade", (3, 6), cooldown=3)
cadastrar_habilidade("Flecha Incendiária", "fisico", "agilidade", (2, 6), cooldown=3, efeito="queimadura")
cadastrar_habilidade("Disparo Mortal", "fisico", "agilidade", (3, 8), cooldown=4)
cadastrar_habilidade("Tiro Rápido", "fisico", "agilidade", (2, 6), cooldown=1)
cadastrar_habilidade("Flecha Serrilhada", "fisico", "agilidade", (2, 6), cooldown=2, efeito="sangramento")

# ASSASSINO

cadastrar_habilidade("Punhalada", "fisico", "agilidade", (2, 8), cooldown=2)
cadastrar_habilidade("Lâmina Envenenada", "fisico", "agilidade", (2, 6), cooldown=3, efeito="envenenamento")
cadastrar_habilidade("Golpe Sombrio", "fisico", "agilidade", (3, 6), cooldown=3)
cadastrar_habilidade("Execução", "fisico", "agilidade", (3, 10), cooldown=5)
cadastrar_habilidade("Corte Duplo Furtivo", "fisico", "agilidade", (3, 4), cooldown=2)
cadastrar_habilidade("Ataque Letal", "fisico", "agilidade", (3, 8), cooldown=4, efeito="sangramento")

# PALADINO

cadastrar_habilidade("Julgamento", "magico", "sabedoria", (2, 8), mana=6)
cadastrar_habilidade("Fogo Sagrado", "magico", "sabedoria", (2, 6), mana=6, efeito="queimadura")
cadastrar_habilidade("Espada Celestial", "magico", "forca", (3, 8), mana=9)
cadastrar_habilidade("Ira Divina", "magico", "sabedoria", (4, 6), mana=12)

# NECROMANTE

cadastrar_habilidade("Drenar Vida", "magico", "inteligencia", (2, 8), mana=5)
cadastrar_habilidade("Maldição Venenosa", "magico", "inteligencia", (2, 6), mana=5, efeito="envenenamento")
cadastrar_habilidade("Lança Óssea", "magico", "inteligencia", (3, 6), mana=7)
cadastrar_habilidade("Toque Fúnebre", "magico", "inteligencia", (3, 8), mana=9)
cadastrar_habilidade("Ruína", "magico", "inteligencia", (4, 8), mana=14)

# BÁRBARO

cadastrar_habilidade("Esmagamento", "fisico", "forca", (2, 10), cooldown=2)
cadastrar_habilidade("Fúria Selvagem", "fisico", "forca", (3, 6), cooldown=2)
cadastrar_habilidade("Machado Sangrento", "fisico", "forca", (2, 8), cooldown=3, efeito="sangramento")
cadastrar_habilidade("Golpe Colossal", "fisico", "forca", (3, 10), cooldown=4)
cadastrar_habilidade("Corte Furioso", "fisico", "forca", (3, 6), cooldown=3)
cadastrar_habilidade("Destruição", "fisico", "forca", (4, 8), cooldown=5)

# DRUIDA

cadastrar_habilidade("Vinhas Venenosas", "magico", "sabedoria", (2, 6), mana=5, efeito="envenenamento")
cadastrar_habilidade("Fúria da Natureza", "magico", "sabedoria", (3, 8), mana=9)
cadastrar_habilidade("Espinhos Mortais", "magico", "sabedoria", (3, 6), mana=7, efeito="sangramento")
cadastrar_habilidade("Raízes Cortantes", "magico", "sabedoria", (2, 8), mana=6, efeito="sangramento")

# MONGE

cadastrar_habilidade("Palma de Ferro", "fisico", "agilidade", (2, 8), cooldown=2)
cadastrar_habilidade("Chute Celestial", "fisico", "agilidade", (3, 6), cooldown=3)
cadastrar_habilidade("Rajada de Socos", "fisico", "agilidade", (4, 4), cooldown=3)
cadastrar_habilidade("Punho Espiritual", "magico", "sabedoria", (2, 10), mana=6)
cadastrar_habilidade("Golpe Interior", "fisico", "agilidade", (3, 8), cooldown=4)
cadastrar_habilidade("Chute Devastador", "fisico", "agilidade", (3, 10), cooldown=5)

# FEITICEIRO

cadastrar_habilidade("Raio Caótico", "magico", "sabedoria", (2, 8), mana=5)
cadastrar_habilidade("Chamas Infernais", "magico", "sabedoria", (3, 6), mana=8, efeito="queimadura")
cadastrar_habilidade("Pulso Mágico", "magico", "sabedoria", (2, 6), mana=4)
cadastrar_habilidade("Tempestade Arcana", "magico", "sabedoria", (3, 8), mana=10)
cadastrar_habilidade("Ruptura", "magico", "sabedoria", (3, 10), mana=12)
cadastrar_habilidade("Caos Absoluto", "magico", "sabedoria", (4, 8), mana=15)

habilidades.update({
    "Cura Divina": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "cura": (3, 6),
        "mana": 7
    },

    "Bênção Vital": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "cura": (3, 8),
        "mana": 10
    },

    "Cura Natural": {
        "tipo": "magico",
        "atributo": "sabedoria",
        "cura": (2, 8),
        "mana": 6
    },

    "Invocar Esqueleto Guerreiro": {
        "tipo": "magico",
        "mana": 12,
        "invocacao": "Esqueleto Guerreiro"
    },

    "Invocar Urso": {
        "tipo": "magico",
        "mana": 12,
        "invocacao": "Urso"
    }
})