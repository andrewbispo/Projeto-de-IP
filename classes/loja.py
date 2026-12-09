import pygame

from classes.coletavel import Coletavel


class Loja:
    def __init__(
        self,
        largura_tela,
        altura_tela,
        produto: Coletavel,
        preco,
        descricao,
        fonte_titulo,
        fonte_nome,
        fonte_texto,
        titulo="LOJA",
    ):
        if preco < 0:
            raise ValueError("O preço da loja não pode ser negativo.")

        self.item_id = produto.item_id
        self.nome_item = produto.nome
        self.preco = preco
        self.descricao = descricao
        self.titulo = titulo
        self.janela = pygame.Rect(
            (largura_tela - 660) // 2,
            (altura_tela - 360) // 2,
            660,
            360,
        )
        self.botao_comprar = pygame.Rect(
            self.janela.left + 30,
            self.janela.bottom - 64,
            350,
            48,
        )
        self.botao_fechar = pygame.Rect(
            self.janela.left + 398,
            self.janela.bottom - 64,
            232,
            48,
        )
        self.fonte_titulo = fonte_titulo
        self.fonte_nome = fonte_nome
        self.fonte_texto = fonte_texto
        self.icone = (
            pygame.transform.smoothscale(produto.sprite, (80, 80))
            if produto.sprite is not None
            else None
        )
        self.sobreposicao = pygame.Surface(
            (largura_tela, altura_tela),
            pygame.SRCALPHA,
        )
        self.sobreposicao.fill((20, 15, 10, 160))
        self.aberta = False
        self.mensagem = ""
        self.compra_realizada = False

    def abrir(self):
        self.aberta = True
        self.mensagem = ""
        self.compra_realizada = False

    def fechar(self):
        self.aberta = False

    def comprar(self, jogador):
        if jogador.possui_item(self.item_id):
            self.mensagem = (
                f"Você já tem {self.nome_item} no inventário."
            )
            self.compra_realizada = False
        elif jogador.lulacoins < self.preco:
            self.mensagem = "Saldo insuficiente."
            self.compra_realizada = False
        else:
            jogador.lulacoins -= self.preco
            jogador.adicionar_item(self.item_id)
            self.mensagem = (
                f"{self.nome_item} comprado e guardado no inventário!"
            )
            self.compra_realizada = True

    def processar_clique(self, posicao, jogador):
        if self.botao_comprar.collidepoint(posicao):
            self.comprar(jogador)
        elif (
            self.botao_fechar.collidepoint(posicao)
            or not self.janela.collidepoint(posicao)
        ):
            self.fechar()

    def processar_tecla(self, tecla, jogador):
        if tecla == pygame.K_ESCAPE:
            self.fechar()
        elif tecla in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self.comprar(jogador)

    def _desenhar_botao(self, tela, area, texto, cor):
        pygame.draw.rect(
            tela,
            (83, 53, 29),
            area,
            border_radius=8,
        )
        pygame.draw.rect(
            tela,
            cor,
            area.inflate(-4, -4),
            border_radius=6,
        )
        imagem_texto = self.fonte_texto.render(
            texto,
            False,
            (60, 35, 25),
        )
        tela.blit(
            imagem_texto,
            imagem_texto.get_rect(center=area.center),
        )

    def desenhar(self, tela, jogador):
        if not self.aberta:
            return

        tela.blit(self.sobreposicao, (0, 0))
        pygame.draw.rect(
            tela,
            (60, 35, 25),
            self.janela.inflate(6, 6),
            border_radius=14,
        )
        pygame.draw.rect(
            tela,
            (251, 228, 192),
            self.janela,
            border_radius=12,
        )
        pygame.draw.rect(
            tela,
            (150, 100, 55),
            self.janela.inflate(-8, -8),
            width=2,
            border_radius=9,
        )

        imagem_titulo = self.fonte_titulo.render(
            self.titulo,
            False,
            (110, 55, 20),
        )
        tela.blit(
            imagem_titulo,
            imagem_titulo.get_rect(
                center=(self.janela.centerx, self.janela.top + 38)
            ),
        )

        if self.icone is not None:
            tela.blit(
                self.icone,
                self.icone.get_rect(
                    topleft=(self.janela.left + 38, self.janela.top + 91)
                ),
            )

        textos = (
            (
                self.nome_item,
                self.janela.top + 102,
                self.fonte_nome,
            ),
            (
                self.descricao,
                self.janela.top + 145,
                self.fonte_texto,
            ),
            (
                f"Preço: {self.preco} LulaCoins",
                self.janela.top + 178,
                self.fonte_texto,
            ),
            (
                f"Seu saldo: {jogador.lulacoins} LulaCoins",
                self.janela.top + 207,
                self.fonte_texto,
            ),
        )

        for texto, y, fonte in textos:
            imagem_texto = fonte.render(
                texto,
                False,
                (60, 35, 25),
            )
            tela.blit(
                imagem_texto,
                imagem_texto.get_rect(
                    midleft=(self.janela.left + 142, y)
                ),
            )

        if self.mensagem:
            cor_mensagem = (
                (55, 110, 45)
                if self.compra_realizada
                else (150, 55, 35)
            )
            imagem_mensagem = self.fonte_texto.render(
                self.mensagem,
                False,
                cor_mensagem,
            )
            tela.blit(
                imagem_mensagem,
                imagem_mensagem.get_rect(
                    center=(self.janela.centerx, self.janela.top + 253)
                ),
            )

        self._desenhar_botao(
            tela,
            self.botao_comprar,
            "COMPRAR (ENTER)",
            (244, 194, 77),
        )
        self._desenhar_botao(
            tela,
            self.botao_fechar,
            "FECHAR (ESC)",
            (224, 203, 169),
        )
