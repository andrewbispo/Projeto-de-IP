from typing import Optional, Tuple

import pygame
from player import Player


class Coletavel:
    def __init__(
        self,
        item_id: str,
        nome: str,
        imagem: Optional[str],
        posicao: Tuple[int, int],
        tamanho: Tuple[int, int],
        rotacao: int,
        area_interacao: pygame.Rect,
        coletavel_no_chao: bool = True,
        passos: Optional[list] = None,
        texto_releitura: Optional[str] = None,
        valor_moedas: int = 0,
    ):
        if valor_moedas < 0:
            raise ValueError("O valor em moedas não pode ser negativo.")

        self.item_id = item_id
        self.nome = nome
        self.imagem = imagem
        self.posicao = posicao
        self.tamanho = tamanho
        self.rotacao = rotacao
        self.area_interacao = area_interacao
        self.sprite: Optional[pygame.Surface] = None
        self.coletavel_no_chao = coletavel_no_chao
        self.passos = passos if passos is not None else []
        self.texto_releitura = texto_releitura
        self.valor_moedas = valor_moedas

    def carregar_sprite(self):
        if self.imagem is None:
            return

        sprite = pygame.image.load(self.imagem).convert_alpha()
        self.sprite = pygame.transform.scale(sprite, self.tamanho)
        if self.rotacao:
            self.sprite = pygame.transform.rotate(self.sprite, self.rotacao)

    def esta_ao_alcance(self, jogador: Player) -> bool:
        return jogador.rect.colliderect(self.area_interacao)

    def esta_coletado(self, jogador: Player) -> bool:
        if self.valor_moedas:
            return self.item_id in jogador.coletaveis_coletados
        return jogador.possui_item(self.item_id)

    def conceder_recompensa(self, jogador: Player) -> bool:
        if self.valor_moedas:
            return jogador.adicionar_lulacoins(
                self.valor_moedas,
                self.item_id,
            )

        jogador.adicionar_item(self.item_id)
        return True

    def interagir(self, jogador: Player) -> bool:
        if not self.esta_ao_alcance(jogador):
            return False
        if self.esta_coletado(jogador):
            return False

        return self.conceder_recompensa(jogador)

    def desenhar(self, tela: pygame.Surface, jogador: Player):
        if not self.coletavel_no_chao or self.esta_coletado(jogador):
            return
        if self.imagem is None:
            return
        if self.sprite is None:
            raise RuntimeError(f"A sprite do coletável {self.item_id} não foi carregada.")

        tela.blit(self.sprite, self.sprite.get_rect(center=self.posicao))
