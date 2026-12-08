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

# True  = a viagem de ônibus toca toda vez que o jogador escolhe o destino
# False = toca só na primeira vez que o jogador chega nesse lugar
REPETIR_VIAGEM = True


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

imagem_mapa = pygame.image.load(
    "src/imagens/Mapa de Recife em Pixel Art.png"
).convert()

escala_mapa = min(
    WIDTH / imagem_mapa.get_width(),
    HEIGHT / imagem_mapa.get_height(),
)
tamanho_mapa = (
    round(imagem_mapa.get_width() * escala_mapa),
    round(imagem_mapa.get_height() * escala_mapa),
)
mapa_ui = pygame.transform.scale(imagem_mapa, tamanho_mapa)
mapa_rect = mapa_ui.get_rect(center=(WIDTH // 2, HEIGHT // 2))
fonte_comandos_mapa = pygame.font.Font(
    "src/fontes/PixelifySans.ttf",
    16,
)

imagens_cutscene = {}

for info in cenarios.values():
    # Começa pelas cutscenes de chegada (ex.: ônibus até o mercado)
    passos_cutscene = list(info.get("cutscene_chegada", []))

    for interacao in info.get("interacoes", []):
        passos_cutscene.extend(interacao.get("passos", []))

    for item in info["coletaveis"]:
        passos_cutscene.extend(item.passos)

    for passo in passos_cutscene:
        caminho = passo.get("imagem")

        if caminho and caminho not in imagens_cutscene:
            imagem = pygame.image.load(caminho).convert()
            imagens_cutscene[caminho] = pygame.transform.scale(
                imagem,
                (WIDTH, HEIGHT),
            )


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


def posicionar_jogador(jogador, nome_cena, spawn=None):
    if spawn is None:
        spawn = cenarios[nome_cena]["spawn"]

    spawn_x, spawn_y = spawn
    jogador.rect.topleft = (spawn_x, spawn_y)


# Variáveis do jogo
cena = "inicio"
inventario_aberto = False
dialogo_aberto = False
mapa_aberto = False
saida_bloqueada = None

texto_dialogo = ""
dialogos_pendentes = []
passos_ativos = []
imagem_cutscene_atual = None
fonte_item = pygame.font.Font("src/fontes/PixelifySans.ttf", 26)

# Lugares cuja cutscene de chegada já foi mostrada
cutscenes_vistas = set()


# Nomes dos itens para mostrar no inventário
nomes_itens = {
    item.item_id: item.nome
    for info in cenarios.values()
    for item in info["coletaveis"]
}

itens_por_id = {
    item.item_id: item
    for info in cenarios.values()
    for item in info["coletaveis"]
}


# Botões da tela inicial
botao_jogar = pygame.Rect(444, 394, 310, 124)
botao_sair = pygame.Rect(443, 537, 312, 122)
botao_creditos = pygame.Rect(953, 777, 199, 78)

SLOTS_INVENTARIO = [
    (120, 90), (300, 90), (480, 90),
    (120, 250), (300, 250), (480, 250),
    (120, 420), (300, 420), (480, 420),
]

DESTINOS_MAPA = [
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

CENAS_COM_MAPA_ATALHO = {
    "rua",
    "mercado_sao_jose",
    "cruz_patrao",
    "jardim_botanico",
}


def trocar_cena(nome_cena, spawn=None):
    global cena
    global saida_bloqueada
    global inventario_aberto
    global dialogo_aberto
    global mapa_aberto
    global texto_dialogo
    global dialogos_pendentes
    global passos_ativos
    global imagem_cutscene_atual

    if nome_cena not in cenarios:
        raise KeyError(f"Cenário desconhecido: {nome_cena}")

    cena = nome_cena
    posicionar_jogador(jogador, nome_cena, spawn)
    saida_bloqueada = None
    inventario_aberto = False
    dialogo_aberto = False
    mapa_aberto = False
    texto_dialogo = ""
    dialogos_pendentes = []
    passos_ativos = []
    imagem_cutscene_atual = None

    for saida in cenarios[nome_cena].get("saidas", []):
        if jogador.rect.colliderect(saida["area"]):
            saida_bloqueada = saida
            break


def viajar_pelo_mapa(nome_cena):
    global passos_ativos
    global texto_dialogo
    global dialogo_aberto
    global imagem_cutscene_atual

    # Troca primeiro, porque trocar_cena zera os passos ativos
    trocar_cena(nome_cena)

    chegada = cenarios[nome_cena].get("cutscene_chegada")

    # Toca a cutscene toda vez (REPETIR_VIAGEM = True)
    # ou só na primeira vez que o jogador chega nesse lugar
    if chegada and (REPETIR_VIAGEM or nome_cena not in cutscenes_vistas):
        cutscenes_vistas.add(nome_cena)
        passos_ativos = list(chegada)
        passos_ativos, texto_dialogo, dialogo_aberto, imagem_cutscene_atual = (
            preparar_proximo_passo(passos_ativos, jogador)
        )


def destino_mapa_no_ponto(posicao):
    if not mapa_rect.collidepoint(posicao):
        return None

    coordenada_mapa = (
        int((posicao[0] - mapa_rect.left) / escala_mapa),
        int((posicao[1] - mapa_rect.top) / escala_mapa),
    )

    return next(
        (
            destino
            for destino in DESTINOS_MAPA
            if destino["area"].collidepoint(coordenada_mapa)
        ),
        None,
    )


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
        if (
            coletavel.coletavel_no_chao
            and not jogador.possui_item(coletavel.item_id)
        )
    )

    for area_objeto, alvo in alvos:

        if jogador.rect.colliderect(area_objeto):

            diferenca_x = (
                jogador.rect.centerx - area_objeto.centerx
            )

            diferenca_y = (
                jogador.rect.centery - area_objeto.centery
            )

            distancia = diferenca_x ** 2 + diferenca_y ** 2

            if distancia_min is None or distancia < distancia_min:
                distancia_min = distancia
                mais_proximo = alvo

    return mais_proximo


# Verifica se o jogador pode mudar de cenário
def verificar_saida(jogador, info, saida_bloqueada):

    for saida in info.get("saidas", []):

        if saida is saida_bloqueada:
            continue

        if jogador.rect.colliderect(saida["area"]):

            requisitos = saida.get("requisitos", [])

            faltando = [
                item
                for item in requisitos
                if not jogador.possui_item(item)
            ]

            if faltando:
                texto = saida.get("mensagem_requisitos")

                if not texto:
                    nomes_faltando = [
                        nomes_itens.get(item, item)
                        for item in faltando
                    ]

                    texto = (
                        "Você ainda precisa pegar: "
                        + ", ".join(nomes_faltando)
                    )

                return None, texto, None

            destino = saida["destino"]

            if destino in cenarios:
                return destino, None, saida.get("spawn")

    return None, None, None

def preparar_proximo_passo(passos, jogador):
    while passos:
        passo = passos.pop(0)

        if passo["tipo"] == "recompensa":
            jogador.adicionar_item(passo["item"])

        elif passo["tipo"] == "cutscene":
            texto = passo.get("texto") or ""
            return passos, texto, True, passo.get("imagem")

        else:
            return passos, passo["texto"], True, None

    return [], "", False, None


def paginar_dialogo(texto):
    largura_maxima = caixa_dialogo.get_width() - 76
    altura_texto = caixa_dialogo.get_height() - 65
    espacamento_linhas = fonte_item.get_linesize()
    max_linhas = max(1, altura_texto // espacamento_linhas)
    linhas = []

    for paragrafo in texto.splitlines():
        if not paragrafo:
            linhas.append("")
            continue

        linha_atual = ""
        for palavra in paragrafo.split():
            candidata = f"{linha_atual} {palavra}".strip()
            if linha_atual and fonte_item.size(candidata)[0] > largura_maxima:
                linhas.append(linha_atual)
                linha_atual = palavra
            else:
                linha_atual = candidata

        if linha_atual:
            linhas.append(linha_atual)

    return [
        "\n".join(linhas[inicio:inicio + max_linhas])
        for inicio in range(0, len(linhas), max_linhas)
    ]



#Loop principal do jogo
game_ativo = True

while game_ativo:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            game_ativo = False

        # Cliques na tela inicial
        if evento.type == pygame.MOUSEBUTTONDOWN:

            if cena == "inicio":

                if botao_jogar.collidepoint(evento.pos):

                    trocar_cena("casa")

                elif botao_sair.collidepoint(evento.pos):

                    game_ativo = False

                elif botao_creditos.collidepoint(evento.pos):

                    cena = "creditos"

            elif mapa_aberto and evento.button == 1:
                destino = destino_mapa_no_ponto(evento.pos)
                if destino:
                    viajar_pelo_mapa(destino["cena"])

            elif inventario_aberto and cena in cenarios and evento.button == 1:
                painel_x = (WIDTH - painel_inventario.get_width()) // 2
                painel_y = (HEIGHT - painel_inventario.get_height()) // 2

                for indice, item_id in enumerate(sorted(jogador.inventario)):
                    if indice >= len(SLOTS_INVENTARIO):
                        break

                    x, y = SLOTS_INVENTARIO[indice]
                    area_slot = pygame.Rect(
                        painel_x + x - 64,
                        painel_y + y - 64,
                        128,
                        128,
                    )

                    if area_slot.collidepoint(evento.pos):
                        item = itens_por_id.get(item_id)
                        if item and item.texto_releitura:
                            dialogos_pendentes = paginar_dialogo(
                                item.texto_releitura
                            )
                            texto_dialogo = dialogos_pendentes.pop(0)
                            dialogo_aberto = True
                            inventario_aberto = False
                        break


        # Eventos de teclado
        if evento.type == pygame.KEYDOWN:

            if mapa_aberto:
                if evento.key == pygame.K_ESCAPE:
                    mapa_aberto = False
                else:
                    destino = next(
                        (
                            destino
                            for destino in DESTINOS_MAPA
                            if evento.key == destino["tecla"]
                        ),
                        None,
                    )
                    if destino:
                        viajar_pelo_mapa(destino["cena"])

            elif (
                evento.key == pygame.K_m
                and cena in CENAS_COM_MAPA_ATALHO
                and not inventario_aberto
                and not dialogo_aberto
            ):
                mapa_aberto = True

            # Abre ou fecha o inventário
            elif (
                evento.key == pygame.K_TAB
                and cena in cenarios
                and not dialogo_aberto
            ):

                inventario_aberto = not inventario_aberto


            # Interações com a tecla E
            elif (
                evento.key == pygame.K_e
                and cena in cenarios
                and not inventario_aberto
            ):

                if passos_ativos:
                    passos_ativos, texto_dialogo, dialogo_aberto, imagem_cutscene_atual = (
                        preparar_proximo_passo(passos_ativos, jogador)
                    )

                elif dialogo_aberto:
                    if dialogos_pendentes:
                        texto_dialogo = dialogos_pendentes.pop(0)
                    else:
                        dialogo_aberto = False
                        imagem_cutscene_atual = None


                else:

                    info = cenarios[cena]

                    #Primeiro da check nas saídas
                    destino, mensagem, spawn = verificar_saida(
                        jogador,
                        info,
                        saida_bloqueada,
                    )

                    if destino:
                        trocar_cena(destino, spawn)

                    elif mensagem:

                        texto_dialogo = mensagem
                        dialogo_aberto = True

                    else:

                        #Procura objetos para interagir
                        alvo = interagir(
                            jogador,
                            info["interacoes"],
                            info["coletaveis"],
                        )

                        if isinstance(alvo, Coletavel):
                            if alvo.passos and not jogador.possui_item(alvo.item_id):
                                passos_ativos = list(alvo.passos)
                                passos_ativos, texto_dialogo, dialogo_aberto, imagem_cutscene_atual = (
                                    preparar_proximo_passo(
                                        passos_ativos,
                                        jogador,
                                    )
                                )
                            else:
                                alvo.interagir(jogador)

                        elif alvo:
                            if alvo.get("acao") == "mapa":
                                mapa_aberto = True

                            elif alvo.get("acao") == "sequencia":
                                item_id = alvo["item"]

                                if jogador.possui_item(item_id):
                                    dialogos_pendentes = list(alvo["texto_repetido"])
                                    texto_dialogo = dialogos_pendentes.pop(0)
                                    dialogo_aberto = True
                                else:
                                    passos_ativos = list(alvo["passos"])
                                    passos_ativos, texto_dialogo, dialogo_aberto, imagem_cutscene_atual = (
                                        preparar_proximo_passo(
                                            passos_ativos,
                                            jogador,
                                        )
                                    )

                            else:
                                texto_dialogo = alvo["texto"]
                                dialogo_aberto = True


    #Desenha a tela inicial
    if cena == "inicio":

        janela.blit(tela_inicial, (0, 0))


    # Desenha os cenários
    elif cena in cenarios:

        info = cenarios[cena]

        teclas = pygame.key.get_pressed()

        # Movimentação do personagem
        if not inventario_aberto and not dialogo_aberto and not mapa_aberto:

            jogador.move(
                teclas,
                info["paredes"],
            )

            if (
                saida_bloqueada
                and not jogador.rect.colliderect(saida_bloqueada["area"])
            ):
                saida_bloqueada = None

        else:
            # Fica parado enquanto lê diálogo, vê cutscene, mexe no inventário ou olha o mapa
            jogador.estado = "parado"

        jogador.update()

        # Fundo da cena
        janela.blit(fundos[cena], (0, 0))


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

            item.desenhar(janela, jogador)


        # Desenha o personagem
        jogador.draw(janela)
        if imagem_cutscene_atual is not None:
            janela.blit(
                imagens_cutscene[imagem_cutscene_atual],
                (0, 0),
            )        


    # Inventário
    if inventario_aberto and cena in cenarios:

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

            if indice >= len(SLOTS_INVENTARIO):
                break

            sprite = sprites_inventario.get(item_id)

            if sprite:

                sprite_largura, sprite_altura = sprite.get_size()
                fator_escala = min(
                    64 / sprite_largura,
                    64 / sprite_altura,
                )
                tamanho_inv = (
                    max(1, round(sprite_largura * fator_escala)),
                    max(1, round(sprite_altura * fator_escala)),
                )
                sprite_inv = pygame.transform.scale(
                    sprite,
                    tamanho_inv,
                )

                x, y = SLOTS_INVENTARIO[indice]

                rect = sprite_inv.get_rect(
                    center=(
                        painel_x + x,
                        painel_y + y
                    )
                )

                janela.blit(sprite_inv, rect)

    # Caixa de diálogo
    if dialogo_aberto and texto_dialogo:

        caixa_rect = caixa_dialogo.get_rect(
            midbottom=(WIDTH // 2, HEIGHT - 20)
        )

        janela.blit(
            caixa_dialogo,
            caixa_rect,
        )

        linhas_dialogo = texto_dialogo.splitlines()
        espacamento_linhas = fonte_item.get_linesize()
        altura_texto = len(linhas_dialogo) * espacamento_linhas
        inicio_y = caixa_rect.y + (caixa_rect.height - altura_texto) // 2

        for indice, linha in enumerate(linhas_dialogo):
            texto = fonte_item.render(
                linha,
                True,
                (35, 35, 35),
            )

            janela.blit(
                texto,
                (
                    caixa_rect.x + 38,
                    inicio_y + indice * espacamento_linhas,
                ),
            )

    if mapa_aberto:
        janela.fill((18, 14, 30))
        janela.blit(mapa_ui, mapa_rect)
        dica_mapa = fonte_comandos_mapa.render(
            "0-3: escolher  |  Clique: viajar  |  Esc: fechar",
            True,
            (255, 255, 255),
        )
        dica_rect = dica_mapa.get_rect(
            center=(WIDTH // 2, mapa_rect.bottom - 34)
        )
        sombra_dica = fonte_comandos_mapa.render(
            "0-3: escolher  |  Clique: viajar  |  Esc: fechar",
            True,
            (45, 28, 38),
        )
        janela.blit(sombra_dica, dica_rect.move(1, 1))
        janela.blit(dica_mapa, dica_rect)

    pygame.display.flip() 
    relogio.tick(60)


pygame.quit()
exit()