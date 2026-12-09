import pygame


class InterfaceInventario:
    SLOTS = (
        (120, 90), (300, 90), (480, 90),
        (120, 250), (300, 250), (480, 250),
        (120, 420), (300, 420), (480, 420),
    )

    def __init__(self, largura_tela, altura_tela, sprites, fonte):
        self.largura_tela = largura_tela
        self.altura_tela = altura_tela
        self.painel = pygame.image.load(
            "src/imagens/inventario_layout.png"
        ).convert_alpha()
        self.fonte = fonte
        self.inventario_aberto = False
        self.sprites = self._preparar_sprites(sprites)

        icone_moedas = sprites.get("dinheiro")
        self.icone_moedas = (
            pygame.transform.smoothscale(icone_moedas, (32, 32))
            if icone_moedas is not None
            else None
        )

    @staticmethod
    def _preparar_sprites(sprites):
        sprites_preparados = {}

        for item_id, sprite in sprites.items():
            if sprite is None:
                continue

            largura, altura = sprite.get_size()
            escala = min(64 / largura, 64 / altura)
            tamanho = (
                max(1, round(largura * escala)),
                max(1, round(altura * escala)),
            )
            sprites_preparados[item_id] = pygame.transform.scale(
                sprite,
                tamanho,
            )

        return sprites_preparados

    def alternar(self):
        self.inventario_aberto = not self.inventario_aberto

    def fechar(self):
        self.inventario_aberto = False

    def item_na_posicao(self, posicao, inventario):
        painel_x = (
            self.largura_tela - self.painel.get_width()
        ) // 2
        painel_y = (
            self.altura_tela - self.painel.get_height()
        ) // 2

        for indice, item_id in enumerate(sorted(inventario)):
            if indice >= len(self.SLOTS):
                break

            x, y = self.SLOTS[indice]
            area_slot = pygame.Rect(
                painel_x + x - 64,
                painel_y + y - 64,
                128,
                128,
            )

            if area_slot.collidepoint(posicao):
                return item_id

        return None

    def desenhar_inventario(self, tela, jogador):
        if not self.inventario_aberto:
            return

        painel_x = (
            self.largura_tela - self.painel.get_width()
        ) // 2
        painel_y = (
            self.altura_tela - self.painel.get_height()
        ) // 2

        tela.blit(self.painel, (painel_x, painel_y))

        for indice, item_id in enumerate(sorted(jogador.inventario)):
            if indice >= len(self.SLOTS):
                break

            sprite = self.sprites.get(item_id)
            if sprite is None:
                continue

            x, y = self.SLOTS[indice]
            rect = sprite.get_rect(
                center=(painel_x + x, painel_y + y)
            )
            tela.blit(sprite, rect)

    def desenhar_hud_moedas(self, tela, quantidade):
        texto = self.fonte.render(
            f"{quantidade} LulaCoins",
            False,
            (60, 35, 25),
        )
        largura = max(210, texto.get_width() + 76)
        painel = pygame.Rect(
            20,
            self.altura_tela - 74,
            largura,
            54,
        )

        pygame.draw.rect(
            tela,
            (60, 35, 25),
            painel.inflate(4, 4),
            border_radius=8,
        )
        pygame.draw.rect(
            tela,
            (251, 228, 192),
            painel,
            border_radius=6,
        )
        pygame.draw.rect(
            tela,
            (150, 100, 55),
            painel.inflate(-6, -6),
            width=2,
            border_radius=4,
        )

        if self.icone_moedas is not None:
            icone_rect = self.icone_moedas.get_rect(
                midleft=(painel.left + 12, painel.centery)
            )
            tela.blit(self.icone_moedas, icone_rect)
            texto_x = icone_rect.right + 10
        else:
            texto_x = painel.left + 14

        tela.blit(
            texto,
            texto.get_rect(
                midleft=(texto_x, painel.centery)
            ),
        )
