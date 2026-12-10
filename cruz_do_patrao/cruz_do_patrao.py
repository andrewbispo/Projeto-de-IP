
import pygame
from pathlib import Path
from settings import WIDTH, HEIGHT
from cruz_do_patrao.fantasmas import Fantasma


class CruzDoPatrao:
    def __init__(self):
        # Imagens da Cruz do Patrão
        caminho_cruz = Path(__file__).parent / "imagens"

        self.fundo_cruz_noite = pygame.transform.scale(
            pygame.image.load(
                str(caminho_cruz / "Cruz_noite.png")
            ).convert(),
            (WIDTH, HEIGHT),
        )

        self.fundo_cruz_dia = pygame.transform.scale(
            pygame.image.load(
                str(caminho_cruz / "Cruz_dia.png")
            ).convert(),
            (WIDTH, HEIGHT),
        )

        self.monumento_cruz_noite = pygame.transform.scale(
            pygame.image.load(
                str(caminho_cruz / "Monumento_Cruz.png")
            ).convert_alpha(),
            (WIDTH, HEIGHT),
        )

        self.monumento_cruz_dia = pygame.transform.scale(
            pygame.image.load(
                str(caminho_cruz / "Monumento_Cruz_dia.png")
            ).convert_alpha(),
            (720, 550),
        )

        self.monumento_dia_rect = self.monumento_cruz_dia.get_rect(
            topleft=(240, 50)
        )

        self.fonte_cruz = pygame.font.Font(
            "src/fontes/PixelifySans.ttf",
            30,
        )
        self.fonte_comandos_mapa = pygame.font.Font("src/fontes/PixelifySans.ttf", 16)

        # Estado da fase da Cruz do Patrão
        self.fantasmas_cruz = []

        self.tempo_cruz_inicio = None
        self.tempo_cruz_restante = 60
        self.TEMPO_FASE_CRUZ = 60

        self.cruz_ativa = False
        self.cruz_vitoria = False
        self.cruz_game_over = False
        self.cruz_saida_alcancada = False

        self.cruz_saida = pygame.Rect(540, 830, 120, 50)

    def iniciar(self, jogador):
        self.fantasmas_cruz = [
            Fantasma(230, 430, "branco"),
            Fantasma(250, 720, "branco"),
            Fantasma(400, 250, "branco"),

            Fantasma(750, 380, "roxo"),
            Fantasma(800, 720, "roxo"),
            Fantasma(1050, 400, "roxo"),

            Fantasma(450, 720, "azul"),
            Fantasma(450, 360, "azul"),
            Fantasma(60, 350, "azul"),

            Fantasma(900, 430, "rosa"),
            Fantasma(600, 350, "rosa"),
            Fantasma(950, 780, "rosa"),
        ]

        jogador.lives = 3
        jogador.invulnerable_until = 0

        self.tempo_cruz_inicio = None
        self.tempo_cruz_restante = self.TEMPO_FASE_CRUZ

        self.cruz_ativa = False
        self.cruz_vitoria = False
        self.cruz_game_over = False
        self.cruz_saida_alcancada = False

    def atualizar(self, jogador, paredes, pausado, chegada_pendente, dt):
        # O cronômetro só começa depois da cutscene de chegada
        if (
            self.tempo_cruz_inicio is None
            and not chegada_pendente
            and not pausado
        ):

            self.tempo_cruz_inicio = pygame.time.get_ticks()
            self.cruz_ativa = True

        if (
            not self.cruz_ativa
            or self.cruz_vitoria
            or self.cruz_game_over
            or self.tempo_cruz_inicio is None
        ):
            return

        # pausa o cronometro enquanto o inventario ou mapa estiver aberto
        if pausado:
            self.tempo_cruz_inicio += dt
            return

        tempo_decorrido = (
            pygame.time.get_ticks()
            - self.tempo_cruz_inicio
        ) // 1000

        self.tempo_cruz_restante = max(
            0,
            self.TEMPO_FASE_CRUZ - tempo_decorrido,
        )

        # Os fantasmas ficam parados enquanto uma tela do jogo está aberta
        if not pausado:

            for fantasma in self.fantasmas_cruz:

                fantasma.move(
                    paredes
                )

                if jogador.rect.colliderect(
                    fantasma.rect
                ):
                    jogador.take_damage()

        if jogador.lives <= 0:

            jogador.lives = 0
            self.cruz_game_over = True
            self.cruz_ativa = False

        elif self.tempo_cruz_restante <= 0:

            self.fantasmas_cruz.clear()
            self.cruz_vitoria = True
            self.cruz_ativa = False

    def desenhar_fundo(self, tela, jogador):
        if self.cruz_vitoria:
            tela.blit(
                self.fundo_cruz_dia,
                (0, 0),
            )
        else:
            tela.blit(
                self.fundo_cruz_noite,
                (0, 0),
            )

        # Camada de trás do monumento
        if jogador.rect.bottom < 510:

            if self.cruz_vitoria:

                tela.blit(
                    self.monumento_cruz_dia,
                    self.monumento_dia_rect,
                )

            else:

                tela.blit(
                    self.monumento_cruz_noite,
                    (0, 0),
                )

    def desenhar_fantasmas(self, tela):
        for fantasma in self.fantasmas_cruz:
            fantasma.draw(tela)

    def desenhar_frente(self, tela, jogador):
        if jogador.rect.bottom >= 510:

            if self.cruz_vitoria:

                tela.blit(
                    self.monumento_cruz_dia,
                    self.monumento_dia_rect,
                )

            else:

                tela.blit(
                    self.monumento_cruz_noite,
                    (0, 0),
                )

        # Saída depois de amanhecer
        if self.cruz_vitoria:

            pygame.draw.polygon(
                tela,
                (255, 240, 170),
                [
                    (600, 825),
                    (580, 850),
                    (592, 850),
                    (592, 870),
                    (608, 870),
                    (608, 850),
                    (620, 850),
                ],
            )

            if jogador.rect.colliderect(self.cruz_saida):
                self.cruz_saida_alcancada = True

        texto_tempo = self.fonte_cruz.render(
            f"AMANHECER: {self.tempo_cruz_restante}s",
            True,
            (255, 255, 255),
        )

        texto_vidas = self.fonte_cruz.render(
            f"VIDAS: {max(0, jogador.lives)}",
            True,
            (255, 255, 255),
        )

        tela.blit(
            texto_tempo,
            (35, 30),
        )

        tela.blit(
            texto_vidas,
            (35, 70),
        )

        if self.cruz_vitoria:

            mensagem = self.fonte_cruz.render(
                "FASE CONCLUIDA!",
                True,
                (255, 240, 170),
            )

            tela.blit(
                mensagem,
                mensagem.get_rect(
                    center=(WIDTH // 2, 120)
                ),
            )

            dica = self.fonte_comandos_mapa.render(
                "Vá até a saída ou pressione M para abrir o mapa",
                True,
                (255, 255, 255),
            )

            tela.blit(
                dica,
                dica.get_rect(
                    center=(WIDTH // 2, 165)
                ),
            )

        elif self.cruz_game_over:

            mensagem = self.fonte_cruz.render(
                "GAME OVER - PRESSIONE R",
                True,
                (255, 80, 80),
            )

            tela.blit(
                mensagem,
                mensagem.get_rect(
                    center=(WIDTH // 2, 120)
                ),
            )

        return self.cruz_saida_alcancada

    def usar_queijo(self, jogador, item_id):
        if (
            not self.cruz_ativa
            or self.cruz_vitoria
            or self.cruz_game_over
        ):
            mensagem = (
                "Só posso consumir o queijo durante a fase da Cruz do Patrão."
            )
        elif jogador.lives < 1:
            mensagem = (
                "O queijo só pode ser consumido quando eu tiver pelo menos 1 vida."
            )
        else:
            jogador.lives += 2
            jogador.remover_item(item_id)
            mensagem = "Queijo consumido! Ganhei 2 vidas."
        return mensagem


def criar_cruz(retangulo, paredes_limites_destinos):

    paredes_cruz_patrao = [
        *paredes_limites_destinos,

        retangulo(0, 0, WIDTH, 230),

        retangulo(470, 420, 730, 580),

        retangulo(180, 325, 425, 350),
        retangulo(725, 325, 965, 350),

        retangulo(125, 655, 540, 685),
        retangulo(725, 655, 1020, 685),

        retangulo(140, 330, 165, 455),
        retangulo(140, 530, 165, 655),
        retangulo(980, 330, 1005, 455),
        retangulo(980, 530, 1005, 655),

        retangulo(310, 445, 350, 590),
        retangulo(850, 445, 890, 590),
    ]

    cutscene_onibus_cruz_patrao = [
        {
            "tipo": "cutscene",
            "imagem": "src/imagens/onibus_1.jpeg",
            "texto": None,
        },
        {
            "tipo": "cutscene",
            "imagem": "src/imagens/onibus_1.jpeg",
            "texto": "Será que a vovó foi passear perto do mar?",
        },
        {
            "tipo": "cutscene",
            "imagem": "src/imagens/onibus_2.jpeg",
            "texto": None,
        },
        {
            "tipo": "cutscene",
            "imagem": "src/imagens/onibus_2.jpeg",
            "texto": "Ela sempre gostou de ver o mar. Vou procurar por lá.",
        },
        {
            "tipo": "cutscene",
            "imagem": "src/imagens/onibus_cruz_patrao.jpeg",
            "texto": None,
        },
        {
            "tipo": "cutscene",
            "imagem": "src/imagens/onibus_cruz_patrao.jpeg",
            "texto": "Cheguei na Cruz do Patrão. Será que ela está aqui?",
        },
    ]

    return {
        "imagem": "src/imagens/Praça Costeira com Monumento e Barcos.png",
        "spawn": (600, 760),
        "paredes": paredes_cruz_patrao,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],
        "saidas": [],
        "cutscene_chegada": cutscene_onibus_cruz_patrao,
    }
