import json
from pathlib import Path
from modelos.personagem import Personagem

ARQUIVO_SAVE = Path(__file__).resolve().parent.parent / "saves" / "jogo.json"

def salvar_jogo(jogador, caminho=ARQUIVO_SAVE):
    caminho = Path(caminho); caminho.parent.mkdir(parents=True, exist_ok=True)
    dados = {chave: getattr(jogador, chave) for chave in (
        "nome", "raca", "classe", "atributos", "vida", "mana", "nivel", "xp", "ouro",
        "inventario", "habilidades", "equipamentos", "descansos", "progresso_campanha",
        "eventos_unicos", "consequencias", "bonus_persistentes", "batalha_sem_fuga", "tentativa_batalha", "evento_pendente")}
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Jogo salvo em {caminho}.")

def carregar_jogo(caminho=ARQUIVO_SAVE):
    try:
        dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
        jogador = Personagem(dados["nome"], dados["raca"], dados["classe"], dados["atributos"])
        for chave in ("vida", "mana", "nivel", "xp", "ouro", "inventario", "habilidades", "equipamentos", "descansos", "progresso_campanha", "eventos_unicos", "consequencias", "bonus_persistentes", "batalha_sem_fuga", "tentativa_batalha", "evento_pendente"):
            if chave in dados: setattr(jogador, chave, dados[chave])
        jogador.recalcular_atributos_derivados()
        jogador.vida = min(dados["vida"], jogador.vida_maxima); jogador.mana = min(dados["mana"], jogador.mana_maxima)
        return jogador
    except (OSError, ValueError, KeyError, TypeError):
        print("Não foi possível carregar o salvamento. O arquivo pode estar ausente ou corrompido.")
        return None
