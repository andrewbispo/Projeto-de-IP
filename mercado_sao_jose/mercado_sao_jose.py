from classes.coletavel import Coletavel


# Cutscene de chegada ao Mercado de São José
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


# Configurações do cenário do mercado
def criar_mercado(retangulo, paredes_limites_destinos):

    return {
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
        "interacoes": [
            {
                "id": "vendedora_queijo",
                "area": retangulo(430, 770, 555, 840),
                "acao": "loja_queijo",
            },
        ],
        "saidas": [],
        "cutscene_chegada": cutscene_onibus_mercado,
    }