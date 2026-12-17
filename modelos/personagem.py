from dados.classes import habilidades_iniciais
from sistemas.atributos import (
    calcular_vida,
    calcular_mana,
    calcular_ca,
    calcular_modificador
)


class Personagem:

    def __init__(self, nome, raca, classe, atributos):
        self.nome = nome
        self.raca = raca
        self.classe = classe
        self.atributos = atributos.copy()
        self.invocacao = None
        self.nivel = 1
        self.xp = 0
        self.ouro = 0

        self.vida_maxima = calcular_vida(self.atributos, self.nivel)
        self.mana_maxima = calcular_mana(self.atributos, self.nivel)

        self.vida = self.vida_maxima
        self.mana = self.mana_maxima

        self.ca = calcular_ca(self.atributos)

        self.inventario = []
        self.habilidades = habilidades_iniciais[self.classe].copy()
        self.cooldowns = {}
        self.efeitos = []

        self.equipamentos = {
            "arma": None,
            "armadura": None,
            "escudo": None,
            "acessorio": None
        }

        self.descansos = 3
        self.progresso_campanha = 0
        self.eventos_unicos = []
        self.consequencias = {}
        self.bonus_persistentes = {}
        self.batalha_sem_fuga = None
        self.tentativa_batalha = False
        self.evento_pendente = False

    def recalcular_atributos_derivados(self):
        bonus = self.bonus_persistentes
        atributos_efetivos = {
            nome: valor + bonus.get(nome, 0)
            for nome, valor in self.atributos.items()
        }
        acessorio = self.equipamentos.get("acessorio")
        if acessorio:
            from dados.equipamentos import equipamentos
            for atributo, valor in equipamentos[acessorio].get("atributos", {}).items():
                atributos_efetivos[atributo] += valor
        armadura = self.equipamentos.get("armadura")
        escudo = self.equipamentos.get("escudo")
        from dados.equipamentos import equipamentos
        bonus_armadura = equipamentos[armadura].get("bonus_ca", 0) if armadura else 0
        bonus_escudo = equipamentos[escudo].get("bonus_ca", 0) if escudo else 0
        self.vida_maxima = calcular_vida(atributos_efetivos, self.nivel)
        self.mana_maxima = calcular_mana(atributos_efetivos, self.nivel)
        self.ca = calcular_ca(atributos_efetivos, bonus_armadura, bonus_escudo)
        self.vida = min(self.vida, self.vida_maxima)
        self.mana = min(self.mana, self.mana_maxima)

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano)

    def recuperar_vida(self, quantidade):
        self.vida = min(self.vida_maxima, self.vida + quantidade)

    def recuperar_mana(self, quantidade):
        self.mana = min(self.mana_maxima, self.mana + quantidade)

    def recuperar_apos_combate(self):
        self.recuperar_vida(int(self.vida_maxima * 0.30))
        self.recuperar_mana(int(self.mana_maxima * 0.30))

    def gastar_mana(self, quantidade):
        if self.mana >= quantidade:
            self.mana -= quantidade
            return True

        return False

    def esta_vivo(self):
        return self.vida > 0

    def modificador(self, atributo):
        valor = self.atributos[atributo] + self.bonus_persistentes.get(atributo, 0)
        acessorio = self.equipamentos.get("acessorio")
        if acessorio:
            from dados.equipamentos import equipamentos
            valor += equipamentos[acessorio].get("atributos", {}).get(atributo, 0)
        return calcular_modificador(valor)

    def exibir_ficha(self):
        print("=" * 60)
        print("FICHA DE PERSONAGEM".center(60))
        print("=" * 60)

        print(f"Nome: {self.nome}")
        print(f"Raça: {self.raca}")
        print(f"Classe: {self.classe}")
        print(f"Nível: {self.nivel}")
        print(f"XP: {self.xp}")
        print(f"Ouro: {self.ouro}")
        print(f"Vida: {self.vida}/{self.vida_maxima}")
        print(f"Mana: {self.mana}/{self.mana_maxima}")
        print(f"CA: {self.ca}")
        print(f"Descansos disponíveis: {self.descansos}")

        print("\nATRIBUTOS")

        for atributo, valor in self.atributos.items():
            print(f"{atributo.capitalize()}: {valor}")

    def habilidade_disponivel(self, nome):
        return self.cooldowns.get(nome, 0) == 0

    def ativar_cooldown(self, nome, turnos):
        self.cooldowns[nome] = turnos + 1

    def atualizar_cooldowns(self):
        for habilidade in list(self.cooldowns):
            self.cooldowns[habilidade] -= 1
            if self.cooldowns[habilidade] <= 0:
                del self.cooldowns[habilidade]
