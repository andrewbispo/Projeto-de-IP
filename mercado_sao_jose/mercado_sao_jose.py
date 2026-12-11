from classes.coletavel import Coletavel
from classes.npc import Morador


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


def criar_moradores(retangulo):
    return [
        Morador(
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
        Morador(
            identificador="homem_meia_noite",
            nome="Homem da Meia Noite",
            pasta_sprites="src/sprites/npc homem da meia noite",
            posicao=(764, 312),
            area_interacao=retangulo(664, 212, 864, 412),
            texto="cuidado com a perna cabeluda!!!!",
            passos=[
                {
                    "tipo": "dialogo",
                    "texto": {
                        "personagem": "homem_meia_noite",
                        "texto": "Ei, eu conheço você. E conheço sua avó também.",
                    },
                },
                {
                    "tipo": "dialogo",
                    "texto": {
                        "personagem": "homem_meia_noite",
                        "texto": "Se você está procurando por ela, talvez ache-a na Cruz do Patrão. Tome cuidado, pois lá você pode se machucar!",
                    },
                },
            ],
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
        Morador(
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
        Morador(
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
        Morador(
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
        Morador(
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
            colisao=False,  # ALTERADO: o gato não bloqueia o jogador
        ),
        Morador(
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
        Morador(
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


# Configurações do cenário do mercado
def criar_mercado(retangulo, paredes_limites_destinos):

    return {
        "imagem": "src/imagens/Mercado_São_José.jpeg",
        "preservar_proporcao": True,
        "escala_personagem": 0.7,
        "escala_colisao_personagem": 0.5,  # ALTERADO (antes 0.65)
        # ALTERADO: máscara nova, só com balcões das barracas e bordas
        "mascara_colisao": "src/imagens/mascara_mercado_nova.png",
        "spawn": (1000, 453),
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
                coletavel_no_chao=False,
            ),
        ],
        "moradores": criar_moradores(retangulo),
        "interacoes": [],
        "saidas": [],
        "cutscene_chegada": cutscene_onibus_mercado,
    }