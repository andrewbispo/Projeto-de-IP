import pygame
from classes.coletavel import Coletavel


def retangulo(x1, y1, x2, y2):
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)

paredes_casa = [
    retangulo(69, 157, 170, 415),      
    retangulo(42, 44, 598, 386),         
    retangulo(42, 45, 60, 855),          
    retangulo(42, 839, 438, 895),        
    retangulo(543, 841, 1160, 895),      
    retangulo(599, 43, 619, 714),        
    retangulo(602, 228, 1141, 506),      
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
    (retangulo(423, 570, 594, 730), 728),    #mesa
    (retangulo(480, 510, 538, 574), 611),    #cadeira, cima
    (retangulo(363, 583, 425, 707), 703),    #cadeira, esquerda
    (retangulo(55, 439, 154, 841), 840),     #bancada da esquerda
    (retangulo(797, 727, 1068, 836), 838),   #sofá
    (retangulo(705, 700, 795, 830), 829),    #vaso esquerda
    (retangulo(1076, 697, 1140, 832), 827),  #vaso direita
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
        "cutscene": None,
        "texto_repetido": "Esta planta parece bem cuidada. Acho que não há mais nada de interessante aqui.",
        "passos": [
            {
                "tipo": "dialogo",
                "texto": "Esta planta parece bem cuidada.",
            },
            {
                "tipo": "cutscene",
                "texto": "Primeira fala do personagem.",
            },
            {
                "tipo": "cutscene",
                "texto": "Segunda fala, se houver.",
            },
            {
                "tipo": "recompensa",
                "texto": "1x Chave do quarto da vovó adicionada ao inventário.",
            },
        ],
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
    }

}
