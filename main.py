import json
import random
import pygame
from sys import exit
from pathlib import Path

from classes.coletavel import Coletavel
from classes.interface_inventario import InterfaceInventario
from classes.npc import Morador
from classes.loja import Loja
from classes.cachorro import Cachorro
from player import Player
from cenas import cenarios, personagens, descricoes_itens
from settings import WIDTH, HEIGHT
from cruz_do_patrao.cruz_do_patrao import CruzDoPatrao
from classes.dialogos import SistemaDialogos
from classes.mapa import SistemaMapa
from classes.cutscenes import SistemaCutscenes
from classes.musicas import SistemaMusicas


pygame.init()

tela_cheia = False
tela_fisica = pygame.display.set_mode((WIDTH, HEIGHT))
janela = pygame.Surface((WIDTH, HEIGHT)).convert()
pygame.display.set_caption("Pelas Ruas Que Andei")

relogio = pygame.time.Clock()



# Carrega as imagens
tela_inicial = pygame.image.load(
    "src/imagens/Tela_inicial.jpg"
).convert()

tela_inicial = pygame.transform.scale(
    tela_inicial, (WIDTH, HEIGHT)
)

imagem_intro_janela = pygame.transform.scale(
    pygame.image.load(
        "src/imagens/cutscenes/janela.jpeg"
    ).convert(),
    (WIDTH, HEIGHT),
)

imagem_intro_sonin = pygame.transform.scale(
    pygame.image.load(
        "src/imagens/cutscenes/sonin.jpeg"
    ).convert(),
    (WIDTH, HEIGHT),
)

imagem_intro_relogio = pygame.transform.scale(
    pygame.image.load(
        "src/imagens/cutscenes/relogio.jpeg"
    ).convert(),
    (WIDTH, HEIGHT),
)


def calcular_ajuste_proporcional(imagem):
    escala = min(
        WIDTH / imagem.get_width(),
        HEIGHT / imagem.get_height(),
    )
    tamanho = (
        round(imagem.get_width() * escala),
        round(imagem.get_height() * escala),
    )
    posicao = (
        (WIDTH - tamanho[0]) // 2,
        (HEIGHT - tamanho[1]) // 2,
    )
    return tamanho, posicao


def ajustar_fundo(imagem, manter_proporcao=False):
    if not manter_proporcao:
        return pygame.transform.scale(imagem, (WIDTH, HEIGHT))

    tamanho, posicao = calcular_ajuste_proporcional(imagem)
    imagem_ajustada = pygame.transform.smoothscale(
        imagem,
        tamanho,
    )

    fundo = pygame.Surface((WIDTH, HEIGHT)).convert()
    fundo.fill((0, 0, 0))
    fundo.blit(imagem_ajustada, posicao)
    return fundo


def carregar_mascara_colisao(
    caminho,
    manter_proporcao=False,
):
    imagem = pygame.image.load(caminho).convert_alpha()

    if manter_proporcao:
        tamanho, posicao = calcular_ajuste_proporcional(imagem)
        imagem = pygame.transform.smoothscale(imagem, tamanho)
    else:
        tamanho = (WIDTH, HEIGHT)
        posicao = (0, 0)
        imagem = pygame.transform.scale(imagem, tamanho)

    mascara_imagem = pygame.mask.from_surface(
        imagem,
        threshold=127,
    )
    mascara_cenario = pygame.Mask((WIDTH, HEIGHT))
    mascara_cenario.draw(mascara_imagem, posicao)
    return mascara_cenario


fundos = {}

for nome, info in cenarios.items():
    imagem = pygame.image.load(info["imagem"]).convert()

    fundos[nome] = ajustar_fundo(
        imagem,
        info.get("preservar_proporcao", False),
    )

mascaras_colisao = {
    nome: carregar_mascara_colisao(
        info["mascara_colisao"],
        info.get("preservar_proporcao", False),
    )
    for nome, info in cenarios.items()
    if info.get("mascara_colisao")
}

# Inicializa a fase da Cruz do Patrão
fase_cruz = CruzDoPatrao()

sistema_dialogos = SistemaDialogos(personagens)

sistema_mapa = SistemaMapa()

sistema_cutscenes = SistemaCutscenes(cenarios)

sistema_musicas = SistemaMusicas()

# Sistema de diálogos
CAMINHO_PERGAMINHO = "src/imagens/pergaminho.png"
CAMINHO_FONTE = "src/fontes/PressStart2P-Regular.ttf"
CAMINHO_FONTE_RESERVA = "src/fontes/PixelifySans.ttf"


VELOCIDADE_ANIMACAO_POPUP = 0.08
DURACAO_MINIMA_POPUP = 115

LARGURA_POPUP = 720


LAYOUT_POPUP = {
    "y_final": 20,
    "icone_centro": (140, 107),
    "icone_tamanho": (84, 84),
    "linha_x": 205,
    "linha_y": (52, 162),
    "texto_centro_x": 425,
    "texto_largura": 400,
    "area_y": (35, 179),
    "cor_linha": (110, 55, 20),
    "cor_titulo": (110, 55, 20),
    "cor_nome": (60, 35, 25),
    "cor_descricao": (90, 55, 35),
}


imagens_opcionais = {}


def carregar_imagem_opcional(caminho):

    if not caminho:
        return None

    if caminho not in imagens_opcionais:
        try:
            imagens_opcionais[caminho] = (
                pygame.image.load(caminho).convert_alpha()
            )
        except (pygame.error, OSError):
            imagens_opcionais[caminho] = None

    return imagens_opcionais[caminho]


def escalar_para_largura(imagem, largura):

    altura = round(
        imagem.get_height() * largura / imagem.get_width()
    )

    return pygame.transform.smoothscale(
        imagem, (largura, altura)
    )


def carregar_fonte(caminho, tamanho, tamanho_reserva):

    for arquivo, tam in (
        (caminho, tamanho),
        (CAMINHO_FONTE_RESERVA, tamanho_reserva),
    ):
        try:
            return pygame.font.Font(arquivo, tam)
        except (pygame.error, OSError):
            continue

    return pygame.font.Font(None, tamanho_reserva)


# Pergaminho de item
pergaminho_coleta = carregar_imagem_opcional(
    CAMINHO_PERGAMINHO
)

if pergaminho_coleta is not None:
    pergaminho_coleta = escalar_para_largura(
        pergaminho_coleta, LARGURA_POPUP
    )
else:
    pergaminho_coleta = pygame.Surface(
        (LARGURA_POPUP, 209),
        pygame.SRCALPHA,
    )

    pygame.draw.rect(
        pergaminho_coleta,
        (251, 228, 192),
        pergaminho_coleta.get_rect(),
        border_radius=24,
    )

    pygame.draw.rect(
        pergaminho_coleta,
        (120, 80, 30),
        pergaminho_coleta.get_rect(),
        width=6,
        border_radius=24,
    )


# Carrega os sprites dos coletáveis
for info in cenarios.values():
    for item in info["coletaveis"]:
        item.carregar_sprite()
    for morador in info.get("moradores", []):
        morador.carregar_sprites()


sprites_inventario = {}

for info in cenarios.values():
    for item in info["coletaveis"]:
        sprites_inventario[item.item_id] = item.sprite


# Personagem
jogador = Player(850, 640)

# Cachorro que atravessa a rua e some no fim (x, y = onde ficam as patas)
cachorro_rua = Cachorro(
    pontos=[(600, 812), (1260, 812)],
    velocidade=2,
    desaparecer_no_fim=True,
)


def posicionar_jogador(jogador, nome_cena, spawn=None):

    if spawn is None:
        spawn = cenarios[nome_cena]["spawn"]

    spawn_x, spawn_y = spawn
    jogador.rect.topleft = (spawn_x, spawn_y)


# Variáveis do jogo
cena = "inicio"
dialogo_aberto = False
saida_bloqueada = None

#Introdução após clicar em "Jogar"
intro_estado = None
intro_inicio_ms = 0
intro_audio_inicio_ms = 0
intro_indice = 0
intro_texto_atual = ""
INTRO_FADE_MS = 1000
INTRO_PRETO_MS = 1000
INTRO_DIALOGO_SOFA = "Que silêncio. Será que tem alguém em casa?"
INTRO_DIALOGO_RELOGIO = "São 14:40 da tarde."
INTRO_AMBIENTE = "src/audio/ambiente_intro.mp3"
INTRO_VOLUME_MAXIMO = 0.8
intro_ambiente_som = None
intro_ambiente_canal = None
intro_ambiente_volume_fixado = False

fonte_pular_intro = pygame.font.Font(
    "src/fontes/PressStart2P-Regular.ttf",
    16,
)

texto_dialogo = ""
dialogos_pendentes = []

fonte_item = pygame.font.Font(
    "src/fontes/PixelifySans.ttf", 26
)




fonte_item = carregar_fonte(
    CAMINHO_FONTE, 16, 26
)

fonte_popup_titulo = carregar_fonte(
    CAMINHO_FONTE, 8, 16
)

fonte_popup_nome = carregar_fonte(
    CAMINHO_FONTE, 16, 30
)

fonte_popup_texto = carregar_fonte(
    CAMINHO_FONTE, 8, 16
)

interface_inventario = InterfaceInventario(
    WIDTH,
    HEIGHT,
    sprites_inventario,
    fonte_item,
    fonte_hud=fonte_item,
    fonte_tecla=fonte_item,
)

# Estado das animações
inventario_anterior = set()
popup_item_id = None
popup_frames = 0
progresso_popup = 0.0


# Nomes dos itens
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

loja_queijo = Loja(
    WIDTH,
    HEIGHT,
    produto=itens_por_id["queijo_manteiga"],
    preco=10,
    descricao="Recupera 2 vidas na Cruz do Patrão.",
    fonte_titulo=fonte_popup_titulo,
    fonte_nome=fonte_popup_nome,
    fonte_texto=fonte_popup_texto,
    titulo="BANCA DE QUEIJO",
)


# Botões da tela inicial
botao_jogar = pygame.Rect(444, 394, 310, 124)
botao_sair = pygame.Rect(443, 537, 312, 122)
botao_creditos = pygame.Rect(953, 777, 199, 78)

fonte_tela_cheia = carregar_fonte(
    CAMINHO_FONTE,
    14,
    18,
)


def alternar_tela_cheia():

    global tela_cheia
    global tela_fisica

    tela_cheia = not tela_cheia

    if tela_cheia:
        info = pygame.display.Info()
        tamanho_fisico = (
            info.current_w,
            info.current_h,
        )
        tela_fisica = pygame.display.set_mode(
            tamanho_fisico,
            pygame.FULLSCREEN,
        )
    else:
        tela_fisica = pygame.display.set_mode(
            (WIDTH, HEIGHT),
        )


def converter_posicao_mouse(posicao):

    if not tela_cheia:
        return posicao

    largura_fisica, altura_fisica = tela_fisica.get_size()
    escala = min(
        largura_fisica / WIDTH,
        altura_fisica / HEIGHT,
    )
    area_x = (
        largura_fisica - round(WIDTH * escala)
    ) // 2
    area_y = (
        altura_fisica - round(HEIGHT * escala)
    ) // 2

    x = round(
        (posicao[0] - area_x) / escala
    )
    y = round(
        (posicao[1] - area_y) / escala
    )

    return (x, y)


def iniciar_introducao():

    global intro_estado
    global intro_inicio_ms
    global intro_audio_inicio_ms
    global intro_indice
    global intro_texto_atual
    global dialogo_aberto
    global texto_dialogo
    global intro_ambiente_som
    global intro_ambiente_canal
    global intro_ambiente_volume_fixado

    intro_estado = "fade_saida"
    intro_inicio_ms = pygame.time.get_ticks()
    intro_audio_inicio_ms = pygame.time.get_ticks()
    intro_indice = 0
    intro_texto_atual = ""
    intro_ambiente_volume_fixado = False
    dialogo_aberto = False
    texto_dialogo = ""

    pygame.mixer.music.fadeout(INTRO_FADE_MS)
    intro_ambiente_som = pygame.mixer.Sound(
        INTRO_AMBIENTE
    )
    intro_ambiente_canal = (
        intro_ambiente_som.play(-1)
    )
    if intro_ambiente_canal is not None:
        intro_ambiente_canal.set_volume(0.0)


def mostrar_dialogo_introducao():

    global dialogo_aberto
    global texto_dialogo

    texto_dialogo = intro_texto_atual
    dialogo_aberto = True


def concluir_introducao():

    global intro_estado
    global dialogo_aberto
    global texto_dialogo
    global intro_ambiente_canal

    if intro_ambiente_canal is not None:
        intro_ambiente_canal.stop()
    intro_estado = None
    dialogo_aberto = False
    texto_dialogo = ""
    trocar_cena("casa", (820, 650))
    jogador.direcao = "cima"
    jogador.estado = "parado"


def trocar_cena(nome_cena, spawn=None):

    global cena
    global saida_bloqueada
    global dialogo_aberto
    global texto_dialogo
    global dialogos_pendentes

    if nome_cena not in cenarios:
        raise KeyError(
            f"Cenário desconhecido: {nome_cena}"
        )

    cena = nome_cena

    jogador.definir_escala_cenario(
        cenarios[nome_cena].get("escala_personagem", 1.0)
    )
    jogador.definir_escala_colisao(
        cenarios[nome_cena].get(
            "escala_colisao_personagem",
            1.0,
        )
    )

    loja_queijo.fechar()

    posicionar_jogador(
        jogador,
        nome_cena,
        spawn,
    )

    saida_bloqueada = None
    interface_inventario.fechar()
    dialogo_aberto = False
    sistema_mapa.fechar()

    texto_dialogo = ""
    dialogos_pendentes = []
    sistema_cutscenes.limpar()


    for saida in cenarios[nome_cena].get("saidas", []):
        if jogador.rect.colliderect(saida["area"]):
            saida_bloqueada = saida
            break

    if nome_cena == "cruz_patrao":
        fase_cruz.iniciar(jogador)

    if nome_cena == "rua":
        cachorro_rua.reiniciar()


def viajar_pelo_mapa(nome_cena):

    global texto_dialogo
    global dialogo_aberto

    trocar_cena(nome_cena)

    if sistema_cutscenes.iniciar_chegada(nome_cena, cenarios):

        texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
            jogador,
            itens_por_id,
            preparar_proximo_passo,
        )


# Progresso: Mercado -> Cruz do Patrão -> Jardim Botânico
cruz_concluida = False


def destino_liberado(nome_cena):

    if nome_cena == "cruz_patrao":
        return jogador.possui_item("queijo_manteiga")

    if nome_cena == "jardim_botanico":
        return cruz_concluida

    return True


def viajar_se_liberado(destino):

    if destino is None:
        return

    nome_cena = destino["cena"]

    if destino_liberado(nome_cena):
        viajar_pelo_mapa(nome_cena)
    elif nome_cena == "cruz_patrao":
        sistema_mapa.mostrar_aviso(
            "Compre o queijo de manteiga no mercado antes de ir."
        )
    else:
        sistema_mapa.mostrar_aviso(
            "Você ainda precisa terminar a Cruz do Patrão."
        )


# Salvar progresso (tecla F5)
CAMINHO_SAVE = "progresso.json"


def salvar_jogo():

    global texto_dialogo
    global dialogo_aberto

    dados = {
        "cena": cena,
        "pos": list(jogador.rect.topleft),
        "inventario": sorted(jogador.inventario),
        "lulacoins": jogador.lulacoins,
        "cruz_concluida": cruz_concluida,
        "moradores": {
            morador.identificador: {
                "conversou": morador.conversou,
                "visivel": morador.visivel,
            }
            for info in cenarios.values()
            for morador in info.get("moradores", [])
        },
    }

    with open(CAMINHO_SAVE, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)

    texto_dialogo = "Progresso salvo!"
    dialogo_aberto = True


def tocar_som_interacao(interacao):

    caminho = interacao.get("som")

    if not caminho:
        return

    if not Path(caminho).exists():
        return

    try:
        pygame.mixer.Sound(caminho).play()
    except (pygame.error, OSError):
        pass


# Procura o objeto mais próximo para interagir
def interagir(
    jogador,
    interacoes,
    coletaveis,
    saidas=None,
    saida_bloqueada=None,
    moradores=None,
):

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
            and not coletavel.esta_coletado(jogador)
        )
    )

    alvos.extend(
        (saida["area"], saida)
        for saida in (saidas or [])
        if saida is not saida_bloqueada
    )

    alvos.extend(
        (morador.area_interacao, morador)
        for morador in (moradores or [])
        if morador.visivel
    )

    for area_objeto, alvo in alvos:

        area_interacao = area_objeto
        if isinstance(alvo, dict):
            raio = alvo.get("raio", 24)
            area_interacao = area_objeto.inflate(
                raio * 2,
                raio * 2,
            )

        if jogador.rect.colliderect(area_interacao):

            diferenca_x = (
                jogador.rect.centerx
                - area_objeto.centerx
            )

            diferenca_y = (
                jogador.rect.centery
                - area_objeto.centery
            )

            distancia = (
                diferenca_x ** 2
                + diferenca_y ** 2
            )

            if (
                distancia_min is None
                or distancia < distancia_min
            ):
                distancia_min = distancia
                mais_proximo = alvo

    return mais_proximo


# Verifica se o jogador pode mudar de cenário
def verificar_saida(
    jogador,
    info,
    saida_bloqueada,
):

    for saida in info.get("saidas", []):

        if saida is saida_bloqueada:
            continue

        if jogador.rect.colliderect(saida["area"]):

            requisitos = saida.get(
                "requisitos", []
            )

            faltando = [
                item
                for item in requisitos
                if not jogador.possui_item(item)
            ]
            moedas_necessarias = saida.get(
                "requisitos_moedas",
                0,
            )

            if jogador.lulacoins < moedas_necessarias:
                faltando.append(
                    f"{moedas_necessarias} Reais"
                )

            if faltando:

                texto = saida.get(
                    "mensagem_requisitos"
                )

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
                return (
                    destino,
                    None,
                    saida.get("spawn"),
                )

    return None, None, None


# Créditos (a música do jardim botânico continua tocando)
CREDITOS = [
    ("PELAS RUAS QUE ANDEI", ""),
    ("Andrew Feitosa dos Santos Bispo", "Arte, personagem, colisões e coletáveis"),
    ("Camilla de Menezes Cardoso da Silva", "Movimentação, inimigos e inventário"),
    ("Felipe Alves Barbosa", "Trilha sonora, cenários e colisões"),
    ("Isabel Emily de Araújo Pereira", "Ambientes externos e inimigos"),
    ("Lays Vitória Santana de Barros", "Diálogos e interações"),
    ("Tayná Rafaelly dos Santos", "Transições entre cenários, colisões, diálogos e NPCs pontuais"),
    ("Obrigado por jogar!", "E obrigado, Recife."),
]


class Creditos:
    VELOCIDADE = 55  # pixels por segundo

    def __init__(self):
        self.inicio = None
        self.fonte_nome = pygame.font.Font("src/fontes/PressStart2P-Regular.ttf", 22)
        self.fonte_funcao = pygame.font.Font("src/fontes/PressStart2P-Regular.ttf", 14)

    @property
    def ativo(self):
        return self.inicio is not None

    def comecar(self):
        self.inicio = pygame.time.get_ticks()

    def _escrever(self, tela, fonte, texto, y, cor):
        imagem = fonte.render(texto, False, cor)
        tela.blit(imagem, imagem.get_rect(center=(WIDTH // 2, y)))

    def desenhar(self, tela):
        if not self.ativo:
            return

        tempo = (pygame.time.get_ticks() - self.inicio) / 1000

        # a cena vai escurecendo aos poucos antes de os nomes subirem
        veu = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        veu.fill((8, 10, 30, min(225, int(tempo * 55))))
        tela.blit(veu, (0, 0))

        topo = HEIGHT - max(0, tempo - 4) * self.VELOCIDADE
        ultimo = topo + (len(CREDITOS) - 1) * 130
        # o agradecimento para no meio da tela
        topo += max(0, HEIGHT // 2 - ultimo)

        for indice, (nome, funcao) in enumerate(CREDITOS):
            y = topo + indice * 130
            self._escrever(tela, self.fonte_nome, nome, y, (255, 226, 150))
            self._escrever(tela, self.fonte_funcao, funcao, y + 38, (240, 240, 240))

        if ultimo <= HEIGHT // 2:
            self._escrever(tela, self.fonte_funcao, "ENTER para sair", HEIGHT - 50, (170, 170, 190))


class Petalas:
    """Flores do ipê caindo durante o reencontro."""

    def __init__(self, quantidade=45):
        self.petalas = [
            (random.randrange(WIDTH), random.randrange(110, 780), random.uniform(25, 60))
            for _ in range(quantidade)
        ]

    def desenhar(self, tela):
        tempo = pygame.time.get_ticks() / 1000
        for x, y, queda in self.petalas:
            novo_y = 110 + (y - 110 + tempo * queda) % 670
            novo_x = (x + tempo * 14) % WIDTH
            pygame.draw.ellipse(tela, (255, 214, 40), (novo_x, novo_y, 9, 6))


creditos = Creditos()
petalas = Petalas()
petalas_ativas = False


def preparar_proximo_passo(passos, jogador):

    global petalas_ativas

    while passos:

        passo = passos.pop(0)

        if passo["tipo"] == "recompensa":

            coletavel = itens_por_id.get(passo["item"])
            if coletavel is None:
                jogador.adicionar_item(passo["item"])
            else:
                coletavel.conceder_recompensa(jogador)

            return passos, "", False, None

        elif passo["tipo"] == "sumir_morador":

            for info in cenarios.values():
                for morador in info.get("moradores", []):
                    if morador.identificador == passo["morador"]:
                        morador.visivel = False

        elif passo["tipo"] == "petalas":

            petalas_ativas = passo["ligadas"]

        elif passo["tipo"] == "abraco":

            # a avó chega bem pertinho da neta
            for info in cenarios.values():
                for morador in info.get("moradores", []):
                    if morador.identificador == passo["morador"]:
                        morador.posicao.update(
                            jogador.rect.centerx - 52,
                            jogador.rect.bottom - 4,
                        )
            jogador.direcao = "esquerda"

        elif passo["tipo"] == "creditos":

            creditos.comecar()

        elif passo["tipo"] == "anoitecer":

            info = cenarios[passo["cena"]]

            fundos[passo["cena"]] = ajustar_fundo(
                pygame.image.load(info["imagem_noite"]).convert(),
                info.get("preservar_proporcao", False),
            )

        elif passo["tipo"] == "voltar_casa":

            trocar_cena("casa")

            for morador in cenarios["casa"]["moradores"]:
                if morador.identificador == passo["morador"]:
                    morador.visivel = True
                    # as duas ficam lado a lado
                    jogador.rect.midbottom = (
                        round(morador.posicao.x) + 55,
                        round(morador.posicao.y),
                    )
                    jogador.direcao = "esquerda"

        elif passo["tipo"] == "cutscene":

            texto = passo.get("texto") or ""

            return (
                passos,
                texto,
                True,
                passo.get("imagem"),
            )

        else:

            return (
                passos,
                passo["texto"],
                True,
                None,
            )

    return [], "", False, None

def usar_queijo_manteiga():
    global dialogo_aberto
    global texto_dialogo

    item_id = loja_queijo.item_id

    if not jogador.possui_item(item_id):
        return

    if cena != "cruz_patrao":
        texto_dialogo = (
            "Só posso consumir o queijo durante a fase da Cruz do Patrão."
        )
    else:
        texto_dialogo = fase_cruz.usar_queijo(jogador, item_id)

    interface_inventario.fechar()
    dialogo_aberto = True



def atualizar_popup_item():

    global inventario_anterior
    global popup_item_id
    global popup_frames
    global progresso_popup

    novos = (
        jogador.inventario
        - inventario_anterior
    )

    inventario_anterior = set(
        jogador.inventario
    )

    if novos:

        popup_item_id = sorted(novos)[0]
        popup_frames = 0

    if popup_item_id is None:
        return

    popup_frames += 1

    if popup_frames < DURACAO_MINIMA_POPUP:

        progresso_popup = min(
            1.0,
            progresso_popup
            + VELOCIDADE_ANIMACAO_POPUP,
        )

    else:

        progresso_popup = max(
            0.0,
            progresso_popup
            - VELOCIDADE_ANIMACAO_POPUP,
        )

        if progresso_popup <= 0:
            popup_item_id = None


def desenhar_popup_item(tela):

    if (
        popup_item_id is None
        or progresso_popup <= 0
    ):
        return

    layout = LAYOUT_POPUP
    superficie = pergaminho_coleta.copy()
    altura = superficie.get_height()

    sprite = sprites_inventario.get(
        popup_item_id
    )

    if sprite is not None:

        area_w, area_h = layout["icone_tamanho"]

        fator = min(
            area_w / sprite.get_width(),
            area_h / sprite.get_height(),
        )

        icone = pygame.transform.scale(
            sprite,
            (
                max(
                    1,
                    round(sprite.get_width() * fator),
                ),
                max(
                    1,
                    round(sprite.get_height() * fator),
                ),
            ),
        )

        superficie.blit(
            icone,
            icone.get_rect(
                center=layout["icone_centro"]
            ),
        )

    pygame.draw.line(
        superficie,
        layout["cor_linha"],
        (
            layout["linha_x"],
            layout["linha_y"][0],
        ),
        (
            layout["linha_x"],
            layout["linha_y"][1],
        ),
        2,
    )

    nome = nomes_itens.get(
        popup_item_id,
        popup_item_id,
    )

    descricao = descricoes_itens.get(
        popup_item_id,
        "",
    )

    largura_texto = layout["texto_largura"]

    fonte_do_nome = fonte_popup_nome

    if (
        fonte_popup_nome.size(nome)[0]
        > largura_texto
    ):
        fonte_do_nome = fonte_popup_texto

    blocos = [
        (
            fonte_popup_titulo.render(
                "ITEM COLETADO",
                False,
                layout["cor_titulo"],
            ),
            14,
        ),
        (
            fonte_do_nome.render(
                nome,
                False,
                layout["cor_nome"],
            ),
            12,
        ),
    ]

    if descricao:

        for linha in sistema_dialogos.quebrar_texto(
            descricao,
            fonte_popup_texto,
            largura_texto,
        ):

            blocos.append(
                (
                    fonte_popup_texto.render(
                        linha,
                        False,
                        layout["cor_descricao"],
                    ),
                    6,
                )
            )

    total = (
        sum(
            img.get_height() + espaco
            for img, espaco in blocos
        )
        - blocos[-1][1]
    )

    y = (
        layout["area_y"][0]
        + layout["area_y"][1]
        - total
    ) // 2

    for indice, (imagem_texto, espaco) in enumerate(
        blocos
    ):

        retangulo_texto = imagem_texto.get_rect(
            midtop=(
                layout["texto_centro_x"],
                y,
            )
        )

        superficie.blit(
            imagem_texto,
            retangulo_texto,
        )

        if indice == 0:

            for lado_x in (
                retangulo_texto.left - 14,
                retangulo_texto.right + 14,
            ):

                cy = retangulo_texto.centery

                pygame.draw.polygon(
                    superficie,
                    layout["cor_titulo"],
                    [
                        (lado_x, cy - 5),
                        (lado_x + 5, cy),
                        (lado_x, cy + 5),
                        (lado_x - 5, cy),
                    ],
                )

        y += imagem_texto.get_height() + espaco

    suave = (
        progresso_popup
        * progresso_popup
        * (3 - 2 * progresso_popup)
    )

    y_final = layout["y_final"]

    y_tela = y_final - round(
        (altura + y_final) * (1 - suave)
    )

    superficie.set_alpha(
        int(255 * progresso_popup)
    )

    tela.blit(
        superficie,
        superficie.get_rect(
            midtop=(WIDTH // 2, y_tela)
        ),
    )


# Loop principal
game_ativo = True

while game_ativo:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            game_ativo = False

        # Durante os créditos, só dá para sair
        if creditos.ativo:
            if evento.type == pygame.KEYDOWN and evento.key in (
                pygame.K_RETURN,
                pygame.K_ESCAPE,
            ):
                game_ativo = False
            continue

        # Cliques na tela
        if evento.type == pygame.MOUSEBUTTONDOWN:

            posicao_logica = converter_posicao_mouse(
                evento.pos
            )

            if loja_queijo.aberta:

                if evento.button == 1:
                    loja_queijo.processar_clique(
                        posicao_logica,
                        jogador,
                    )

            elif cena == "inicio":

                if botao_jogar.collidepoint(posicao_logica):

                    iniciar_introducao()

                elif botao_sair.collidepoint(posicao_logica):

                    game_ativo = False

                elif botao_creditos.collidepoint(posicao_logica):

                    cena = "creditos"

            elif sistema_mapa.aberto and evento.button == 1:

                destino = sistema_mapa.destino_no_ponto(
                    posicao_logica
                )

                viajar_se_liberado(destino)

            elif (
                interface_inventario.inventario_aberto
                and cena in cenarios
                and evento.button == 1
            ):

                item_id = interface_inventario.item_na_posicao(
                    posicao_logica,
                    jogador.inventario,
                )
                item = itens_por_id.get(item_id)

                if item_id == loja_queijo.item_id:
                    usar_queijo_manteiga()

                elif item and item.texto_releitura:
                    dialogos_pendentes = sistema_dialogos.paginar_dialogo(
                        item.texto_releitura
                    )
                    texto_dialogo = dialogos_pendentes.pop(0)
                    dialogo_aberto = True
                    interface_inventario.fechar()

        # Teclado
        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_F12:

                alternar_tela_cheia()

            elif intro_estado is not None:

                if evento.key == pygame.K_SPACE:

                    concluir_introducao()

                elif (
                    intro_estado == "janela"
                    and evento.key in (
                        pygame.K_RETURN,
                        pygame.K_KP_ENTER,
                        pygame.K_e,
                    )
                ):

                    dialogo_aberto = False
                    texto_dialogo = ""
                    intro_estado = "janela_fade_saida"
                    intro_inicio_ms = pygame.time.get_ticks()

                elif (
                    intro_estado == "sofa_dialogo"
                    and evento.key in (
                        pygame.K_RETURN,
                        pygame.K_KP_ENTER,
                        pygame.K_e,
                    )
                ):

                    dialogo_aberto = False
                    texto_dialogo = ""
                    intro_estado = "sofa_fade_saida"
                    intro_inicio_ms = pygame.time.get_ticks()

                elif (
                    intro_estado == "relogio_dialogo"
                    and evento.key in (
                        pygame.K_RETURN,
                        pygame.K_KP_ENTER,
                        pygame.K_e,
                    )
                ):

                    dialogo_aberto = False
                    texto_dialogo = ""
                    intro_estado = "relogio_confirmado"
                    intro_inicio_ms = pygame.time.get_ticks()

            # F5 salva o progresso
            elif (
                evento.key == pygame.K_F5
                and cena in cenarios
                and not dialogo_aberto
                and not loja_queijo.aberta
                and not interface_inventario.inventario_aberto
                and not (cena == "cruz_patrao" and fase_cruz.cruz_game_over)
            ):

                salvar_jogo()

            elif loja_queijo.aberta:
                loja_queijo.processar_tecla(
                    evento.key,
                    jogador,
                )

            # Reinicia a fase se perder todas as vidas
            elif (
                cena == "cruz_patrao"
                and evento.key == pygame.K_r
                and fase_cruz.cruz_game_over
            ):

                fase_cruz.iniciar(jogador)

                posicionar_jogador(
                    jogador,
                    "cruz_patrao",
                )

            elif sistema_mapa.aberto:

                if evento.key == pygame.K_ESCAPE:

                    sistema_mapa.fechar()

                else:

                    destino = sistema_mapa.destino_por_tecla(evento.key)

                    viajar_se_liberado(destino)

            elif (
                evento.key == pygame.K_m
                and cena in cenarios
                and sistema_mapa.mapa_disponivel(
                    jogador,
                    cena,
                    cenarios[cena]["interacoes"],
                )
                and not interface_inventario.inventario_aberto
                and not dialogo_aberto
            ):

                sistema_mapa.abrir()

            # Abre ou fecha o inventário
            elif (
                evento.key == pygame.K_TAB
                and cena in cenarios
                and not dialogo_aberto
                and not (cena == "cruz_patrao" and fase_cruz.cruz_game_over)
            ):

                interface_inventario.alternar()

            # ENTER avança os diálogos
            elif (
                evento.key in (
                    pygame.K_RETURN,
                    pygame.K_KP_ENTER,
                )
                and cena in cenarios
                and not interface_inventario.inventario_aberto
                and dialogo_aberto
            ):

                if sistema_cutscenes.passos_ativos:

                    texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
                        jogador,
                        itens_por_id,
                        preparar_proximo_passo,
                    )

                elif dialogos_pendentes:

                    texto_dialogo = (
                        dialogos_pendentes.pop(0)
                    )

                else:

                    dialogo_aberto = False
                    sistema_cutscenes.fechar_imagem()

            # ENTER também pode ativar objetos próximos
            elif (
                evento.key in (
                    pygame.K_RETURN,
                    pygame.K_KP_ENTER,
                )
                and cena in cenarios
                and not interface_inventario.inventario_aberto
                and not dialogo_aberto
                and not loja_queijo.aberta
            ):

                info = cenarios[cena]
                alvo = interagir(
                    jogador,
                    info["interacoes"],
                    info["coletaveis"],
                    moradores=info.get("moradores", []),
                )

                if isinstance(alvo, dict):

                    tocar_som_interacao(alvo)

                    if alvo.get("acao") == "som":
                        pass
                    elif alvo.get("texto"):
                        texto_dialogo = alvo["texto"]
                        dialogo_aberto = True
                    

            # Interações com E
            elif (
                evento.key == pygame.K_e
                and cena in cenarios
                and not interface_inventario.inventario_aberto
                and not (cena == "cruz_patrao" and fase_cruz.cruz_game_over)
            ):

                if sistema_cutscenes.passos_ativos:

                    texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
                        jogador,
                        itens_por_id,
                        preparar_proximo_passo,
                    )

                elif dialogo_aberto:

                    if dialogos_pendentes:

                        texto_dialogo = (
                            dialogos_pendentes.pop(0)
                        )

                    else:

                        dialogo_aberto = False
                        sistema_cutscenes.fechar_imagem()
                        

                else:

                    info = cenarios[cena]

                    destino, mensagem, spawn = verificar_saida(
                        jogador,
                        info,
                        saida_bloqueada,
                    )

                    if destino:

                        trocar_cena(
                            destino,
                            spawn,
                        )

                    elif mensagem:

                        texto_dialogo = mensagem
                        dialogo_aberto = True

                    else:

                        alvo = interagir(
                            jogador,
                            info["interacoes"],
                            info["coletaveis"],
                            moradores=info.get("moradores", []),
                        )

                        if isinstance(alvo, Morador):

                            if alvo.acao == "loja_queijo":

                                loja_queijo.abrir()

                            elif alvo.passos and not alvo.conversou:

                                alvo.conversou = True
                                sistema_cutscenes.iniciar(alvo.passos)
                                texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
                                    jogador,
                                    itens_por_id,
                                    preparar_proximo_passo,
                                )

                            else:

                                texto_dialogo = alvo.interagir(jogador)
                                dialogo_aberto = True

                        elif isinstance(alvo, Coletavel):

                            if (
                                alvo.passos
                                and not jogador.possui_item(
                                    alvo.item_id
                                )
                            ):

                                sistema_cutscenes.iniciar(alvo.passos)

                                texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
                                    jogador,
                                    itens_por_id,
                                    preparar_proximo_passo,
                                )

                            else:

                                alvo.interagir(jogador)

                        elif alvo:

                            tocar_som_interacao(alvo)

                            if alvo.get("acao") == "som":

                                pass

                            elif alvo.get("acao") == "loja_queijo":

                                loja_queijo.abrir()

                            elif alvo.get("acao") == "mapa":

                                sistema_mapa.abrir()

                            elif alvo.get("acao") == "sequencia":

                                item_id = alvo["item"]

                                if jogador.possui_item(item_id):

                                    dialogos_pendentes = list(
                                        alvo["texto_repetido"]
                                    )

                                    texto_dialogo = (
                                        dialogos_pendentes.pop(0)
                                    )

                                    dialogo_aberto = True

                                else:

                                    sistema_cutscenes.iniciar(alvo["passos"])

                                    texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
                                        jogador,
                                        itens_por_id,
                                        preparar_proximo_passo,
                                    )

                            else:

                                texto_dialogo = alvo["texto"]
                                dialogo_aberto = True

    # Atualiza a música do cenário
    if intro_estado is not None:
        if intro_estado in (
            "janela",
            "janela_fade_saida",
            "preto_sonin",
            "sonin_fade",
            "sofa_dialogo",
            "sofa_fade_saida",
            "preto_relogio",
            "relogio_fade",
            "relogio_dialogo",
            "relogio_confirmado",
            "relogio_fade_saida",
            "preto_casa",
        ):
            if not intro_ambiente_volume_fixado:
                elapsed_intro = (
                    pygame.time.get_ticks()
                    - intro_audio_inicio_ms
                )
                progresso_audio = min(
                    1.0,
                    elapsed_intro / INTRO_FADE_MS,
                )
                if intro_ambiente_canal is not None:
                    intro_ambiente_canal.set_volume(
                        INTRO_VOLUME_MAXIMO
                        * progresso_audio
                    )
                if elapsed_intro >= INTRO_FADE_MS:
                    intro_ambiente_volume_fixado = True
            elif intro_ambiente_canal is not None:
                intro_ambiente_canal.set_volume(
                    INTRO_VOLUME_MAXIMO
                )
        elif intro_ambiente_canal is not None:
            intro_ambiente_canal.set_volume(0.0)
    else:
        sistema_musicas.atualizar(cena)

    # Tela inicial e introdução
    if intro_estado == "fade_saida":

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso = min(
            1.0,
            elapsed / INTRO_FADE_MS,
        )
        janela.blit(tela_inicial, (0, 0))

        fade = pygame.Surface(
            (WIDTH, HEIGHT),
        ).convert()
        fade.fill((0, 0, 0))
        fade.set_alpha(int(255 * progresso))
        janela.blit(fade, (0, 0))

        if elapsed >= INTRO_FADE_MS:
            intro_estado = "preto"
            intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "preto":

        janela.fill((0, 0, 0))

        elapsed_preto = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        if elapsed_preto >= INTRO_PRETO_MS:
            intro_estado = "janela"
            intro_inicio_ms = pygame.time.get_ticks()
            intro_audio_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "janela":

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso = min(
            1.0,
            elapsed / INTRO_FADE_MS,
        )
        imagem_fade = imagem_intro_janela.copy()
        imagem_fade.set_alpha(int(255 * progresso))
        janela.blit(imagem_fade, (0, 0))

    elif intro_estado == "janela_fade_saida":

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso = min(
            1.0,
            elapsed / INTRO_FADE_MS,
        )
        janela.blit(imagem_intro_janela, (0, 0))

        fade = pygame.Surface(
            (WIDTH, HEIGHT),
        ).convert()
        fade.fill((0, 0, 0))
        fade.set_alpha(int(255 * progresso))
        janela.blit(fade, (0, 0))

        if elapsed >= INTRO_FADE_MS:
            intro_estado = "preto_sonin"
            intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "preto_sonin":

        janela.fill((0, 0, 0))

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        if elapsed >= INTRO_PRETO_MS:
            intro_estado = "sonin_fade"
            intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "sonin_fade":

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso = min(
            1.0,
            elapsed / INTRO_FADE_MS,
        )
        imagem_fade = imagem_intro_sonin.copy()
        imagem_fade.set_alpha(int(255 * progresso))
        janela.blit(imagem_fade, (0, 0))

        if elapsed >= INTRO_FADE_MS * 2:
            intro_estado = "sofa_dialogo"
            intro_inicio_ms = pygame.time.get_ticks()
            intro_texto_atual = INTRO_DIALOGO_SOFA
            mostrar_dialogo_introducao()

    elif intro_estado in ("sofa_dialogo", "sofa_fade_saida"):

        janela.blit(imagem_intro_sonin, (0, 0))

        if intro_estado == "sofa_fade_saida":
            elapsed = (
                pygame.time.get_ticks()
                - intro_inicio_ms
            )
            progresso = min(
                1.0,
                elapsed / INTRO_FADE_MS,
            )
            fade = pygame.Surface(
                (WIDTH, HEIGHT),
            ).convert()
            fade.fill((0, 0, 0))
            fade.set_alpha(int(255 * progresso))
            janela.blit(fade, (0, 0))

            if elapsed >= INTRO_FADE_MS:
                intro_estado = "preto_relogio"
                intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "preto_relogio":

        janela.fill((0, 0, 0))

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        if elapsed >= INTRO_PRETO_MS:
            intro_estado = "relogio_fade"
            intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado in (
        "relogio_fade",
        "relogio_dialogo",
        "relogio_confirmado",
    ):

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )

        if intro_estado == "relogio_fade":
            progresso = min(
                1.0,
                elapsed / INTRO_FADE_MS,
            )
            imagem_fade = imagem_intro_relogio.copy()
            imagem_fade.set_alpha(int(255 * progresso))
            janela.blit(imagem_fade, (0, 0))

            if elapsed >= INTRO_FADE_MS * 2:
                intro_estado = "relogio_dialogo"
                intro_inicio_ms = pygame.time.get_ticks()
                intro_texto_atual = INTRO_DIALOGO_RELOGIO
                mostrar_dialogo_introducao()
        elif intro_estado == "relogio_dialogo":
            janela.blit(imagem_intro_relogio, (0, 0))
        else:
            janela.blit(imagem_intro_relogio, (0, 0))

            elapsed_confirmado = (
                pygame.time.get_ticks()
                - intro_inicio_ms
            )
            if elapsed_confirmado >= INTRO_PRETO_MS:
                intro_estado = "relogio_fade_saida"
                intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "relogio_fade_saida":

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso = min(
            1.0,
            elapsed / INTRO_FADE_MS,
        )
        janela.blit(imagem_intro_relogio, (0, 0))

        fade = pygame.Surface(
            (WIDTH, HEIGHT),
        ).convert()
        fade.fill((0, 0, 0))
        fade.set_alpha(int(255 * progresso))
        janela.blit(fade, (0, 0))

        if elapsed >= INTRO_FADE_MS:
            intro_estado = "preto_casa"
            intro_inicio_ms = pygame.time.get_ticks()

    elif intro_estado == "preto_casa":

        janela.fill((0, 0, 0))

        elapsed = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        if elapsed >= INTRO_PRETO_MS:
            concluir_introducao()

    elif cena == "inicio":

        janela.blit(
            tela_inicial,
            (0, 0),
        )

        texto_tela_cheia = fonte_tela_cheia.render(
            "APERTE F12 PARA TELA CHEIA",
            True,
            (255, 255, 255),
        )
        texto_tela_cheia.set_alpha(220)
        janela.blit(
            texto_tela_cheia,
            texto_tela_cheia.get_rect(
                top=24,
                right=WIDTH - 24,
            ),
        )

    # Cenários
    elif cena in cenarios:

        info = cenarios[cena]

        if cena == "cruz_patrao":
            fase_cruz.atualizar(
                jogador,
                info["paredes"],
                interface_inventario.inventario_aberto or sistema_mapa.aberto,
                dialogo_aberto or bool(sistema_cutscenes.passos_ativos) or sistema_cutscenes.imagem_atual is not None,
                relogio.get_time()
            )

        teclas = pygame.key.get_pressed()

        # Movimentação
        pode_mover = (
            not interface_inventario.inventario_aberto
            and not loja_queijo.aberta
            and not dialogo_aberto
            and not sistema_mapa.aberto
            and not (cena == "cruz_patrao" and fase_cruz.cruz_game_over)
            and not creditos.ativo
        )

        if cena == "rua" and pode_mover:
            cachorro_rua.update()

        if pode_mover:

            jogador.move(
                teclas,
                info["paredes"],
                mascaras_colisao.get(cena),
                [
                    morador.area_colisao
                    for morador in info.get("moradores", [])
                    if morador.visivel
                ],
            )

            if (
                saida_bloqueada
                and not jogador.rect.colliderect(
                    saida_bloqueada["area"]
                )
            ):

                saida_bloqueada = None

        else:

            jogador.estado = "parado"

        jogador.update()

        for morador in info.get("moradores", []):
            morador.update()

        # Fundo
        if cena == "cruz_patrao":
            fase_cruz.desenhar_fundo(janela, jogador)
        else:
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

            item.desenhar(
                janela,
                jogador,
            )

        for morador in info.get("moradores", []):
            if morador.visivel:
                morador.draw(janela)

        if petalas_ativas and cena == "jardim_botanico":
            petalas.desenhar(janela)

        # Fantasmas
        if cena == "cruz_patrao":
            fase_cruz.desenhar_fantasmas(janela)

        # Personagem e cachorro (quem está mais embaixo na tela fica na frente)
        if cena == "rua" and cachorro_rua.pos.y < jogador.rect.bottom:
            cachorro_rua.draw(janela)
            jogador.draw(janela)
        else:
            jogador.draw(janela)
            if cena == "rua":
                cachorro_rua.draw(janela)

        # Camada da frente do monumento
        # Ao concluir a Cruz do Patrão, o jogador segue para o jardim botânico
        if cena == "cruz_patrao":
            if fase_cruz.desenhar_frente(janela, jogador):
                cruz_concluida = True
                trocar_cena("jardim_botanico")

        if pode_mover:
            alvo_interacao = interagir(
                jogador,
                info["interacoes"],
                info["coletaveis"],
                info["saidas"],
                saida_bloqueada,
                info.get("moradores", []),
            )
            interface_inventario.desenhar_hud_interacao(
                janela,
                alvo_interacao,
            )
            interface_inventario.desenhar_hud_mapa(
                janela,
                sistema_mapa.mapa_disponivel(
                    jogador,
                    cena,
                    info["interacoes"],
                ),
            )

        # Cutscene por cima da cena
        sistema_cutscenes.desenhar(janela)

    interface_inventario.desenhar_inventario(
        janela,
        jogador,
    )

    # Popup de item e diálogos
    atualizar_popup_item()

    if (
        not dialogo_aberto
        and popup_item_id is None
        and sistema_cutscenes.passos_ativos
    ):

        texto_dialogo, dialogo_aberto = sistema_cutscenes.proximo_passo(
            jogador,
            itens_por_id,
            preparar_proximo_passo,
        )

    desenhar_popup_item(janela)

    sistema_dialogos.desenhar_dialogo(
    janela,
    dialogo_aberto,
    texto_dialogo,
    popup_item_id,
    )

    # Mapa
    sistema_mapa.desenhar(janela)

    if cena in cenarios:
        interface_inventario.desenhar_hud_moedas(
            janela,
            jogador.lulacoins,
        )

    loja_queijo.desenhar(
        janela,
        jogador,
    )

    creditos.desenhar(janela)

    estados_visuais_intro = (
        "janela",
        "sonin_fade",
        "sofa_dialogo",
        "sofa_fade_saida",
        "relogio_fade",
        "relogio_dialogo",
        "relogio_confirmado",
    )

    if intro_estado in estados_visuais_intro:

        elapsed_pular = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso_pular = min(
            1.0,
            elapsed_pular / INTRO_FADE_MS,
        )

        texto_pular = fonte_pular_intro.render(
            "APERTE ESPACO PARA PULAR",
            True,
            (255, 255, 255),
        )
        texto_pular.set_alpha(
            int(255 * progresso_pular)
        )
        margem = 24
        janela.blit(
            texto_pular,
            (
                WIDTH
                - texto_pular.get_width()
                - margem,
                margem,
            ),
        )

    if intro_estado == "janela":

        elapsed_prosseguir = (
            pygame.time.get_ticks()
            - intro_inicio_ms
        )
        progresso_prosseguir = min(
            1.0,
            elapsed_prosseguir / INTRO_FADE_MS,
        )

        texto_prosseguir = fonte_pular_intro.render(
            "APERTE E OU ENTER PARA PROSSEGUIR",
            True,
            (255, 255, 255),
        )
        texto_prosseguir.set_alpha(
            int(255 * progresso_prosseguir)
        )
        margem = 24
        janela.blit(
            texto_prosseguir,
            (
                WIDTH
                - texto_prosseguir.get_width()
                - margem,
                HEIGHT
                - texto_prosseguir.get_height()
                - margem,
            ),
        )

    largura_fisica, altura_fisica = tela_fisica.get_size()
    escala = min(
        largura_fisica / WIDTH,
        altura_fisica / HEIGHT,
    )
    largura_render = round(WIDTH * escala)
    altura_render = round(HEIGHT * escala)

    if (
        largura_render != largura_fisica
        or altura_render != altura_fisica
    ):
        tela_fisica.fill((0, 0, 0))
        imagem_render = pygame.transform.smoothscale(
            janela,
            (largura_render, altura_render),
        )
        tela_fisica.blit(
            imagem_render,
            (
                (largura_fisica - largura_render) // 2,
                (altura_fisica - altura_render) // 2,
            ),
        )
    else:
        tela_fisica.blit(janela, (0, 0))

    pygame.display.flip()
    relogio.tick(60)


pygame.quit()
exit()