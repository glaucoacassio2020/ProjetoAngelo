from estrategias import NivelFacil, TRINCA


class Partida:
    def __init__(self):
        self.estrategia = NivelFacil()
        self.reiniciar()

    def reiniciar(self):
        self.tabuleiro = [[""] * 3 for _ in range(3)]
        self.vez = "X"
        self.encerrada = False
        self.trinca = ()
        self.jogadas = 0

    def jogar(self, linha, coluna):
        if not (0 <= linha < 3 and 0 <= coluna < 3):
            return False

        # Ignora a jogada se a partida acabou ou se a casa já está ocupada.
        if self.encerrada or self.tabuleiro[linha][coluna] != "":
            return False

        self.tabuleiro[linha][coluna] = self.vez
        self.jogadas += 1

        for trio in TRINCA:
            pecas = 0
            for linha_trio, coluna_trio in trio:
                if self.tabuleiro[linha_trio][coluna_trio] == self.vez:
                    pecas += 1

            if pecas == 3:
                self.trinca = trio
                self.encerrada = True
                return True

        # Se ninguém venceu após 9 jogadas, deu empate.
        if self.jogadas == 9:
            self.encerrada = True
            return True

        # A partida continua. Passa a vez para o outro jogador.
        if self.vez == "X":
            self.vez = "O"
        else:
            self.vez = "X"
        return True

    def desfazer_jogada(self, linha, coluna):
        self.vez = self.tabuleiro[linha][coluna]
        self.tabuleiro[linha][coluna] = ""
        self.jogadas -= 1
        self.trinca = ()
        self.encerrada = False
