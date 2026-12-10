import random
import pygame
from sys import exit
from pathlib import Path

from classes.coletavel import Coletavel
from classes.interfaces import Interfaces
from classes.loja import Loja
from classes.cachorro import Cachorro
from player import Player
from cenas import Morador, cenarios, personagens, descricoes_itens
from settings import WIDTH, HEIGHT
from cruz_do_patrao.fantasmas import Fantasma


pygame.init()

janela = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pelas Ruas Que Andei")

relogio = pygame.time.Clock()

REPETIR_VIAGEM = True


# Carrega as imagens
tela_inicial = pygame.image.load(
    "src/imagens/Tela_inicial.jpg"
).convert()

tela_inicial = pygame.transform.scale(
    tela_inicial, (WIDTH, HEIGHT)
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


# Imagens da Cruz do Patrão
caminho_cruz = Path("cruz_do_patrao/imagens")

fundo_cruz_noite = pygame.transform.scale(
    pygame.image.load(
        str(caminho_cruz / "Cruz_noite.png")
    ).convert(),
    (WIDTH, HEIGHT),
)

fundo_cruz_dia = pygame.transform.scale(
    pygame.image.load(
        str(caminho_cruz / "Cruz_dia.png")
    ).convert(),
    (WIDTH, HEIGHT),
)

monumento_cruz_noite = pygame.transform.scale(
    pygame.image.load(
        str(caminho_cruz / "Monumento_Cruz.png")
    ).convert_alpha(),
    (WIDTH, HEIGHT),
)

monumento_cruz_dia = pygame.transform.scale(
    pygame.image.load(
        str(caminho_cruz / "Monumento_Cruz_dia.png")
    ).convert_alpha(),
    (720, 550),
)

monumento_dia_rect = monumento_cruz_dia.get_rect(
    topleft=(240, 50)
)

fonte_cruz = pygame.font.Font(
    "src/fontes/PixelifySans.ttf",
    30,
)


caixa_dialogo = pygame.image.load(
    "src/imagens/caixa_dialogo.png"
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

mapa_ui = pygame.transform.scale(
    imagem_mapa, tamanho_mapa
)

mapa_rect = mapa_ui.get_rect(
    center=(WIDTH // 2, HEIGHT // 2)
)

fonte_comandos_mapa = pygame.font.Font(
    "src/fontes/PixelifySans.ttf",
    16,
)


imagens_cutscene = {}

for info in cenarios.values():
    passos_cutscene = list(
        info.get("cutscene_chegada", [])
    )

    for interacao in info.get("interacoes", []):
        passos_cutscene.extend(
            interacao.get("passos", [])
        )

    for item in info["coletaveis"]:
        passos_cutscene.extend(item.passos)

    for morador in info.get("moradores", []):
        passos_cutscene.extend(morador.passos)

    for passo in passos_cutscene:
        caminho = passo.get("imagem")

        if caminho and caminho not in imagens_cutscene:
            imagem = pygame.image.load(caminho).convert()

            imagens_cutscene[caminho] = ajustar_fundo(
                imagem,
                passo.get("preservar_proporcao", False),
            )


# Sistema de diálogos
CAMINHO_PERGAMINHO = "src/imagens/pergaminho.png"
CAMINHO_FONTE = "src/fontes/PressStart2P-Regular.ttf"
CAMINHO_FONTE_RESERVA = "src/fontes/PixelifySans.ttf"

PERSONAGEM_PADRAO = "protagonista"

VELOCIDADE_ANIMACAO_DIALOGO = 0.15
VELOCIDADE_ANIMACAO_POPUP = 0.08
DURACAO_MINIMA_POPUP = 115

LARGURA_CAIXA = 1100
LARGURA_POPUP = 720


LAYOUT_CAIXA = {
    "retrato_pos": (50, 100),
    "retrato_tamanho": (200, 200),
    "nome_centro": (402, 69),
    "texto_x": 275,
    "texto_y": 106,
    "margem_direita": 45,
    "margem_inferior": 92,
    "altura_linha": 28,
    "centralizar_texto": False,
    "cor_nome": (251, 228, 192),
    "cor_texto": (60, 35, 25),
    "dica": "PRESSIONE ENTER",
    "dica_pos": (1010, 246),
    "cor_dica": (125, 69, 52),
}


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


# Caixa de diálogo
caixa_dialogo = escalar_para_largura(
    caixa_dialogo, LARGURA_CAIXA
)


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


LARGURA_TEXTO_CAIXA = (
    caixa_dialogo.get_width()
    - LAYOUT_CAIXA["texto_x"]
    - LAYOUT_CAIXA["margem_direita"]
)

LINHAS_TEXTO_CAIXA = max(
    1,
    (
        caixa_dialogo.get_height()
        - LAYOUT_CAIXA["margem_inferior"]
        - LAYOUT_CAIXA["texto_y"]
    ) // LAYOUT_CAIXA["altura_linha"],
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

faixas_musicais = {
    "inicio": ("src/audio/musica/musica_menu.mp3", 1.0),
    "casa": ("src/audio/musica/pluck.mp3", 0.6),
    "quarto_avo": ("src/audio/musica/pluck.mp3", 0.6),
    "rua": ("src/audio/musica/pluck.mp3", 0.6),
}

# Música do jardim (o arquivo está em src/audio/, fora da pasta musica/)
MUSICA_JARDIM = "src/audio/jardim.mp3"
VOLUME_JARDIM = 0.2  # 0.0 (mudo) a 1.0 (máximo); era 0.5

# Trecho do jardim que será tocado em loop (em segundos)
JARDIM_INICIO = 37    # 0:37
JARDIM_FIM = 110      # 1:50

# Estado da música do jardim
faixa_musica_atual = None
jardim_anoiteceu = False

dialogo_aberto = False
mapa_aberto = False
saida_bloqueada = None

texto_dialogo = ""
dialogos_pendentes = []
passos_ativos = []
imagem_cutscene_atual = None

fonte_item = pygame.font.Font(
    "src/fontes/PixelifySans.ttf", 26
)


# Cutscenes já exibidas
cutscenes_vistas = set()


fonte_item = carregar_fonte(
    CAMINHO_FONTE, 16, 26
)

fonte_nome = carregar_fonte(
    CAMINHO_FONTE, 16, 26
)

fonte_dica = carregar_fonte(
    CAMINHO_FONTE, 8, 16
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

interface_inventario = Interfaces(
    WIDTH,
    HEIGHT,
    sprites_inventario,
    fonte_item,
    fonte_hud=fonte_dica,
    fonte_tecla=fonte_item,
)

# Estado das animações
progresso_dialogo = 0.0
ultima_fala = None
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


# Estado da fase da Cruz do Patrão
fantasmas_cruz = []

tempo_cruz_inicio = None
tempo_cruz_restante = 60
TEMPO_FASE_CRUZ = 60

cruz_ativa = False
cruz_vitoria = False
cruz_game_over = False
cruz_saida_alcancada = False

cruz_saida = pygame.Rect(540, 830, 120, 50)


def iniciar_fase_cruz():

    global fantasmas_cruz
    global tempo_cruz_inicio
    global tempo_cruz_restante
    global cruz_ativa
    global cruz_vitoria
    global cruz_game_over
    global cruz_saida_alcancada

    fantasmas_cruz = [
        Fantasma(230, 430, "branco"),
        Fantasma(250, 720, "branco"),
        Fantasma(400, 250, "branco"),

        Fantasma(750, 380, "roxo"),
        Fantasma(800, 720, "roxo"),
        Fantasma(1050, 400, "roxo"),

        Fantasma(600, 720, "azul"),
        Fantasma(450, 360, "azul"),
        Fantasma(60, 550, "azul"),

        Fantasma(900, 430, "rosa"),
        Fantasma(600, 350, "rosa"),
        Fantasma(950, 780, "rosa"),
    ]

    jogador.lives = 3
    jogador.invulnerable_until = 0

    tempo_cruz_inicio = None
    tempo_cruz_restante = TEMPO_FASE_CRUZ

    cruz_ativa = False
    cruz_vitoria = False
    cruz_game_over = False
    cruz_saida_alcancada = False


def trocar_cena(nome_cena, spawn=None):

    global cena
    global saida_bloqueada
    global dialogo_aberto
    global mapa_aberto
    global texto_dialogo
    global dialogos_pendentes
    global passos_ativos
    global imagem_cutscene_atual
    global jardim_anoiteceu

    if nome_cena not in cenarios:
        raise KeyError(
            f"Cenário desconhecido: {nome_cena}"
        )

    cena = nome_cena

    # Ao entrar novamente no jardim, ele começa no estado diurno.
    if nome_cena == "jardim_botanico":
        jardim_anoiteceu = False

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
    mapa_aberto = False

    texto_dialogo = ""
    dialogos_pendentes = []
    passos_ativos = []
    imagem_cutscene_atual = None

    for saida in cenarios[nome_cena].get("saidas", []):
        if jogador.rect.colliderect(saida["area"]):
            saida_bloqueada = saida
            break

    if nome_cena == "cruz_patrao":
        iniciar_fase_cruz()

    if nome_cena == "rua":
        cachorro_rua.reiniciar()


def viajar_pelo_mapa(nome_cena):

    global passos_ativos
    global texto_dialogo
    global dialogo_aberto
    global imagem_cutscene_atual

    trocar_cena(nome_cena)

    chegada = cenarios[nome_cena].get(
        "cutscene_chegada"
    )

    if chegada and (
        REPETIR_VIAGEM
        or nome_cena not in cutscenes_vistas
    ):
        cutscenes_vistas.add(nome_cena)

        passos_ativos = list(chegada)

        (
            passos_ativos,
            texto_dialogo,
            dialogo_aberto,
            imagem_cutscene_atual,
        ) = preparar_proximo_passo(
            passos_ativos,
            jogador,
        )


def destino_mapa_no_ponto(posicao):

    if not mapa_rect.collidepoint(posicao):
        return None

    coordenada_mapa = (
        int(
            (posicao[0] - mapa_rect.left)
            / escala_mapa
        ),
        int(
            (posicao[1] - mapa_rect.top)
            / escala_mapa
        ),
    )

    return next(
        (
            destino
            for destino in DESTINOS_MAPA
            if destino["area"].collidepoint(
                coordenada_mapa
            )
        ),
        None,
    )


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

        if jogador.rect.colliderect(area_objeto):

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
                    f"{moedas_necessarias} LulaCoins"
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


# Música dos créditos
MUSICA_FINAL = "src/audio/musica/pelas_ruas_que_andei.mp3"
MUSICA_RESERVA = "src/audio/musica/pluck.mp3"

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


def musica_final():
    caminho = MUSICA_FINAL if Path(MUSICA_FINAL).exists() else MUSICA_RESERVA
    return (caminho, 0.8)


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

        # a casa vai escurecendo aos poucos antes de os nomes subirem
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
    global jardim_anoiteceu
    global faixa_musica_atual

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

            # A música começa quando o jardim fica à noite.
            if passo["cena"] == "jardim_botanico":
                jardim_anoiteceu = True
                faixa_musica_atual = None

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

    if (
        cena != "cruz_patrao"
        or not cruz_ativa
        or cruz_vitoria
        or cruz_game_over
    ):
        texto_dialogo = (
            "Só posso consumir o queijo durante a fase da Cruz do Patrão."
        )
    elif not 1 < jogador.lives < 3:
        texto_dialogo = (
            "O queijo só pode ser consumido quando eu tiver 2 vidas."
        )
    else:
        jogador.lives += 2
        jogador.remover_item(item_id)
        texto_dialogo = "Queijo consumido! Ganhei 2 vidas."

    interface_inventario.fechar()
    dialogo_aberto = True


def paginar_dialogo(texto):

    largura_maxima = LARGURA_TEXTO_CAIXA
    max_linhas = LINHAS_TEXTO_CAIXA
    linhas = []

    for paragrafo in texto.splitlines():

        if not paragrafo:
            linhas.append("")
            continue

        linha_atual = ""

        for palavra in paragrafo.split():

            candidata = (
                f"{linha_atual} {palavra}".strip()
            )

            if (
                linha_atual
                and fonte_item.size(candidata)[0]
                > largura_maxima
            ):
                linhas.append(linha_atual)
                linha_atual = palavra
            else:
                linha_atual = candidata

        if linha_atual:
            linhas.append(linha_atual)

    return [
        "\n".join(
            linhas[inicio:inicio + max_linhas]
        )
        for inicio in range(
            0, len(linhas), max_linhas
        )
    ]


def normalizar_fala(fala):

    if isinstance(fala, str):
        fala = {"texto": fala}

    chave = fala.get(
        "personagem",
        PERSONAGEM_PADRAO,
    )

    cadastro = personagens.get(chave, {})

    return {
        "texto": fala.get("texto") or "",
        "nome": (
            fala["nome"]
            if "nome" in fala
            else cadastro.get("nome")
        ),
        "retrato": (
            fala["retrato"]
            if "retrato" in fala
            else cadastro.get("retrato")
        ),
    }


def quebrar_texto(texto, fonte, largura_max):

    linhas = []

    for paragrafo in texto.split("\n"):

        atual = ""

        for palavra in paragrafo.split(" "):

            tentativa = (
                palavra
                if not atual
                else atual + " " + palavra
            )

            if (
                not atual
                or fonte.size(tentativa)[0]
                <= largura_max
            ):
                atual = tentativa
            else:
                linhas.append(atual)
                atual = palavra

        linhas.append(atual)

    return linhas


def desenhar_dialogo(tela, aberto, fala_bruta):

    global progresso_dialogo
    global ultima_fala

    if popup_item_id is not None:

        progresso_dialogo = max(
            0.0,
            progresso_dialogo
            - VELOCIDADE_ANIMACAO_DIALOGO,
        )

        return

    if aberto and fala_bruta:

        ultima_fala = normalizar_fala(
            fala_bruta
        )

        progresso_dialogo = min(
            1.0,
            progresso_dialogo
            + VELOCIDADE_ANIMACAO_DIALOGO,
        )

    else:

        progresso_dialogo = max(
            0.0,
            progresso_dialogo
            - VELOCIDADE_ANIMACAO_DIALOGO,
        )

    if (
        progresso_dialogo <= 0
        or ultima_fala is None
    ):
        return

    fala = ultima_fala
    layout = LAYOUT_CAIXA

    superficie = caixa_dialogo.copy()
    largura, altura = superficie.get_size()

    retrato = carregar_imagem_opcional(
        fala["retrato"]
    )

    if retrato is not None:

        area_w, area_h = layout["retrato_tamanho"]

        escala = min(
            area_w / retrato.get_width(),
            area_h / retrato.get_height(),
        )

        retrato = pygame.transform.smoothscale(
            retrato,
            (
                max(
                    1,
                    int(retrato.get_width() * escala),
                ),
                max(
                    1,
                    int(retrato.get_height() * escala),
                ),
            ),
        )

        pos_x, pos_y = layout["retrato_pos"]

        superficie.blit(
            retrato,
            retrato.get_rect(
                center=(
                    pos_x + area_w // 2,
                    pos_y + area_h // 2,
                )
            ),
        )

    if fala["nome"]:

        nome = fonte_nome.render(
            fala["nome"],
            False,
            layout["cor_nome"],
        )

        superficie.blit(
            nome,
            nome.get_rect(
                center=layout["nome_centro"]
            ),
        )

    y_texto = layout["texto_y"]

    for linha in quebrar_texto(
        fala["texto"],
        fonte_item,
        LARGURA_TEXTO_CAIXA,
    )[:LINHAS_TEXTO_CAIXA]:

        imagem_linha = fonte_item.render(
            linha,
            False,
            layout["cor_texto"],
        )

        x_linha = layout["texto_x"]

        if layout["centralizar_texto"]:

            x_linha += (
                LARGURA_TEXTO_CAIXA
                - imagem_linha.get_width()
            ) // 2

        superficie.blit(
            imagem_linha,
            (x_linha, y_texto),
        )

        y_texto += layout["altura_linha"]

    if layout["dica"]:

        dica = fonte_dica.render(
            layout["dica"],
            False,
            layout["cor_dica"],
        )

        superficie.blit(
            dica,
            dica.get_rect(
                midright=layout["dica_pos"]
            ),
        )

    caixa_rect = superficie.get_rect(
        midbottom=(WIDTH // 2, HEIGHT - 20)
    )

    if progresso_dialogo < 1.0:

        reduzida = pygame.transform.smoothscale(
            superficie,
            (
                largura,
                max(
                    1,
                    int(altura * progresso_dialogo),
                ),
            ),
        )

        reduzida.set_alpha(
            int(255 * progresso_dialogo)
        )

        tela.blit(
            reduzida,
            reduzida.get_rect(
                midbottom=caixa_rect.midbottom
            ),
        )

    else:

        tela.blit(
            superficie,
            caixa_rect,
        )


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

        for linha in quebrar_texto(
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


# Atualiza a fase da Cruz do Patrão
def atualizar_fase_cruz():

    global tempo_cruz_inicio
    global tempo_cruz_restante
    global cruz_ativa
    global cruz_vitoria
    global cruz_game_over

    if cena != "cruz_patrao":
        return

    # O cronômetro só começa depois da cutscene de chegada
    if (
        tempo_cruz_inicio is None
        and not dialogo_aberto
        and not passos_ativos
        and imagem_cutscene_atual is None
    ):

        tempo_cruz_inicio = pygame.time.get_ticks()
        cruz_ativa = True

    if (
        not cruz_ativa
        or cruz_vitoria
        or cruz_game_over
        or tempo_cruz_inicio is None
    ):
        return

    # pausa o cronometro enquanto o inventario ou mapa estiver aberto
    if interface_inventario.inventario_aberto or mapa_aberto:
        tempo_cruz_inicio += relogio.get_time()
        return

    tempo_decorrido = (
        pygame.time.get_ticks()
        - tempo_cruz_inicio
    ) // 1000

    tempo_cruz_restante = max(
        0,
        TEMPO_FASE_CRUZ - tempo_decorrido,
    )

    # Os fantasmas ficam parados enquanto uma tela do jogo está aberta
    if not interface_inventario.inventario_aberto and not mapa_aberto:

        for fantasma in fantasmas_cruz:

            fantasma.move(
                cenarios["cruz_patrao"]["paredes"]
            )

            if jogador.rect.colliderect(
                fantasma.rect
            ):
                jogador.take_damage()

    if jogador.lives <= 0:

        jogador.lives = 0
        cruz_game_over = True
        cruz_ativa = False

    elif tempo_cruz_restante <= 0:

        fantasmas_cruz.clear()
        cruz_vitoria = True
        cruz_ativa = False


def desenhar_hud_cruz():

    texto_tempo = fonte_cruz.render(
        f"AMANHECER: {tempo_cruz_restante}s",
        True,
        (255, 255, 255),
    )

    texto_vidas = fonte_cruz.render(
        f"VIDAS: {max(0, jogador.lives)}",
        True,
        (255, 255, 255),
    )

    janela.blit(
        texto_tempo,
        (35, 30),
    )

    janela.blit(
        texto_vidas,
        (35, 70),
    )

    if cruz_vitoria:

        mensagem = fonte_cruz.render(
            "FASE CONCLUIDA!",
            True,
            (255, 240, 170),
        )

        janela.blit(
            mensagem,
            mensagem.get_rect(
                center=(WIDTH // 2, 120)
            ),
        )

        dica = fonte_comandos_mapa.render(
            "Vá até a saída ou pressione M para abrir o mapa",
            True,
            (255, 255, 255),
        )

        janela.blit(
            dica,
            dica.get_rect(
                center=(WIDTH // 2, 165)
            ),
        )

    elif cruz_game_over:

        mensagem = fonte_cruz.render(
            "GAME OVER - PRESSIONE R",
            True,
            (255, 80, 80),
        )

        janela.blit(
            mensagem,
            mensagem.get_rect(
                center=(WIDTH // 2, 120)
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

            if loja_queijo.aberta:

                if evento.button == 1:
                    loja_queijo.processar_clique(
                        evento.pos,
                        jogador,
                    )

            elif cena == "inicio":

                if botao_jogar.collidepoint(evento.pos):

                    trocar_cena("casa")

                elif botao_sair.collidepoint(evento.pos):

                    game_ativo = False

                elif botao_creditos.collidepoint(evento.pos):

                    cena = "creditos"

            elif mapa_aberto and evento.button == 1:

                destino = destino_mapa_no_ponto(
                    evento.pos
                )

                if destino:
                    viajar_pelo_mapa(
                        destino["cena"]
                    )

            elif (
                interface_inventario.inventario_aberto
                and cena in cenarios
                and evento.button == 1
            ):

                item_id = interface_inventario.item_na_posicao(
                    evento.pos,
                    jogador.inventario,
                )
                item = itens_por_id.get(item_id)

                if item_id == loja_queijo.item_id:
                    usar_queijo_manteiga()

                elif item and item.texto_releitura:
                    dialogos_pendentes = paginar_dialogo(
                        item.texto_releitura
                    )
                    texto_dialogo = dialogos_pendentes.pop(0)
                    dialogo_aberto = True
                    interface_inventario.fechar()

        # Teclado
        if evento.type == pygame.KEYDOWN:

            if loja_queijo.aberta:
                loja_queijo.processar_tecla(
                    evento.key,
                    jogador,
                )

            # Reinicia a fase se perder todas as vidas
            elif (
                cena == "cruz_patrao"
                and evento.key == pygame.K_r
                and cruz_game_over
            ):

                iniciar_fase_cruz()

                posicionar_jogador(
                    jogador,
                    "cruz_patrao",
                )

            elif mapa_aberto:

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
                        viajar_pelo_mapa(
                            destino["cena"]
                        )

            elif (
                evento.key == pygame.K_m
                and cena in cenarios
                and interface_inventario.mapa_disponivel(
                    jogador,
                    cena,
                    cenarios[cena]["interacoes"],
                )
                and not interface_inventario.inventario_aberto
                and not dialogo_aberto
            ):

                mapa_aberto = True

            # Abre ou fecha o inventário
            elif (
                evento.key == pygame.K_TAB
                and cena in cenarios
                and not dialogo_aberto
                and not cruz_game_over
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

                if passos_ativos:

                    (
                        passos_ativos,
                        texto_dialogo,
                        dialogo_aberto,
                        imagem_cutscene_atual,
                    ) = preparar_proximo_passo(
                        passos_ativos,
                        jogador,
                    )

                elif dialogos_pendentes:

                    texto_dialogo = (
                        dialogos_pendentes.pop(0)
                    )

                else:

                    dialogo_aberto = False
                    imagem_cutscene_atual = None

            # Interações com E
            elif (
                evento.key == pygame.K_e
                and cena in cenarios
                and not interface_inventario.inventario_aberto
                and not cruz_game_over
            ):

                if passos_ativos:

                    (
                        passos_ativos,
                        texto_dialogo,
                        dialogo_aberto,
                        imagem_cutscene_atual,
                    ) = preparar_proximo_passo(
                        passos_ativos,
                        jogador,
                    )

                elif dialogo_aberto:

                    if dialogos_pendentes:

                        texto_dialogo = (
                            dialogos_pendentes.pop(0)
                        )

                    else:

                        dialogo_aberto = False
                        imagem_cutscene_atual = None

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
                                passos_ativos = list(alvo.passos)

                                (
                                    passos_ativos,
                                    texto_dialogo,
                                    dialogo_aberto,
                                    imagem_cutscene_atual,
                                ) = preparar_proximo_passo(
                                    passos_ativos,
                                    jogador,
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

                                passos_ativos = list(
                                    alvo.passos
                                )

                                (
                                    passos_ativos,
                                    texto_dialogo,
                                    dialogo_aberto,
                                    imagem_cutscene_atual,
                                ) = preparar_proximo_passo(
                                    passos_ativos,
                                    jogador,
                                )

                            else:

                                alvo.interagir(jogador)

                        elif alvo:

                            if alvo.get("acao") == "loja_queijo":

                                loja_queijo.abrir()

                            elif alvo.get("acao") == "mapa":

                                mapa_aberto = True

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

                                    passos_ativos = list(
                                        alvo["passos"]
                                    )

                                    (
                                        passos_ativos,
                                        texto_dialogo,
                                        dialogo_aberto,
                                        imagem_cutscene_atual,
                                    ) = preparar_proximo_passo(
                                        passos_ativos,
                                        jogador,
                                    )

                            else:

                                texto_dialogo = alvo["texto"]
                                dialogo_aberto = True

    # Controle das músicas
    faixa_desejada = faixas_musicais.get(cena)

    # Música especial do jardim: só começa depois do anoitecer.
    if cena == "jardim_botanico" and jardim_anoiteceu:
        faixa_desejada = (
            MUSICA_JARDIM,
            VOLUME_JARDIM,
        )

    if creditos.ativo:
        faixa_desejada = musica_final()

    if faixa_desejada != faixa_musica_atual:

        if faixa_musica_atual is not None:
            pygame.mixer.music.stop()

        if faixa_desejada is not None:
            caminho_musica, volume_musica = faixa_desejada

            # Se o arquivo não existir, o jogo continua sem música
            # e o erro aparece só como aviso no terminal.
            try:
                pygame.mixer.music.load(caminho_musica)
                pygame.mixer.music.set_volume(volume_musica)

                if caminho_musica == MUSICA_JARDIM:
                    # toca só o trecho; o loop é feito logo abaixo
                    pygame.mixer.music.play(start=JARDIM_INICIO)
                else:
                    pygame.mixer.music.play(-1)
            except pygame.error as erro:
                print(
                    f"Não foi possível tocar {caminho_musica}: {erro}"
                )

        faixa_musica_atual = faixa_desejada

    # Loop do trecho do jardim (de JARDIM_INICIO até JARDIM_FIM)
    if (
        faixa_musica_atual is not None
        and faixa_musica_atual[0] == MUSICA_JARDIM
    ):
        duracao_trecho_ms = (JARDIM_FIM - JARDIM_INICIO) * 1000

        if (
            not pygame.mixer.music.get_busy()
            or pygame.mixer.music.get_pos() >= duracao_trecho_ms
        ):
            try:
                pygame.mixer.music.play(start=JARDIM_INICIO)
            except pygame.error:
                pass

    # Tela inicial
    if cena == "inicio":

        janela.blit(
            tela_inicial,
            (0, 0),
        )

    # Cenários
    elif cena in cenarios:

        info = cenarios[cena]

        atualizar_fase_cruz()

        teclas = pygame.key.get_pressed()

        # Movimentação
        pode_mover = (
            not interface_inventario.inventario_aberto
            and not loja_queijo.aberta
            and not dialogo_aberto
            and not mapa_aberto
            and not cruz_game_over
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

            if cruz_vitoria:
                janela.blit(
                    fundo_cruz_dia,
                    (0, 0),
                )
            else:
                janela.blit(
                    fundo_cruz_noite,
                    (0, 0),
                )

            # Camada de trás do monumento
            if jogador.rect.bottom < 510:

                if cruz_vitoria:

                    janela.blit(
                        monumento_cruz_dia,
                        monumento_dia_rect,
                    )

                else:

                    janela.blit(
                        monumento_cruz_noite,
                        (0, 0),
                    )

        else:

            janela.blit(
                fundos[cena],
                (0, 0),
            )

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

            for fantasma in fantasmas_cruz:
                fantasma.draw(janela)

        # Personagem e cachorro (quem está mais embaixo na tela fica na frente)
        if cena == "rua" and cachorro_rua.pos.y < jogador.rect.bottom:
            cachorro_rua.draw(janela)
            jogador.draw(janela)
        else:
            jogador.draw(janela)
            if cena == "rua":
                cachorro_rua.draw(janela)

        # Camada da frente do monumento
        if cena == "cruz_patrao":

            if jogador.rect.bottom >= 510:

                if cruz_vitoria:

                    janela.blit(
                        monumento_cruz_dia,
                        monumento_dia_rect,
                    )

                else:

                    janela.blit(
                        monumento_cruz_noite,
                        (0, 0),
                    )

            # Saída depois de amanhecer
            if cruz_vitoria:

                pygame.draw.polygon(
                    janela,
                    (255, 240, 170),
                    [
                        (600, 825),
                        (580, 850),
                        (592, 850),
                        (592, 870),
                        (608, 870),
                        (608, 850),
                        (620, 850),
                    ],
                )

                if jogador.rect.colliderect(cruz_saida):
                    cruz_saida_alcancada = True

                if cruz_saida_alcancada:
                    mapa_aberto = True

            desenhar_hud_cruz()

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
                interface_inventario.mapa_disponivel(
                    jogador,
                    cena,
                    info["interacoes"],
                ),
            )

        # Cutscene por cima da cena
        if imagem_cutscene_atual is not None:

            janela.blit(
                imagens_cutscene[imagem_cutscene_atual],
                (0, 0),
            )

    interface_inventario.desenhar_inventario(
        janela,
        jogador,
    )

    # Popup de item e diálogos
    atualizar_popup_item()

    if (
        not dialogo_aberto
        and popup_item_id is None
        and passos_ativos
    ):

        (
            passos_ativos,
            texto_dialogo,
            dialogo_aberto,
            imagem_cutscene_atual,
        ) = preparar_proximo_passo(
            passos_ativos,
            jogador,
        )

    desenhar_popup_item(janela)

    desenhar_dialogo(
        janela,
        dialogo_aberto,
        texto_dialogo,
    )

    # Mapa
    if mapa_aberto:

        janela.fill((18, 14, 30))

        janela.blit(
            mapa_ui,
            mapa_rect,
        )

        dica_mapa = fonte_comandos_mapa.render(
            "0-3: escolher  |  Clique: viajar  |  Esc: fechar",
            True,
            (255, 255, 255),
        )

        dica_rect = dica_mapa.get_rect(
            center=(
                WIDTH // 2,
                mapa_rect.bottom - 34,
            )
        )

        sombra_dica = fonte_comandos_mapa.render(
            "0-3: escolher  |  Clique: viajar  |  Esc: fechar",
            True,
            (45, 28, 38),
        )

        janela.blit(
            sombra_dica,
            dica_rect.move(1, 1),
        )

        janela.blit(
            dica_mapa,
            dica_rect,
        )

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

    pygame.display.flip()
    relogio.tick(60)


pygame.quit()
exit()