from pathlib import Path

import pygame


class NPC:
    DIRECOES = ("south", "south-east", "south-west")

    def __init__(
        self,
        identificador,
        nome,
        pasta_sprites,
        posicao,
        area_interacao,
        texto,
        acao=None,
        escala=1.7,
        intervalo_ms=1800,
        sequencia_direcoes=None,
        fase=0,
        colisao=True,  # NOVO: False = o jogador atravessa o NPC
    ):
        self.identificador = identificador
        self.nome = nome
        self.pasta_sprites = pasta_sprites
        self.posicao = pygame.Vector2(posicao)
        self.area_interacao = area_interacao
        self.texto = texto
        self.acao = acao
        self.escala = escala
        self.intervalo_ms = intervalo_ms
        self.sequencia_direcoes = sequencia_direcoes or (
            "south",
            "south",
            "south",
            "south-east",
            "south",
            "south-west",
        )
        if any(
            direcao not in self.DIRECOES
            for direcao in self.sequencia_direcoes
        ):
            raise ValueError(
                "A sequência do NPC contém uma direção inválida."
            )
        self.direcao = "south"
        self.indice_direcao = fase % len(
            self.sequencia_direcoes
        )
        self.direcao = self.sequencia_direcoes[
            self.indice_direcao
        ]
        self.proxima_mudanca = (
            pygame.time.get_ticks() + intervalo_ms
        )
        self.sprites = None

        # ALTERADO: caixa de colisão menor (40x16 nos pés, antes 56x34)
        self.colisao = colisao
        self.area_colisao = pygame.Rect(
            round(posicao[0] - 20),
            round(posicao[1] - 16),
            40,
            16,
        )

    def carregar_sprites(self):
        sprites = {}

        for direcao in self.DIRECOES:
            caminho = Path(self.pasta_sprites) / f"{direcao}.png"
            imagem = pygame.image.load(str(caminho)).convert_alpha()
            largura = max(1, round(imagem.get_width() * self.escala))
            altura = max(1, round(imagem.get_height() * self.escala))
            sprites[direcao] = pygame.transform.scale(
                imagem,
                (largura, altura),
            )

        self.sprites = sprites

    def update(self):
        agora = pygame.time.get_ticks()
        if agora < self.proxima_mudanca:
            return

        self.indice_direcao = (
            self.indice_direcao + 1
        ) % len(self.sequencia_direcoes)
        self.direcao = self.sequencia_direcoes[
            self.indice_direcao
        ]
        self.proxima_mudanca = agora + self.intervalo_ms

    def esta_ao_alcance(self, jogador):
        return jogador.rect.colliderect(self.area_interacao)

    def interagir(self, jogador):
        if not self.esta_ao_alcance(jogador):
            return None
        return self.texto

    def draw(self, tela):
        if self.sprites is None:
            raise RuntimeError(
                f"Sprites do NPC {self.nome} não foram carregadas."
            )

        sprite = self.sprites[self.direcao]
        retangulo = sprite.get_rect(
            midbottom=(
                round(self.posicao.x),
                round(self.posicao.y),
            )
        )
        tela.blit(sprite, retangulo)


class Morador(NPC):

    def __init__(
        self,
        identificador,
        nome,
        pasta_sprites,
        posicao,
        area_interacao,
        texto,
        acao=None,
        escala=1.7,
        intervalo_ms=1800,
        sequencia_direcoes=None,
        fase=0,
        passos=None,
        visivel=True,
        colisao=True,  # NOVO
    ):
        super().__init__(
            identificador,
            nome,
            pasta_sprites,
            posicao,
            area_interacao,
            texto,
            acao,
            escala,
            intervalo_ms,
            sequencia_direcoes,
            fase,
            colisao,  # NOVO
        )
        self.passos = passos or []
        self.visivel = visivel
        self.conversou = False