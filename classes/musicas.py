import pygame


class SistemaMusicas:

    def __init__(self):

        self.faixas = {
            "inicio": ("src/audio/musica/musica_menu.mp3", 1.0),
            "casa": ("src/audio/musica/pluck.mp3", 0.6),
            "quarto_avo": ("src/audio/musica/pluck.mp3", 0.6),
            "rua": ("src/audio/musica/pluck.mp3", 0.6),
        }

        self.faixa_atual = None

    # Atualiza a música de acordo com o cenário
    def atualizar(self, cena, faixa_override=None):

        faixa_desejada = (
            faixa_override
            if faixa_override is not None
            else self.faixas.get(cena)
        )

        if faixa_desejada != self.faixa_atual:

            # Interrompe a música anterior
            if self.faixa_atual is not None:
                pygame.mixer.music.stop()

            # Reproduz a música do cenário atual
            if faixa_desejada is not None:

                caminho, volume = faixa_desejada

                pygame.mixer.music.load(caminho)
                pygame.mixer.music.set_volume(volume)
                pygame.mixer.music.play(-1)

            self.faixa_atual = faixa_desejada