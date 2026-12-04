class JogarComando:
    def __init__(self, partida, linha, coluna):
        self.partida = partida
        self.linha = linha
        self.coluna = coluna

    def executar(self):
        return self.partida.jogar(self.linha, self.coluna)

    def desfazer(self):
        self.partida.desfazer_jogada(self.linha, self.coluna)
