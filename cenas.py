
import pygame
from settings import HEIGHT, WIDTH
from mercado_sao_jose.mercado_sao_jose import criar_mercado
from casa_avo.casa_avo import casa, quarto_avo, rua
from jardim_botanico.jardim_botanico import criar_jardim
from cruz_do_patrao.cruz_do_patrao import criar_cruz


def retangulo(x1, y1, x2, y2):
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)


personagens = {
    "protagonista": {
        "nome": "Você",
        "retrato": "src/imagens/protagonista.png",
    },
    "avo": {
        "nome": "Vovó",
        "retrato": "src/sprites/npc avó/south.png",
    },
    "vendedor": {
        "nome": "Vendedor",
        "retrato": "src/imagens/vendedor.png",
    },
    "homem_meia_noite": {
        "nome": "Homem da Meia-Noite",
        "retrato": "src/sprites/npc homem da meia noite/south.png",
    },
}

descricoes_itens = {
    "chave_vovo": "Abre o quarto da vovó.",
    "cartao_vem": "Agora você pode utilizar o transporte público do Recife!",
    "bilhete_avo": "Clique nele no inventário para reler.",
    "queijo_manteiga": "Recupera 2 vidas",
}


paredes_limites_destinos = [
    retangulo(0, 0, WIDTH, 16),
    retangulo(0, 0, 16, HEIGHT),
    retangulo(WIDTH - 16, 0, WIDTH, HEIGHT),
    retangulo(0, HEIGHT - 16, WIDTH, HEIGHT),
]


cenarios = {
    "casa": casa,
    "quarto_avo": quarto_avo,
    "rua": rua,

    "mercado_sao_jose": criar_mercado(
        retangulo,
        paredes_limites_destinos,
    ),

    "cruz_patrao": criar_cruz(
        retangulo,
        paredes_limites_destinos,
    ),

    "jardim_botanico": criar_jardim(
        retangulo,
        paredes_limites_destinos,
    ),
}
