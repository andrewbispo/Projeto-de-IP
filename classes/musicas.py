import pygame


class SistemaMusicas:

    MUSICA_JARDIM = "src/audio/jardim.mp3"
    VOLUME_JARDIM = 0.2
    JARDIM_INICIO = 37
    JARDIM_FIM = 110

    def __init__(self):

        self.faixas = {
            "inicio": ("src/audio/musica/musica_menu.mp3", 1.0),
            "casa": ("src/audio/musica/pluck.mp3", 0.6),
            "quarto_avo": ("src/audio/musica/pluck.mp3", 0.6),
            "rua": ("src/audio/musica/pluck.mp3", 0.6),
        }

        self.faixa_atual = None
        self.jardim_anoiteceu = False

    def reiniciar_jardim(self):
        self.jardim_anoiteceu = False

    def anoitecer_jardim(self):
        self.jardim_anoiteceu = True

    # Atualiza a música de acordo com o cenário
    def atualizar(self, cena, faixa_override=None):

        if faixa_override is not None:
            faixa_desejada = faixa_override
        elif (
            cena == "jardim_botanico"
            and self.jardim_anoiteceu
        ):
            faixa_desejada = (
                self.MUSICA_JARDIM,
                self.VOLUME_JARDIM,
            )
        else:
            faixa_desejada = self.faixas.get(cena)

        if faixa_desejada != self.faixa_atual:

            # Interrompe a música anterior
            if self.faixa_atual is not None:
                pygame.mixer.music.stop()

            # Reproduz a música do cenário atual
            if faixa_desejada is not None:

                caminho, volume = faixa_desejada

                try:
                    pygame.mixer.music.load(caminho)
                    pygame.mixer.music.set_volume(volume)

                    if caminho == self.MUSICA_JARDIM:
                        pygame.mixer.music.play(
                            start=self.JARDIM_INICIO
                        )
                    else:
                        pygame.mixer.music.play(-1)
                except pygame.error as erro:
                    print(
                        f"Não foi possível tocar {caminho}: {erro}"
                    )

            self.faixa_atual = faixa_desejada

        if (
            self.faixa_atual is not None
            and self.faixa_atual[0] == self.MUSICA_JARDIM
        ):
            duracao_trecho_ms = (
                self.JARDIM_FIM - self.JARDIM_INICIO
            ) * 1000

            if (
                not pygame.mixer.music.get_busy()
                or pygame.mixer.music.get_pos()
                >= duracao_trecho_ms
            ):
                try:
                    pygame.mixer.music.play(
                        start=self.JARDIM_INICIO
                    )
                except pygame.error as erro:
                    print(
                        "Não foi possível repetir a música do jardim:"
                        f" {erro}"
                    )