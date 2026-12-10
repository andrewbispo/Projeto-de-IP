import pygame

from classes.npc import NPC
from classes.coletavel import Coletavel
from settings import HEIGHT, WIDTH


def retangulo(x1, y1, x2, y2):
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)


personagens = {
    "protagonista": {
        "nome": "Você",
        "retrato": "src/imagens/protagonista.png",
    },
    "avo": {
        "nome": "Vovó",
        "retrato": "src/imagens/avo.png",
    },
    "vendedor": {
        "nome": "Vendedor",
        "retrato": "src/imagens/vendedor.png",
    },
}

descricoes_itens = {
    "chave_vovo": "Abre o quarto da vovó.",
    "cartao_vem": "Agora você pode utilizar o transporte público do Recife!",
    "bilhete_avo": "Clique nele no inventário para reler.",
    "queijo_manteiga": "Recupera 2 vidas",
}


paredes_casa = [
    retangulo(69, 157, 170, 415),
    retangulo(42, 44, 598, 386),
    retangulo(42, 45, 60, 855),
    retangulo(42, 839, 438, 895),
    retangulo(543, 841, 1160, 895),
    retangulo(0, 896, 1200, 897),
    retangulo(599, 43, 619, 714),

    retangulo(602, 228, 680, 506),
    retangulo(680, 228, 790, 506),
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
        passos=[
            {
                "tipo": "recompensa",
                "item": "chave_vovo",
            },
            {
                "tipo": "dialogo",
                "texto": "Agora posso abrir a porta do quarto da vovó.",
            },
        ],
    ),

    Coletavel(
        item_id="dinheiro",
        nome="Dinheiro",
        imagem="src/sprites/coletaveis/dinheiro.png",
        posicao=(450, 580),
        tamanho=(32, 32),
        rotacao=0,
        area_interacao=retangulo(380, 540, 465, 625),
        valor_moedas=50,
        passos=[
            {
                "tipo": "recompensa",
                "item": "dinheiro",
            },
            {
                "tipo": "dialogo",
                "texto": "Isso deve dar para as compras da vovó.",
            },
        ],
    ),

    Coletavel(
        item_id="cartao_vem",
        nome="Cartão VEM",
        imagem="src/sprites/coletaveis/vem_sprite.png",
        posicao=(890, 480),
        tamanho=(30, 30),
        rotacao=0,
        area_interacao=retangulo(850, 540, 940, 620),
        passos=[
            {
                "tipo": "recompensa",
                "item": "cartao_vem",
            },
            {
                "tipo": "dialogo",
                "texto": "Agora sim! Com o cartão VEM, eu posso pegar o ônibus.",
            },
        ],
    ),
]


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
                "texto": "Achei a chave da vovó!",
            },
        ],
    },
]


paredes_quarto_avo = [
    retangulo(154, 145, 1045, 170),
    retangulo(154, 170, 180, 716),
    retangulo(1022, 170, 1045, 716),

    retangulo(183, 320, 355, 595),
    retangulo(360, 350, 448, 452),
    retangulo(450, 225, 600, 452),
    retangulo(600, 335, 740, 452),
    retangulo(740, 390, 816, 415),
    retangulo(816, 335, 929, 488),
    retangulo(968, 375, 1022, 439),

    retangulo(925, 450, 1010, 590),
    retangulo(960, 590, 1022, 714),

    retangulo(195, 650, 250, 714),
    retangulo(275, 668, 338, 714),

    retangulo(0, 716, 417, 896),
    retangulo(565, 716, 1200, 896),
    retangulo(417, 716, 438, 790),
    retangulo(543, 716, 565, 790),
    retangulo(417, 790, 565, 896),
]


coletaveis_quarto_avo = [
    Coletavel(
        item_id="bilhete_avo",
        nome="Bilhete da vovó",
        imagem="src/sprites/coletaveis/bilhete.png",
        posicao=(860, 410),
        tamanho=(24, 30),
        rotacao=0,
        area_interacao=retangulo(800, 450, 945, 535),
        texto_releitura=(
            "Meu bem,\n"
            "saí cedinho e não quis te acordar. Tava dormindo que nem pedra no sofá, visse?\n\n"
            "Quero que tu me quebre um galho no Mercado de São José. Leva o cartão do VEM e o dinheiro das compras, compra só o básico.\n\n"
            "• macaxeira\n"
            "• queijo coalho\n"
            "• charque\n"
            "• coentro\n"
            "• cuscuz\n"
            "• um caldo de cana pra tu, que merece\n\n"
            "Volta antes de escurecer, meu xodó. Não demora que a chuva em Recife não avisa.\n"
            "Beijo da Vó"
        ),
        passos=[
            {
                "tipo": "cutscene",
                "imagem": "src/imagens/cutscene_bilhete.jpeg",
                "texto": None,
            },
            {
                "tipo": "cutscene",
                "imagem": "src/imagens/cutscene_bilhete.jpeg",
                "texto": "Um bilhete...",
            },
            {
                "tipo": "cutscene",
                "imagem": "src/imagens/cutscene_bilhete.jpeg",
                "texto": "Deve ser da vovó.",
            },
            {
                "tipo": "recompensa",
                "item": "bilhete_avo",
            },
            {
                "tipo": "dialogo",
                "texto": "Vou guardá-lo para ler com calma.",
            },
        ],
    ),
]


paredes_rua = [
    retangulo(0, 0, 1200, 235),
    retangulo(0, 365, 635, 760),

    retangulo(0, 235, 15, 896),
    retangulo(1185, 235, 1200, 896),

    retangulo(170, 245, 275, 300),
    retangulo(755, 285, 905, 380),

    retangulo(55, 450, 80, 820),
    retangulo(940, 245, 965, 420),
    retangulo(1150, 260, 1175, 470),

    retangulo(635, 485, 1145, 515),
    retangulo(628, 740, 805, 770),
    retangulo(900, 740, 1145, 770),

    retangulo(665, 475, 710, 530),
    retangulo(660, 595, 705, 655),

    retangulo(1060, 620, 1110, 690),

    retangulo(730, 565, 870, 665),

    retangulo(780, 520, 820, 570),
    retangulo(800, 690, 840, 735),
    retangulo(850, 690, 885, 735),
    retangulo(1080, 480, 1120, 530),
]


interacoes_rua = [
    {
        "id": "parada_onibus",
        "area": retangulo(805, 690, 905, 800),
        "acao": "mapa",
    },
]


npcs_mercado = [
    NPC(
        identificador="vendedora",
        nome="Vendedora",
        pasta_sprites="src/sprites/npc vendedora",
        posicao=(470, 250),
        area_interacao=retangulo(370, 200, 570, 330),
        texto="",
        acao="loja_queijo",
        intervalo_ms=2100,
        sequencia_direcoes=(
            "south",
            "south",
            "south-east",
            "south",
            "south-west",
        ),
        fase=0,
    ),
    NPC(
        identificador="homem_meia_noite",
        nome="Homem da Meia Noite",
        pasta_sprites="src/sprites/npc homem da meia noite",
        posicao=(764, 312),
        area_interacao=retangulo(664, 212, 864, 412),
        texto="cuidado com a perna cabeluda!!!!",
        intervalo_ms=1500,
        sequencia_direcoes=(
            "south",
            "south-east",
            "south",
            "south",
            "south-west",
        ),
        fase=1,
    ),
    NPC(
        identificador="cria_do_ibura",
        nome="Cria do Ibura",
        pasta_sprites="src/sprites/npc cria do ibura homem",
        posicao=(300, 650),
        area_interacao=retangulo(200, 603, 400, 720),
        texto="caldo de cana do ratoso, daquele jeito",
        intervalo_ms=2400,
        sequencia_direcoes=(
            "south",
            "south",
            "south-west",
            "south",
            "south-east",
        ),
        fase=2,
    ),
    NPC(
        identificador="homem_charque",
        nome="Homem que vende charque",
        pasta_sprites="src/sprites/npc homem q vende caldo de cana ou peixe",
        posicao=(651, 630),
        area_interacao=retangulo(551, 585, 751, 720),
        texto="casada?",
        escala=2.0,
        intervalo_ms=1700,
        sequencia_direcoes=(
            "south",
            "south-east",
            "south",
            "south-west",
            "south",
        ),
        fase=3,
    ),
    NPC(
        identificador="velhinha",
        nome="Velhinha",
        pasta_sprites="src/sprites/npc de velhinha",
        posicao=(210, 700),
        area_interacao=retangulo(110, 726, 310, 810),
        texto="odeio crianças",
        intervalo_ms=2800,
        sequencia_direcoes=(
            "south",
            "south-west",
            "south",
            "south",
            "south-east",
        ),
        fase=4,
    ),
    NPC(
        identificador="gato",
        nome="Gato",
        pasta_sprites="src/sprites/npc gato",
        posicao=(750, 800),
        area_interacao=retangulo(650, 700, 850, 850),
        texto="Miau! (apenas um gatinho inocente e feliz nesse mundo cruel capitalista)",
        intervalo_ms=1300,
        sequencia_direcoes=(
            "south",
            "south-east",
            "south",
            "south-west",
            "south",
            "south",
        ),
        fase=5,
    ),
    NPC(
        identificador="guia_turistico",
        nome="Guia turístico",
        pasta_sprites="src/sprites/npc guia turístico",
        posicao=(857, 852),
        area_interacao=retangulo(757, 807, 957, 880),
        texto="Olha o chip da OOOOOOOOOOI!",
        escala=2.0,
        intervalo_ms=1900,
        sequencia_direcoes=(
            "south",
            "south",
            "south-west",
            "south-east",
            "south",
        ),
        fase=1,
    ),
    NPC(
        identificador="senhora_simpatica",
        nome="Senhora simpática",
        pasta_sprites="src/sprites/npc senhora simpatica",
        posicao=(416, 849),
        area_interacao=retangulo(316, 749, 516, 899),
        texto="ai meu deus acerola goiaba morango abacaxi laranja e aí",
        intervalo_ms=2600,
        sequencia_direcoes=(
            "south",
            "south-west",
            "south",
            "south-east",
            "south",
            "south",
        ),
        fase=2,
    ),
]


paredes_limites_destinos = [
    retangulo(0, 0, WIDTH, 16),
    retangulo(0, 0, 16, HEIGHT),
    retangulo(WIDTH - 16, 0, WIDTH, HEIGHT),
    retangulo(0, HEIGHT - 16, WIDTH, HEIGHT),
]


paredes_limites_jardim = [
    *paredes_limites_destinos,
    retangulo(0, 0, WIDTH, 68),
    retangulo(0, HEIGHT - 130, WIDTH, HEIGHT),
]


paredes_cruz_patrao = [
    *paredes_limites_destinos,

    retangulo(0, 0, WIDTH, 230),

    retangulo(470, 420, 730, 580),

    retangulo(180, 325, 425, 350),
    retangulo(725, 325, 965, 350),

    retangulo(125, 655, 540, 685),
    retangulo(725, 655, 1020, 685),

    retangulo(140, 330, 165, 455),
    retangulo(140, 530, 165, 655),
    retangulo(980, 330, 1005, 455),
    retangulo(980, 530, 1005, 655),

    retangulo(310, 445, 350, 590),
    retangulo(850, 445, 890, 590),
]


cutscene_onibus_mercado = [
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_1.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_1.jpeg",
        "texto": "Vou em busca da minha avó. Espero encontrá-la.",
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_2.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_2.jpeg",
        "texto": "No mercado, vou fazer as compras que ela pediu.",
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_3.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_4.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_5.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_6.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_6.jpeg",
        "texto": "Cheguei! Vou comprar algo que ela gosta.",
    },
]


cutscene_onibus_cruz_patrao = [
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_1.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_1.jpeg",
        "texto": "Será que a vovó foi passear perto do mar?",
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_2.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_2.jpeg",
        "texto": "Ela sempre gostou de ver o mar. Vou procurar por lá.",
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_cruz_patrao.jpeg",
        "texto": None,
    },
    {
        "tipo": "cutscene",
        "imagem": "src/imagens/onibus_cruz_patrao.jpeg",
        "texto": "Cheguei na Cruz do Patrão. Será que ela está aqui?",
    },
]


cenarios = {
    "casa": {
        "imagem": "src/imagens/casa.png",
        "spawn": (850, 640),
        "paredes": paredes_casa,
        "sobreposicao": sobreposicao_casa,
        "coletaveis": coletaveis_casa,
        "interacoes": interacoes,

        "saidas": [
            {
                "area": retangulo(438, 810, 543, 896),
                "destino": "rua",
                "requisitos": [
                    "chave_vovo",
                    "cartao_vem",
                ],
                "requisitos_moedas": 50,
                "spawn": (290, 760),
            },
            {
                "area": retangulo(680, 430, 790, 520),
                "destino": "quarto_avo",
                "requisitos": ["chave_vovo"],
                "mensagem_requisitos": "Preciso da chave da vovó para entrar no quarto.",
            },
        ],
    },

    "quarto_avo": {
        "imagem": "src/imagens/quarto_avo.jpeg",
        "spawn": (460, 750),
        "paredes": paredes_quarto_avo,
        "sobreposicao": [],
        "coletaveis": coletaveis_quarto_avo,
        "interacoes": [],

        "saidas": [
            {
                "area": retangulo(438, 740, 543, 790),
                "destino": "casa",
                "requisitos": [],
                "spawn": (705, 506),
            },
        ],
    },

    "rua": {
        "imagem": "src/imagens/rua_casa.jpeg",
        "spawn": (400, 780),
        "paredes": paredes_rua,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": interacoes_rua,

        "saidas": [
            {
                "area": retangulo(240, 760, 360, 840),
                "destino": "casa",
                "requisitos": [],
                "spawn": (460, 850),
            },
        ],
    },

    "mercado_sao_jose": {
        "imagem": "src/imagens/Mercado São José Dentro.jpg",
        "preservar_proporcao": True,
        "escala_personagem": 0.75,
        "escala_colisao_personagem": 0.7,
        "mascara_colisao": "src/imagens/mascara_mercado.png",
        "spawn": (977, 405),
        "paredes": paredes_limites_destinos,
        "sobreposicao": [],
        "coletaveis": [
            Coletavel(
                item_id="queijo_manteiga",
                nome="Queijo de manteiga",
                imagem="src/sprites/coletaveis/queijo_manteiga.png",
                posicao=(300, 300),
                tamanho=(64, 64),
                rotacao=0,
                area_interacao=retangulo(260, 260, 340, 340),
                coletavel_no_chao=True,
            ),
        ],
        "npcs": npcs_mercado,
        "interacoes": [],
        "saidas": [],
        "cutscene_chegada": cutscene_onibus_mercado,
    },

    "cruz_patrao": {
        "imagem": "src/imagens/Praça Costeira com Monumento e Barcos.png",
        "spawn": (600, 760),
        "paredes": paredes_cruz_patrao,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],
        "saidas": [],
        "cutscene_chegada": cutscene_onibus_cruz_patrao,
    },

    "jardim_botanico": {
        "imagem": "src/imagens/Jardim Botânico Dia.jpeg",
        "spawn": (900, 690),
        "paredes": paredes_limites_jardim,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],
        "saidas": [],
    },
}