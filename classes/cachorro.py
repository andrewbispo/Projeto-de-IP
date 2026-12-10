import math
from pathlib import Path

import pygame


class Cachorro:
    # Ordem dos ângulos: 0° = leste, 90° = sul (o eixo y do pygame cresce para baixo)
    DIRECOES = [
        "east",
        "south-east",
        "south",
        "south-west",
        "west",
        "north-west",
        "north",
        "north-east",
    ]

    def __init__(
        self,
        pontos,
        velocidade=1.5,
        escala=1.8,
        pausa_ms=1500,
        desaparecer_no_fim=False,
        pasta="src/sprites/cachorro",
    ):
        if len(pontos) < 2:
            raise ValueError("O cachorro precisa de pelo menos 2 pontos.")

        # Pontos do caminho: (x, y) é onde ficam as PATAS do cachorro
        self.pontos = [pygame.Vector2(p) for p in pontos]
        self.pos = pygame.Vector2(self.pontos[0])
        self.indice_alvo = 1

        self.velocidade = velocidade
        self.pausa_ms = pausa_ms
        self.parado_ate = 0

        # Se True, ao chegar no último ponto o cachorro some (não volta a andar)
        self.desaparecer_no_fim = desaparecer_no_fim
        self.visivel = True

        self.direcao = "south"
        self.andando = False
        self.sprites = self.carregar_sprites(pasta, escala)

    def carregar_sprites(self, pasta, escala):
        sprites = {}

        for nome in self.DIRECOES:
            imagem = pygame.image.load(str(Path(pasta) / f"{nome}.png"))
            largura = max(1, round(imagem.get_width() * escala))
            altura = max(1, round(imagem.get_height() * escala))
            sprites[nome] = pygame.transform.scale(imagem, (largura, altura))

        return sprites

    def direcao_do_movimento(self, vetor):
        angulo = math.degrees(math.atan2(vetor.y, vetor.x)) % 360
        indice = round(angulo / 45) % 8
        return self.DIRECOES[indice]

    def reiniciar(self):
        """Volta para o primeiro ponto e reaparece."""
        self.pos = pygame.Vector2(self.pontos[0])
        self.indice_alvo = 1
        self.parado_ate = 0
        self.andando = False
        self.visivel = True

    def update(self):
        if not self.visivel:
            return

        agora = pygame.time.get_ticks()

        # Fica parado um tempinho quando chega em um ponto
        if agora < self.parado_ate:
            self.andando = False
            return

        alvo = self.pontos[self.indice_alvo]
        vetor = alvo - self.pos

        if vetor.length() <= self.velocidade:
            self.pos = pygame.Vector2(alvo)

            if self.desaparecer_no_fim and self.indice_alvo == len(self.pontos) - 1:
                self.visivel = False
                self.andando = False
                return

            self.indice_alvo = (self.indice_alvo + 1) % len(self.pontos)
            self.parado_ate = agora + self.pausa_ms
            self.andando = False
            return

        self.direcao = self.direcao_do_movimento(vetor)
        vetor.scale_to_length(self.velocidade)
        self.pos += vetor
        self.andando = True

    def draw(self, tela):
        if not self.visivel:
            return

        sprite = self.sprites[self.direcao]

        # Pulinho leve enquanto anda
        pulo = 0
        if self.andando:
            pulo = round(abs(math.sin(pygame.time.get_ticks() / 110)) * 3)

        retangulo = sprite.get_rect(
            midbottom=(round(self.pos.x), round(self.pos.y) - pulo)
        )
        tela.blit(sprite, retangulo)