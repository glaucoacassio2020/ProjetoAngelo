from random import choice


# As oito maneiras de fazer três em linha. Cada casa é (linha, coluna).
TRINCA = (
    ((0, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((2, 0), (2, 1), (2, 2)),
    ((0, 0), (1, 0), (2, 0)),
    ((0, 1), (1, 1), (2, 1)),
    ((0, 2), (1, 2), (2, 2)),
    ((0, 0), (1, 1), (2, 2)),
    ((0, 2), (1, 1), (2, 0)),
)


class NivelFacil:
    nome = "Fácil"

    def escolher_jogada(self, tabuleiro):
        casas_livres = []
        for linha in range(3):
            for coluna in range(3):
                if tabuleiro[linha][coluna] == "":
                    casas_livres.append((linha, coluna))
        return choice(casas_livres)


class NivelDificil:
    nome = "Difícil"

    def escolher_jogada(self, tabuleiro):
        # Primeiro procura uma vitória de O, depois uma ameaça de X.
        for jogador in ("O", "X"):
            for trio in TRINCA:
                pecas = []
                for linha, coluna in trio:
                    pecas.append(tabuleiro[linha][coluna])
                if pecas.count(jogador) == 2 and "" in pecas:
                    return trio[pecas.index("")]

        return NivelFacil().escolher_jogada(tabuleiro)
