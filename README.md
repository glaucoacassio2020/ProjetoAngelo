# Jogo da velha

Jogo de uma pessoa contra o computador, feito em Python com Pygame. Você joga com X e começa. O computador joga com O. Clique em uma casa livre para jogar. Vence quem alinhar três peças na horizontal, na vertical ou na diagonal.

## Como abrir

Extraia o ZIP e abra um terminal na pasta que contém `main.py`. Os comandos abaixo usam Python 3.12.

**macOS ou Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

**Windows**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

Para jogar novamente, clique em **Nova partida** ou pressione **R**. Nas próximas vezes, basta repetir o último comando para abrir o jogo.

## Controles

- **1** ativa o nível fácil. **2** ativa o difícil. A troca vale para a próxima jogada do computador.
- **U** desfaz a última rodada. Se o computador respondeu, volta uma jogada de O e uma de X. Se X encerrou a partida antes da resposta, volta só a jogada de X.
- **R** ou **Nova partida** limpa o tabuleiro e o histórico de jogadas.

## Roteiro da apresentação

1. **Apresente a ideia.** Abra o jogo com `main.py`. Você joga com X e o computador responde com O.
2. **Mostre uma ação.** No nível fácil, clique no centro. Em `tela.py`, mostre como a tela encontra as coordenadas e pede duas jogadas, uma para X e outra para O.
3. **Mostre Strategy.** Em `estrategias.py`, os dois níveis oferecem `escolher_jogada(tabuleiro)`. O fácil sorteia uma casa livre. O difícil procura primeiro uma vitória de O, depois um bloqueio de X e, se nenhuma dessas jogadas existir, sorteia. Pressione **2** durante a partida e mostre que o próximo turno de O consulta o nível difícil.
4. **Mostre Command.** Em `comandos.py`, cada `JogarComando` guarda a partida, a linha e a coluna. `executar()` marca a casa por meio de `Partida.jogar()`. A tela guarda somente comandos que deram certo. Ao apertar **U**, ela retira os últimos comandos do histórico e chama `desfazer()` em ordem inversa. Cada comando limpa a casa que marcou e devolve a vez a quem ocupava aquela casa. O mesmo caminho reabre uma partida encerrada.
5. **Feche a demonstração.** Pressione **R** para voltar ao tabuleiro vazio. Mostre que o nível escolhido aparece na tela e continua selecionado na nova partida.

## Material da apresentação

- [PowerPoint](apresentacao/JogoVelhaApresentacao.pptx)
- Jogo em execução no [nível fácil](apresentacao/prints/jogo-facil.png), no [nível difícil](apresentacao/prints/jogo-dificil.png) e [após desfazer a última rodada](apresentacao/prints/jogo-apos-desfazer.png).
- Trechos de código de [Strategy](apresentacao/prints/estrategias.png), [Command](apresentacao/prints/comandos.png) e [histórico de jogadas](apresentacao/prints/tela.png).

```mermaid
flowchart LR
    X["Clique de X"] --> CX["Command de X"]
    CX --> P["Partida valida e marca X"]
    P -->|Se o jogo continuar| S["Strategy escolhe a casa de O"]
    S --> CO["Command de O"]
    CO --> O["Partida valida e marca O"]
    CX -->|Jogada aceita| H["Histórico"]
    CO -->|Jogada aceita| H
    U["Tecla U"] --> H
    H --> D["Desfaz O e depois X, se O respondeu"]
```

Os ícones de X, O, reinício e janela ficam em `assets/`. As licenças das fontes Young Serif e DM Sans estão em `assets/licencas/`.
