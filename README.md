# The New Horizon: O Despertar de Kohan

RPG textual single-player em Python, ambientado nas estradas de Cídia. O jogador cria um personagem, enfrenta combates por turnos, evolui, gerencia equipamentos e itens no acampamento e segue eventos aleatórios até o confronto final.

## Requisitos e execução

- Python 3.10 ou superior
- Nenhuma dependência externa

Na raiz do projeto, execute:

```bash
python main.py
```

Para executar as verificações automatizadas:

```bash
python -m unittest discover -s testes -v
```

## Como jogar

1. Crie um personagem escolhendo nome, raça, classe e distribuindo os pontos de atributo.
2. Em combate, escolha ataques, ações ou itens. Voltar de um submenu e entradas inválidas não gastam o turno.
3. Após uma batalha principal, visite o acampamento para consultar a ficha, descansar, trocar equipamentos, usar itens, negociar e salvar.
4. Ao continuar, resolva um evento da estrada e avance para a próxima batalha.
5. Derrote o mini boss na quinta batalha e Kohan após as dez batalhas principais.

O salvamento é gravado em `saves/jogo.json` quando solicitado no acampamento. Um arquivo ausente ou inválido não encerra o programa.

## Organização

- `dados/`: raças, classes, habilidades, inimigos, itens e equipamentos.
- `modelos/`: personagem, inimigo e invocação.
- `sistemas/`: combate, atributos, progressão, inventário, eventos, comércio, acampamento e salvamento.
- `main.py`: menus e fluxo da campanha.

Kohan e o Guardião de Prata são encontros provisórios para esta versão. Os valores de inimigos e encontros ficam nos módulos `dados/` e `main.py` para facilitar ajustes.
