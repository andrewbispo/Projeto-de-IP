
import pygame
from sys import exit

from classes.coletavel import Coletavel
from player import Player
from cenas import cenarios
from settings import WIDTH, HEIGHT


pygame.init()

janela = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pelas Ruas Que Andei")

relogio = pygame.time.Clock()


# Carrega as imagens
tela_inicial = pygame.image.load(
    "src/imagens/Tela_inicial.jpg"
).convert()

tela_inicial = pygame.transform.scale(
    tela_inicial, (WIDTH, HEIGHT)
)

fundos = {}

for nome, info in cenarios.items():
    imagem = pygame.image.load(info["imagem"]).convert()
    fundos[nome] = pygame.transform.scale(
        imagem, (WIDTH, HEIGHT)
    )


caixa_dialogo = pygame.image.load(
    "src/imagens/caixa_dialogo.png"
).convert_alpha()

painel_inventario = pygame.image.load(
    "src/imagens/inventario_layout.png"
).convert_alpha()


# Carrega os sprites dos coletáveis
for info in cenarios.values():
    for item in info["coletaveis"]:
        item.carregar_sprite()

sprites_inventario = {}

for info in cenarios.values():
    for item in info["coletaveis"]:
        sprites_inventario[item.item_id] = item.sprite

# Personagem
jogador = Player(850, 640)


def posicionar_jogador(jogador, nome_cena):
    spawn_x, spawn_y = cenarios[nome_cena]["spawn"]
    jogador.rect.topleft = (spawn_x, spawn_y)


# Variáveis do jogo
cena = "inicio"
inventario_aberto = False
dialogo_aberto = False

texto_dialogo = "Minha avó ama plantas. Elas estão por toda a parte."

fonte_item = pygame.font.Font(None, 30)

nomes_itens = {
    item.item_id: item.nome
    for info in cenarios.values()
    for item in info["coletaveis"]
}


# Botões da tela inicial
botao_jogar = pygame.Rect(444, 394, 310, 124)
botao_sair = pygame.Rect(443, 537, 312, 122)
botao_creditos = pygame.Rect(953, 777, 199, 78)


# Procura o objeto mais próximo para interagir
def interagir(jogador, interacoes, coletaveis):
    mais_proximo = None
    distancia_min = None

    alvos = [
        (interacao["area"], interacao)
        for interacao in interacoes
    ]

    alvos.extend(
        (coletavel.area_interacao, coletavel)
        for coletavel in coletaveis
        if not jogador.possui_item(coletavel.item_id)
    )

    for area_objeto, alvo in alvos:
        if jogador.rect.colliderect(area_objeto):
            diferenca_x = jogador.rect.centerx - area_objeto.centerx
            diferenca_y = jogador.rect.centery - area_objeto.centery

            distancia = diferenca_x ** 2 + diferenca_y ** 2

            if distancia_min is None or distancia < distancia_min:
                distancia_min = distancia
                mais_proximo = alvo

    return mais_proximo


game_ativo = True

while game_ativo:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            game_ativo = False

        if evento.type == pygame.MOUSEBUTTONDOWN:

            if cena == "inicio":

                if botao_jogar.collidepoint(evento.pos):
                    cena = "casa"
                    posicionar_jogador(jogador, cena)

                elif botao_sair.collidepoint(evento.pos):
                    game_ativo = False

                elif botao_creditos.collidepoint(evento.pos):
                    cena = "creditos"

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_TAB and cena in cenarios:
                inventario_aberto = not inventario_aberto

            elif (
                evento.key == pygame.K_e
                and cena in cenarios
                and not inventario_aberto
            ):

                if dialogo_aberto:
                    dialogo_aberto = False

                else:
                    info = cenarios[cena]

                    # Primeiro verifica se o personagem está em uma saída
                    saida = info.get("saida")

                    if saida and jogador.rect.colliderect(saida["area"]):
                        destino = saida["destino"]

                        cena = destino
                        posicionar_jogador(jogador, destino)

                    else:
                        # Se não estiver na saída, interage com os objetos
                        alvo = interagir(
                            jogador,
                            info["interacoes"],
                            info["coletaveis"],
                        )

                        if isinstance(alvo, Coletavel):
                            alvo.interagir(jogador)

                        elif alvo:
                            texto_dialogo = alvo["texto"]
                            dialogo_aberto = True


    # Desenha a tela inicial
    if cena == "inicio":
        janela.blit(tela_inicial, (0, 0))

    # Desenha os cenários
    elif cena in cenarios:

        info = cenarios[cena]

        teclas = pygame.key.get_pressed()

        jogador.move(teclas, info["paredes"])
        jogador.update()

        janela.blit(fundos[cena], (0, 0))

        # Sobreposição dos móveis
        for area, base in info["sobreposicao"]:

            if jogador.rect.bottom < base:
                janela.blit(
                    fundos[cena],
                    area.topleft,
                    area,
                )

        # Coletáveis
        for item in info["coletaveis"]:
            item.desenhar(janela, jogador)

        jogador.draw(janela)


    # Inventário
    if inventario_aberto:

        painel_x = (
            WIDTH - painel_inventario.get_width()
        ) // 2

        painel_y = (
            HEIGHT - painel_inventario.get_height()
        ) // 2

        janela.blit(
            painel_inventario,
            (painel_x, painel_y),
        )

        for indice, item_id in enumerate(sorted(jogador.inventario)):
            sprite = sprites_inventario.get(item_id)

            if sprite:
                sprite_inv = pygame.transform.scale(
                    sprite,
                    (40, 40)
                )

                janela.blit(
                    sprite_inv,
                    (
                        painel_x + 20,
                        painel_y + 80 + indice * 50
                    )
                )


    # Caixa de diálogo
    if dialogo_aberto:

        caixa_rect = caixa_dialogo.get_rect(
            midbottom=(WIDTH // 2, HEIGHT - 20)
        )

        janela.blit(caixa_dialogo, caixa_rect)

        texto = fonte_item.render(
            texto_dialogo,
            True,
            (35, 35, 35),
        )

        janela.blit(
            texto,
            (caixa_rect.x + 38, caixa_rect.y + 72),
        )


    pygame.display.flip()
    relogio.tick(60)


pygame.quit()
exit()
