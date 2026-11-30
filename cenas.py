import pygame
def retangulo(x1, y1, x2, y2):
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)

paredes_casa = [
    retangulo(69, 157, 170, 415),      
    retangulo(42, 44, 598, 386),         
    retangulo(42, 45, 60, 855),          
    retangulo(42, 839, 438, 895),        
    retangulo(543, 841, 1160, 895),      
    retangulo(599, 43, 619, 714),        
    retangulo(602, 270, 675, 506),
    retangulo(782, 270, 1141, 506),
    retangulo(602, 228, 675, 270),
    retangulo(782, 228, 1141, 270),
    retangulo(620, 43, 1141, 60),
    retangulo(1141, 43, 1157, 229),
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

interacoes_casa = [
    {
        "id": "vaso_esquerdo",
        "area": retangulo(705, 700, 795, 830),
        "acao": "dialogo",
        "texto": "Minha avó ama plantas, elas estão por toda a parte.",
        "prompt": "vaso",
    },
    {
        "id": "vaso_direito",
        "area": retangulo(1076, 697, 1140, 832),
        "acao": "coletar",
        "item": "chave_vovo",
        "prompt": "vaso",
        "visual": {"tipo": "chave", "posicao": (1108, 756)},
    },
    {
        "id": "porta_quarto",
        "area": retangulo(675, 270, 782, 506),
        "acao": "abrir_quarto",
        "prompt": "porta do quarto",
        "visual": {"tipo": "porta_quarto", "posicao": (728, 390)},
    },
    {
        "id": "bilhete_compras",
        "area": retangulo(820, 90, 900, 165),
        "acao": "ler_bilhete",
        "prompt": "bilhete da vó",
        "visual": {
            "tipo": "bilhete",
            "posicao": (860, 126),
            "requer_quarto_aberto": True,
        },
    },
    {
        "id": "cartao_vem",
        "area": retangulo(950, 90, 1030, 165),
        "acao": "coletar",
        "item": "cartao_vem",
        "prompt": "cartão VEM",
        "visual": {
            "tipo": "cartao_vem",
            "posicao": (990, 128),
            "requer_quarto_aberto": True,
        },
    },
    {
        "id": "dinheiro",
        "area": retangulo(430, 550, 490, 615),
        "acao": "coletar",
        "item": "dinheiro",
        "prompt": "dinheiro na mesa",
        "visual": {"tipo": "dinheiro", "posicao": (458, 584)},
    },
    {
        "id": "porta_cozinha",
        "area": retangulo(438, 790, 543, 896),
        "acao": "porta_cozinha",
        "prompt": "porta da cozinha",
        "visual": {"tipo": "porta_saida", "posicao": (490, 842)},
    },
]

paredes_borda = [
    retangulo(0, 0, 1200, 20),
    retangulo(0, 876, 1200, 896),
    retangulo(0, 0, 20, 896),
    retangulo(1180, 0, 1200, 896),
]

cenarios = {
    "casa": {
        "imagem": "src/imagens/casa.jpg",
        "spawn": (850, 640),
        "retorno_spawn": (480, 780),
        "paredes": paredes_casa,
        "bloqueio_quarto": retangulo(675, 270, 782, 506),
        "sobreposicao": sobreposicao_casa,
        "interacoes": interacoes_casa,
    },
    "rua": {
        "imagem": "src/imagens/rua_casa.jpg",
        "spawn": (300, 310),
        "paredes": paredes_borda,
        "sobreposicao": [],
        "interacoes": [
            {
                "id": "ponto_onibus",
                "area": retangulo(350, 240, 520, 360),
                "acao": "onibus_mercado",
                "prompt": "ponto de ônibus",
                "visual": {
                    "tipo": "parada_onibus",
                    "posicao": (430, 280),
                    "with_bus": True,
                },
            },
        ],
    },
    "mercado": {
        "imagem": "src/imagens/Mercado São José Dentro.png",
        "spawn": (580, 780),
        "paredes": paredes_borda,
        "sobreposicao": [],
        "interacoes": [
            {
                "id": "banca_compras",
                "area": retangulo(40, 550, 180, 680),
                "acao": "comprar",
                "prompt": "banca de alimentos",
                "visual": {"tipo": "banca_compras", "posicao": (125, 615)},
            },
            {
                "id": "saida_mercado",
                "area": retangulo(510, 770, 690, 850),
                "acao": "sair_mercado",
                "prompt": "saída do mercado",
                "visual": {"tipo": "saida_mercado", "posicao": (600, 820)},
            },
        ],
    },
}
