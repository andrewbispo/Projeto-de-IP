from settings import HEIGHT, WIDTH
from classes.npc import Morador


IMAGEM_JARDIM_DIA = "src/imagens/jardim imagem nova de dia.jpeg"
IMAGEM_JARDIM_NOITE = "src/imagens/jardim botânico noite.jpeg"


dialogo_avo_jardim = [
    {"tipo": "petalas", "ligadas": True},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Vó! Procurei a senhora o dia todo. Eu tava com medo."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Menina... tu atravessou a cidade sozinha atrás de mim?"}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "A senhora não voltava. Achei que tinha acontecido alguma coisa."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Desculpa. Hoje é aniversário da tua mãe, e eu não consegui te falar."}},
    {"tipo": "abraco", "morador": "avo_jardim"},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Eu não quis te acordar, e eu ia voltar rapidinho de qualquer jeito."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Plantei um ipê aí quando ela nasceu. Todo ano venho contar pra ela como a gente tá."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "E o que a senhora contou esse ano?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Que eu tava com medo de não dar conta de te criar."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "A senhora dá conta. Só não precisa fazer isso sozinha. Eu tô aqui."}},
    {"tipo": "anoitecer", "cena": "jardim_botanico"},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Olha as luzes acendendo."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Foi aqui nessa cidade que eu aprendi a recomeçar com a sua mãe, pequenininha comigo."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Essa cidade guarda um pedaço dela em cada canto. A gente foi em tantos, eu e ela"}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Me leva em todos?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Levo. Um por um, no nosso tempo."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Vó, como era a risada dela?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Igualzinha a tua. Achava graça nas coisas mais bestas. Eu sinto falta da risada dela, minha filha."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Ano que vem a gente vem aqui juntas?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Juntas. E aí é tu quem conta pra ela como a gente vai estar"}},
    {"tipo": "creditos"},
]


def criar_moradores(retangulo):
    return [
        Morador(
            identificador="avo_jardim",
            nome="Vovó",
            pasta_sprites="src/sprites/npc avó",
            posicao=(770, 590),
            area_interacao=retangulo(660, 520, 880, 690),
            texto="",
            escala=2.2,
            passos=dialogo_avo_jardim,
        ),
    ]


# Configurações do Jardim Botânico
def criar_jardim(retangulo, paredes_limites_destinos):

    paredes_limites_jardim = [
        *paredes_limites_destinos,
        retangulo(0, 0, WIDTH, 505),
        retangulo(0, HEIGHT - 110, WIDTH, HEIGHT),
        retangulo(0, 505, 330, 620),
        retangulo(330, 505, 500, 600),
        retangulo(940, 505, WIDTH, 700),
    ]

    return {
        "imagem": IMAGEM_JARDIM_DIA,
        "imagem_noite": IMAGEM_JARDIM_NOITE,
        "preservar_proporcao": True,
        "spawn": (560, 700),
        "paredes": paredes_limites_jardim,
        "sobreposicao": [],
        "coletaveis": [],
        "interacoes": [],
        "moradores": criar_moradores(retangulo),
        "saidas": [],
    }