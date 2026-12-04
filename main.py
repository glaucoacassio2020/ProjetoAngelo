import pygame

from partida import Partida
from tela import TelaPygame


def main():
    pygame.init()
    partida = Partida()
    tela = TelaPygame(partida)
    tela.executar()
    pygame.quit()


if __name__ == "__main__":
    main()
