
import pygame
import random 
from pathlib import Path

class Fantasma:
    def __init__(self, x, y, cor):
        caminho = Path(__file__).parent / "imagens" / f"fantasma_{cor}.png"

        # tamanho do fantasma
        self.imagem = pygame.image.load(str(caminho)).convert_alpha()
        self.imagem = pygame.transform.scale(self.imagem, (45, 50))

        # posicao inicial e velocidade do fantasma
        self.rect = self.imagem.get_rect(topleft=(x, y))
        self.speed = 3

        self.direcoes = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        # direcao aleatoria inicial
        self.direcao = random.choice(self.direcoes)
        self.ultimo_sorteio = pygame.time.get_ticks()

    def draw(self, tela):
        tela.blit(self.imagem, self.rect)

    def move(self, paredes):
        tempo_atual = pygame.time.get_ticks()

        # sorteio de direcao dos fantasmas
        if tempo_atual - self.ultimo_sorteio >= 250:
            self.direcao = random.choice(self.direcoes)
            self.ultimo_sorteio = tempo_atual

        self.rect.x += self.direcao[0] * self.speed
        self.rect.y += self.direcao[1] * self.speed

        if any(self.rect.colliderect(parede) for parede in paredes):
            dx = self.direcao[0]
            dy = self.direcao[1]

            if dx != 0:
                self.rect.x -= dx * self.speed
                self.direcao = (-dx, 0)
            elif dy != 0:
                self.rect.y -= dy * self.speed
                self.direcao = (0, -dy)
