class Invocacao:

    def __init__(self, nome, vida, ca, dano, bonus_ataque):
        self.nome = nome

        self.vida_maxima = vida
        self.vida = vida

        self.ca = ca
        self.dano = dano
        self.bonus_ataque = bonus_ataque

        self.efeitos = []

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano)

    def esta_vivo(self):
        return self.vida > 0