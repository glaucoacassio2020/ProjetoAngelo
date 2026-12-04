import pygame

from comandos import JogarComando
from estrategias import NivelDificil, NivelFacil
from visual import Visual


class TelaPygame:
    def __init__(self, partida):
        self.partida = partida
        self.historico = []
        self.visual = Visual()

    def clicar(self, posicao):
        if self.visual.botao.collidepoint(posicao):
            self.reiniciar()
            return

        for linha, coluna, casa in self.visual.casas:
            if casa.collidepoint(posicao):
                if self.jogar(linha, coluna) and not self.partida.encerrada:
                    linha, coluna = self.partida.estrategia.escolher_jogada(
                        self.partida.tabuleiro
                    )
                    self.jogar(linha, coluna)
                return

    def jogar(self, linha, coluna):
        comando = JogarComando(self.partida, linha, coluna)
        if comando.executar():
            self.historico.append(comando)
            return True
        return False

    def desfazer(self):
        if self.historico:
            self.historico.pop().desfazer()
            # Se desfez O, desfaz também X para devolver a vez à pessoa.
            if self.partida.vez == "O":
                self.historico.pop().desfazer()

    def reiniciar(self):
        self.partida.reiniciar()
        self.historico.clear()

    def executar(self):
        relogio = pygame.time.Clock()
        while True:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    return
                elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    self.clicar(evento.pos)
                elif evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_r:
                        self.reiniciar()
                    elif evento.key == pygame.K_u:
                        self.desfazer()
                    elif evento.key == pygame.K_1:
                        self.partida.estrategia = NivelFacil()
                    elif evento.key == pygame.K_2:
                        self.partida.estrategia = NivelDificil()

            self.visual.desenhar(self.partida)
            relogio.tick(30)
