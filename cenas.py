
import pygame
from classes.coletavel import Coletavel


def retangulo(x1, y1, x2, y2):
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)


# Colisões da casa
paredes_casa = [
    retangulo(69, 157, 170, 415),
    retangulo(42, 44, 598, 386),
    retangulo(42, 45, 60, 855),
    retangulo(42, 839, 438, 895),
    retangulo(543, 841, 1160, 895),
    retangulo(599, 43, 619, 714),

    # Parede da sala, deixando espaço para a porta
    retangulo(602, 228, 680, 506),
    retangulo(790, 228, 1141, 506),

    retangulo(1141, 229, 1157, 854),
    retangulo(179, 265, 603, 409),
    retangulo(55, 486, 154, 840),
    retangulo(803, 737, 1067, 838),
    retangulo(866, 456, 1045, 555),
    retangulo(794, 432, 850, 544),
    retangulo(634, 498, 673, 546),
    retangulo(1074, 498, 1127, 541),
    retangulo(425, 614, 590, 728),
    retangulo(478, 572, 537, 611),
    retangulo(365, 642, 421, 703),
    retangulo(477, 618, 535, 770),
    retangulo(722, 792, 778, 829),
    retangulo(1085, 806, 1130, 827),
]


sobreposicao_casa = [
    (retangulo(423, 570, 594, 730), 728),
    (retangulo(480, 510, 538, 574), 611),
    (retangulo(363, 583, 425, 707), 703),
    (retangulo(55, 439, 154, 841), 840),
    (retangulo(797, 727, 1068, 836), 838),
    (retangulo(705, 700, 795, 830), 829),
    (retangulo(1076, 697, 1140, 832), 827),
]


# Itens que o jogador precisa encontrar
coletaveis_casa = [
    Coletavel(
        item_id="chave_vovo",
        nome="Chave da vovó",
        imagem="src/sprites/coletaveis/key_A_bronze.png",
        posicao=(940, 648),
        tamanho=(20, 36),
        rotacao=90,
        area_interacao=retangulo(908, 612, 972, 684),
        coletavel_no_chao=False,
    ),

    Coletavel(
        item_id="dinheiro",
        nome="Dinheiro",
        imagem="src/sprites/coletaveis/dinheiro.png",
        posicao=(450, 580),
        tamanho=(32, 32),
        rotacao=0,
        area_interacao=retangulo(380, 540, 465, 625),
    ),

    Coletavel(
        item_id="cartao_vem",
        nome="Cartão VEM",
        imagem="src/sprites/coletaveis/vem_sprite.png",
        posicao=(890, 480),
        tamanho=(30, 30),
        rotacao=0,
        area_interacao=retangulo(850, 540, 940, 620),
    ),
]


# Objetos com os quais o jogador pode interagir
interacoes = [
    {
        "id": "vaso_esquerdo",
        "area": retangulo(705, 700, 795, 830),
        "acao": "dialogo",
        "texto": "Minha avó ama plantas, elas estão por toda a parte.",
    },

    {
        "id": "vaso_direito",
        "area": retangulo(1076, 697, 1140, 832),
        "acao": "sequencia",
        "item": "chave_vovo",
        "texto_repetido": [
            "Esta planta parece bem cuidada.",
            "Não há mais nada de interessante aqui.",
        ],
        "passos": [
            {
                "tipo": "dialogo",
                "texto": "Esta planta parece bem cuidada."
            },
            {
                "tipo": "cutscene",
                "imagem": "src/imagens/cutscenes/chave_cutscene_01.jpeg",
                "texto": None,
            },
            {
                "tipo": "cutscene",
                "imagem": "src/imagens/cutscenes/chave_cutscene_01.jpeg",
                "texto": "Parece haver algo brilhando ali.",
            },            
            {
                "tipo": "recompensa",
                "item": "chave_vovo",
            },
            {
                "tipo": "dialogo",
                "texto": "Você obteve uma chave.",
            },
        ],
    },
]


# Colisões do quarto da avó
paredes_quarto_avo = [
    # Limites das paredes
    retangulo(40, 110, 1160, 135),
    retangulo(40, 120, 60, 840),
    retangulo(1140, 120, 1160, 840),

    # Parede inferior, deixando a porta livre
    retangulo(40, 840, 438, 865),
    retangulo(543, 840, 1160, 865),

    # Cama e criado-mudo
    retangulo(60, 285, 435, 565),

    # Guarda-roupa
    retangulo(430, 160, 705, 395),

    # Cadeira de balanço
    retangulo(715, 285, 900, 515),

    # Banquinho
    retangulo(790, 440, 900, 505),

    # Cômoda
    retangulo(900, 240, 1140, 445),

    # Mesa de costura
    retangulo(875, 610, 1075, 840),

    # Cestos
    retangulo(700, 750, 835, 840),

    # Plantas
    retangulo(60, 560, 150, 680),
    retangulo(1090, 650, 1140, 830),
]


# Colisões da rua
paredes_rua = [
    # Casas do outro lado da rua
    retangulo(0, 0, 1200, 235),

    # Fachada da casa amarela
    retangulo(0, 365, 635, 760),

    # Limites laterais
    retangulo(0, 235, 15, 896),
    retangulo(1185, 235, 1200, 896),

    # Moto
    retangulo(170, 245, 275, 300),

    # Carro
    retangulo(755, 285, 905, 380),

    # Postes
    retangulo(55, 450, 80, 820),
    retangulo(940, 245, 965, 420),
    retangulo(1150, 260, 1175, 470),

    # Caixa de lixo na calçada
    retangulo(112, 738, 155, 800),

    # Cerca superior do quintal
    retangulo(635, 485, 1145, 515),

    # Cerca inferior do quintal
    retangulo(628, 740, 805, 770),
    retangulo(900, 740, 1145, 770),

    # Árvores
    retangulo(665, 475, 710, 530),
    retangulo(660, 595, 705, 655),

    # Palmeira
    retangulo(1060, 620, 1110, 690),

    # ==================================
    # PARADA DE ÔNIBUS
    # ==================================

    # Parte de cima e estrutura da parada
    retangulo(735, 565, 1015, 625),

    # Painel e banco da parada
    retangulo(750, 625, 1000, 725),

    # Apoio esquerdo
    retangulo(742, 700, 755, 785),

    # Apoio direito
    retangulo(995, 700, 1008, 785),

    # Banco da parada
    retangulo(760, 700, 990, 740),

    # Plantas e vasos
    retangulo(780, 520, 820, 570),
    retangulo(800, 690, 840, 735),
    retangulo(850, 690, 885, 735),
    retangulo(1080, 480, 1120, 530),
]


# Cenários do jogo
cenarios = {
    "casa": {
        "imagem": "src/imagens/casa.png",
        "spawn": (850, 640),
        "paredes": paredes_casa,
        "sobreposicao": sobreposicao_casa,
        "coletaveis": coletaveis_casa,
        "interacoes": interacoes,

        "saidas": [
            # Passagem para o quarto da avó
            {
                "area": retangulo(438, 810, 543, 896),
                "destino": "quarto_avo",
                "requisitos": [],
            },

            # Porta de madeira da sala para a rua
            {
                "area": retangulo(680, 430, 790, 520),
                "destino": "rua",
                "requisitos": [
                    "chave_vovo",
                    "dinheiro",
                    "cartao_vem",
                ],
            },
        ],
    },

    "quarto_avo": {
        "imagem": "src/imagens/quarto_avo.png",
        "spawn": (490, 700),
        "paredes": paredes_quarto_avo,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],

        "saidas": [
            {
                "area": retangulo(438, 810, 543, 896),
                "destino": "casa",
                "requisitos": [],
            },
        ],
    },

    "rua": {
        "imagem": "src/imagens/rua_casa.jpeg",
        "spawn": (400, 780),
        "paredes": paredes_rua,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],

        "saidas": [
            {
                "area": retangulo(240, 760, 360, 840),
                "destino": "casa",
                "requisitos": [],
            },
        ],
    },
}
