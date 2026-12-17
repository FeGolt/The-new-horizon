class Inimigo:
    def __init__(self, nome, vida, ca, dano, agilidade, bonus_ataque, xp, ouro):
        self.nome = nome
        self.vida_maxima = vida
        self.vida = vida
        self.ca = ca
        self.dano = dano
        self.agilidade = agilidade
        self.bonus_ataque = bonus_ataque
        self.xp = xp
        self.ouro = ouro
        self.apaziguavel = nome not in ("Troll", "Guardião de Prata", "Kohan")
        self.apaziguado = False
        self.retirado = False
        self.comportamento_tentado = False
        self.efeitos = []

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano)

    def esta_vivo(self):
        return self.vida > 0 and not self.retirado

    def exibir_status(self):
        print(f"{self.nome}")
        print(f"Vida: {self.vida}/{self.vida_maxima}")
        print(f"CA: {self.ca}")
