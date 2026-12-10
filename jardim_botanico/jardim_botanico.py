
from settings import HEIGHT, WIDTH


# Configurações do Jardim Botânico
def criar_jardim(retangulo, paredes_limites_destinos):

    paredes_limites_jardim = [
        *paredes_limites_destinos,
        retangulo(0, 0, WIDTH, 68),
        retangulo(0, HEIGHT - 130, WIDTH, HEIGHT),
    ]

    return {
        "imagem": "src/imagens/Jardim Botânico Dia.jpeg",
        "spawn": (900, 690),
        "paredes": paredes_limites_jardim,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],
        "saidas": [],
    }