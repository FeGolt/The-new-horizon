equipamentos = {
    "Espada simples": {"tipo": "arma", "dano": (1, 8), "atributo": "forca", "preco": 25},
    "Adaga": {"tipo": "arma", "dano": (1, 6), "atributo": "agilidade", "preco": 15},
    "Arco curto": {"tipo": "arma", "dano": (1, 8), "atributo": "agilidade", "preco": 25},
    "Cajado": {"tipo": "arma", "dano": (1, 6), "atributo": "inteligencia", "preco": 20},
    "Machado de mão": {"tipo": "arma", "dano": (1, 8), "atributo": "forca", "preco": 25},
    "Bastão druídico": {"tipo": "arma", "dano": (1, 6), "atributo": "sabedoria", "preco": 20},
    "Vestes reforçadas": {"tipo": "armadura", "categoria": "vestes", "bonus_ca": 0, "preco": 15},
    "Armadura de couro": {"tipo": "armadura", "categoria": "leves", "bonus_ca": 1, "preco": 35},
    "Cota de malha": {"tipo": "armadura", "categoria": "médias", "bonus_ca": 2, "preco": 65},
    "Armadura de placas": {"tipo": "armadura", "categoria": "pesadas", "bonus_ca": 3, "preco": 100},
    "Escudo de madeira": {"tipo": "escudo", "bonus_ca": 2, "preco": 30},
    "Anel de vigor": {"tipo": "acessorio", "atributos": {"constituicao": 2}, "preco": 80},
    "Amuleto arcano": {"tipo": "acessorio", "atributos": {"inteligencia": 2}, "preco": 80},
    "Broche da sorte": {"tipo": "acessorio", "atributos": {"carisma": 2}, "preco": 60},
}

armas_por_classe = {
    "Guerreiro": ["Espada simples", "Machado de mão", "Adaga"], "Mago": ["Cajado", "Adaga"],
    "Arqueiro": ["Arco curto", "Adaga"], "Assassino": ["Adaga", "Espada simples"],
    "Paladino": ["Espada simples", "Machado de mão"], "Necromante": ["Cajado", "Adaga"],
    "Bárbaro": ["Machado de mão", "Espada simples"], "Druida": ["Bastão druídico", "Adaga"],
    "Monge": ["Adaga"], "Feiticeiro": ["Cajado", "Adaga"]
}
armaduras_por_classe = {
    "Guerreiro": ["leves", "médias", "pesadas"], "Mago": ["vestes"], "Arqueiro": ["vestes", "leves"],
    "Assassino": ["vestes", "leves"], "Paladino": ["leves", "médias", "pesadas"],
    "Necromante": ["vestes"], "Bárbaro": ["leves", "médias"], "Druida": ["vestes", "leves"],
    "Monge": ["vestes", "leves"], "Feiticeiro": ["vestes"]
}
