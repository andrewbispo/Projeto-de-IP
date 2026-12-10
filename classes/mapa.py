
import pygame
from settings import WIDTH, HEIGHT


class SistemaMapa:

    def __init__(self):

        self.aberto = False

        # Carrega a imagem do mapa
        imagem_mapa = pygame.image.load(
            "src/imagens/Mapa de Recife em Pixel Art.png"
        ).convert()

        # Calcula a escala mantendo a proporção
        self.escala = min(
            WIDTH / imagem_mapa.get_width(),
            HEIGHT / imagem_mapa.get_height(),
        )

        tamanho_mapa = (
            round(imagem_mapa.get_width() * self.escala),
            round(imagem_mapa.get_height() * self.escala),
        )

        self.imagem = pygame.transform.scale(
            imagem_mapa, tamanho_mapa
        )

        self.rect = self.imagem.get_rect(
            center=(WIDTH // 2, HEIGHT // 2)
        )

        self.fonte = pygame.font.Font(
            "src/fontes/PixelifySans.ttf", 16
        )

        # Destinos disponíveis no mapa
        self.destinos = [
            {
                "cena": "casa",
                "tecla": pygame.K_0,
                "area": pygame.Rect(62, 1022, 286, 108),
            },
            {
                "cena": "mercado_sao_jose",
                "tecla": pygame.K_1,
                "area": pygame.Rect(356, 1022, 288, 108),
            },
            {
                "cena": "cruz_patrao",
                "tecla": pygame.K_2,
                "area": pygame.Rect(650, 1022, 298, 108),
            },
            {
                "cena": "jardim_botanico",
                "tecla": pygame.K_3,
                "area": pygame.Rect(956, 1022, 280, 108),
            },
        ]

    # Abre o mapa
    def abrir(self):
        self.aberto = True

    # Fecha o mapa
    def fechar(self):
        self.aberto = False

    # Identifica o destino selecionado pelo mouse
    def destino_no_ponto(self, posicao):

        if not self.rect.collidepoint(posicao):
            return None

        coordenada_mapa = (
            int((posicao[0] - self.rect.left) / self.escala),
            int((posicao[1] - self.rect.top) / self.escala),
        )

        for destino in self.destinos:
            if destino["area"].collidepoint(coordenada_mapa):
                return destino

        return None

    # Identifica o destino selecionado pelo teclado
    def destino_por_tecla(self, tecla):

        for destino in self.destinos:
            if tecla == destino["tecla"]:
                return destino

        return None

    @staticmethod
    def mapa_disponivel(jogador, cena, interacoes):
        if cena == "mercado_sao_jose":
            return True

        if cena != "rua":
            return False

        return any(
            interacao.get("id") == "parada_onibus"
            and jogador.rect.colliderect(interacao["area"])
            for interacao in interacoes
        )

    # Desenha o mapa e os comandos na tela
    def desenhar(self, tela):

        if not self.aberto:
            return

        tela.fill((18, 14, 30))

        tela.blit(self.imagem, self.rect)

        texto = "0-3: escolher  |  Clique: viajar  |  Esc: fechar"

        dica = self.fonte.render(
            texto, True, (255, 255, 255)
        )

        dica_rect = dica.get_rect(
            center=(
                WIDTH // 2,
                self.rect.bottom - 34,
            )
        )

        sombra = self.fonte.render(
            texto, True, (45, 28, 38)
        )

        tela.blit(sombra, dica_rect.move(1, 1))
        tela.blit(dica, dica_rect)

