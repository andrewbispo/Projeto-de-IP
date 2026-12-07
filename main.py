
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


# Carrega a tela inicial
tela_inicial = pygame.image.load(
    "src/imagens/Tela_inicial.jpg"
).convert()

tela_inicial = pygame.transform.scale(
    tela_inicial, (WIDTH, HEIGHT)
)


# Carrega os fundos dos cenários
fundos = {}

for nome, info in cenarios.items():

    imagem = pygame.image.load(
        info["imagem"]
    ).convert()

    fundos[nome] = pygame.transform.scale(
        imagem, (WIDTH, HEIGHT)
    )


# Carrega elementos da interface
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


# Cria o personagem
jogador = Player(850, 640)


# Posiciona o personagem ao trocar de cenário
def posicionar_jogador(jogador, nome_cena):

    spawn_x, spawn_y = cenarios[nome_cena]["spawn"]

    jogador.rect.topleft = (spawn_x, spawn_y)


# Variáveis do jogo
cena = "inicio"

inventario_aberto = False
dialogo_aberto = False

texto_dialogo = ""

fonte_item = pygame.font.Font(None, 30)
fonte_creditos = pygame.font.Font(None, 42)


# Nomes dos itens do inventário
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

            diferenca_x = (
                jogador.rect.centerx - area_objeto.centerx
            )

            diferenca_y = (
                jogador.rect.centery - area_objeto.centery
            )

            distancia = (
                diferenca_x ** 2 + diferenca_y ** 2
            )

            if (
                distancia_min is None
                or distancia < distancia_min
            ):

                distancia_min = distancia
                mais_proximo = alvo

    return mais_proximo


# Verifica se o personagem está em alguma saída
def verificar_saida(info):

    for saida in info.get("saidas", []):

        if jogador.rect.colliderect(saida["area"]):

            destino = saida["destino"]

            requisitos = saida.get("requisitos", [])

            # Verifica se ainda faltam itens
            itens_faltando = [
                item
                for item in requisitos
                if not jogador.possui_item(item)
            ]

            if itens_faltando:

                nomes_faltando = [
                    nomes_itens.get(item, item)
                    for item in itens_faltando
                ]

                mensagem = (
                    "Ainda preciso encontrar: "
                    + ", ".join(nomes_faltando)
                    + "."
                )

                return None, mensagem

            return destino, None

    return None, None


# Loop principal
game_ativo = True

while game_ativo:

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            game_ativo = False


        # Eventos do mouse
        if evento.type == pygame.MOUSEBUTTONDOWN:

            if cena == "inicio":

                if botao_jogar.collidepoint(evento.pos):

                    cena = "casa"
                    posicionar_jogador(jogador, cena)

                elif botao_sair.collidepoint(evento.pos):

                    game_ativo = False

                elif botao_creditos.collidepoint(evento.pos):

                    cena = "creditos"


        # Eventos do teclado
        if evento.type == pygame.KEYDOWN:

            # Voltar dos créditos
            if (
                cena == "creditos"
                and evento.key == pygame.K_ESCAPE
            ):

                cena = "inicio"


            # Abrir ou fechar o inventário
            elif (
                evento.key == pygame.K_TAB
                and cena in cenarios
            ):

                if not dialogo_aberto:
                    inventario_aberto = not inventario_aberto


            # Interagir com a tecla E
            elif (
                evento.key == pygame.K_e
                and cena in cenarios
                and not inventario_aberto
            ):

                # Fecha o diálogo aberto
                if dialogo_aberto:

                    dialogo_aberto = False

                else:

                    info = cenarios[cena]

                    # Primeiro verifica as saídas
                    destino, mensagem = verificar_saida(info)

                    if mensagem:

                        texto_dialogo = mensagem
                        dialogo_aberto = True

                    elif destino:

                        # Troca de cenário
                        cena = destino

                        posicionar_jogador(
                            jogador,
                            destino
                        )

                    else:

                        # Procura objetos para interagir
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

        # Movimento do personagem
        if not inventario_aberto and not dialogo_aberto:

            jogador.move(
                teclas,
                info["paredes"]
            )

            jogador.update()


        # Desenha o fundo
        janela.blit(
            fundos[cena],
            (0, 0)
        )


        # Sobreposição dos móveis
        for area, base in info["sobreposicao"]:

            if jogador.rect.bottom < base:

                janela.blit(
                    fundos[cena],
                    area.topleft,
                    area,
                )


        # Desenha os coletáveis
        for item in info["coletaveis"]:

            item.desenhar(
                janela,
                jogador
            )


        # Desenha o personagem
        jogador.draw(janela)


    # Tela de créditos
    elif cena == "creditos":

        janela.fill((25, 25, 25))

        titulo = fonte_creditos.render(
            "Créditos",
            True,
            (255, 255, 255),
        )

        instrucao = fonte_item.render(
            "Pressione ESC para voltar",
            True,
            (255, 255, 255),
        )

        janela.blit(
            titulo,
            titulo.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 - 40)
            ),
        )

        janela.blit(
            instrucao,
            instrucao.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 + 30)
            ),
        )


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
            (painel_x, painel_y)
        )

        for indice, item_id in enumerate(
            sorted(jogador.inventario)
        ):

            nome = nomes_itens.get(
                item_id,
                item_id
            )

            texto = fonte_item.render(
                nome,
                True,
                (255, 255, 255),
            )

            janela.blit(
                texto,
                (
                    painel_x + 24,
                    painel_y + 90 + indice * 38
                ),
            )


    # Caixa de diálogo
    if dialogo_aberto:

        caixa_rect = caixa_dialogo.get_rect(
            midbottom=(WIDTH // 2, HEIGHT - 20)
        )

        janela.blit(
            caixa_dialogo,
            caixa_rect
        )

        texto = fonte_item.render(
            texto_dialogo,
            True,
            (35, 35, 35),
        )

        janela.blit(
            texto,
            (
                caixa_rect.x + 38,
                caixa_rect.y + 72
            ),
        )


    pygame.display.flip()
    relogio.tick(60)


pygame.quit()
exit()
