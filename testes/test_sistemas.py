import contextlib
import io
import random
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main
from dados.classes import classes, habilidades_iniciais
from dados.inimigos import criar_inimigo, inimigos
from dados.racas import racas
from modelos.personagem import Personagem
from sistemas.combate import iniciar_combate
from sistemas.combate import menu_acoes
from sistemas.comercio import comerciar
from sistemas.inventario import adicionar_item, equipar_item, usar_consumivel, remover_item
from sistemas.salvamento import carregar_jogo, salvar_jogo


class TestSistemasDoJogo(unittest.TestCase):
    def setUp(self):
        self.atributos = {nome: 10 for nome in (
            "forca", "constituicao", "agilidade", "inteligencia", "sabedoria", "carisma"
        )}
        self.jogador = Personagem("Teste", "Humano", "Guerreiro", self.atributos)

    def test_catalogos_e_encontros_iniciais(self):
        self.assertEqual(len(racas), 10)
        self.assertEqual(len(classes), 10)
        self.assertTrue(all(len(habilidades_iniciais[c]) == 3 for c in classes))
        self.assertTrue(all(criar_inimigo(nome).esta_vivo() for nome in inimigos))
        self.assertEqual([len(main.inimigos_da_batalha(i)) for i in range(1, 6)], [1, 1, 2, 1, 1])

    def test_equipamento_atualiza_ca_e_bonus(self):
        adicionar_item(self.jogador, "Armadura de couro")
        adicionar_item(self.jogador, "Escudo de madeira")
        adicionar_item(self.jogador, "Anel de vigor")
        self.assertTrue(equipar_item(self.jogador, "Armadura de couro")[0])
        self.assertTrue(equipar_item(self.jogador, "Escudo de madeira")[0])
        self.assertTrue(equipar_item(self.jogador, "Anel de vigor")[0])
        self.assertEqual(self.jogador.ca, 13)
        self.assertEqual(self.jogador.modificador("constituicao"), 1)

    def test_pocao_nao_e_consumida_com_recurso_cheio(self):
        adicionar_item(self.jogador, "Poção de vida")
        self.assertFalse(usar_consumivel(self.jogador, "Poção de vida"))
        self.assertEqual(self.jogador.inventario[0]["quantidade"], 1)
        self.jogador.vida -= 5
        self.assertTrue(usar_consumivel(self.jogador, "Poção de vida"))

    def test_combate_completo_contra_um_inimigo(self):
        self.jogador.atributos["forca"] = 18
        self.jogador.atributos["agilidade"] = 18
        self.jogador.recalcular_atributos_derivados()
        random.seed(7)
        with patch("builtins.input", side_effect=lambda *args: "1"), contextlib.redirect_stdout(io.StringIO()):
            resultado = iniciar_combate(self.jogador, [criar_inimigo("Goblin")], False)
        self.assertTrue(resultado)
        self.assertTrue(self.jogador.esta_vivo())

    def test_save_load_e_arquivo_corrompido(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "jogo.json"
            self.jogador.progresso_campanha = 3
            self.jogador.evento_pendente = True
            salvar_jogo(self.jogador, caminho)
            carregado = carregar_jogo(caminho)
            self.assertEqual(carregado.progresso_campanha, 3)
            self.assertTrue(carregado.evento_pendente)
            caminho.write_text("{inválido", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertIsNone(carregar_jogo(caminho))

    def test_comercio_compra_e_venda(self):
        self.jogador.ouro = 100
        with patch("builtins.input", side_effect=["1", "0"]), contextlib.redirect_stdout(io.StringIO()):
            comerciar(self.jogador, "Vendedor de poções")
        self.assertEqual(self.jogador.ouro, 80)
        remover_item(self.jogador, "Poção de vida")
        adicionar_item(self.jogador, "Orelhas de Goblin")
        with patch("builtins.input", side_effect=["v", "1", "0"]), contextlib.redirect_stdout(io.StringIO()):
            comerciar(self.jogador, "Vendedor de poções")
        self.assertEqual(self.jogador.ouro, 82)

    def test_fuga_bloqueada_apos_primeira_tentativa(self):
        inimigo = criar_inimigo("Goblin")
        with patch("builtins.input", return_value="1"), patch("sistemas.combate.teste_atributo", return_value=(18, 20, True)):
            self.assertEqual(menu_acoes(self.jogador, [inimigo]), "fugiu")
        self.jogador.batalha_sem_fuga = 1
        with patch("builtins.input", return_value="1"), contextlib.redirect_stdout(io.StringIO()):
            self.assertFalse(menu_acoes(self.jogador, [inimigo]))

    def test_apaziguado_nao_da_recompensa_de_morte(self):
        inimigo = criar_inimigo("Goblin")
        with patch("builtins.input", side_effect=["2", "1"]), patch("sistemas.combate.teste_atributo", return_value=(20, 20, True)), contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(menu_acoes(self.jogador, [inimigo]))
        xp_inicial, ouro_inicial = self.jogador.xp, self.jogador.ouro
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(iniciar_combate(self.jogador, [inimigo], False))
        self.assertEqual((self.jogador.xp, self.jogador.ouro), (xp_inicial, ouro_inicial))
        self.assertEqual(self.jogador.inventario, [])


if __name__ == "__main__":
    unittest.main()
