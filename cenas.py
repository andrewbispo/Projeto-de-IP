from pathlib import Path

import pygame

from classes.coletavel import Coletavel
from settings import HEIGHT, WIDTH


class Morador:
    DIRECOES = ("south", "south-east", "south-west")

    def __init__(
        self,
        identificador,
        nome,
        pasta_sprites,
        posicao,
        area_interacao,
        texto,
        acao=None,
        escala=1.7,
        intervalo_ms=1800,
        sequencia_direcoes=None,
        fase=0,
        passos=None,
        visivel=True,
    ):
        self.identificador = identificador
        self.nome = nome
        self.pasta_sprites = pasta_sprites
        self.posicao = pygame.Vector2(posicao)
        self.area_interacao = area_interacao
        self.texto = texto
        self.acao = acao
        self.passos = passos or []
        self.visivel = visivel
        self.conversou = False
        self.escala = escala
        self.intervalo_ms = intervalo_ms
        self.sequencia_direcoes = sequencia_direcoes or (
            "south",
            "south",
            "south",
            "south-east",
            "south",
            "south-west",
        )
        if any(
            direcao not in self.DIRECOES
            for direcao in self.sequencia_direcoes
        ):
            raise ValueError(
                "A sequência do Morador contém uma direção inválida."
            )
        self.direcao = "south"
        self.indice_direcao = fase % len(
            self.sequencia_direcoes
        )
        self.direcao = self.sequencia_direcoes[
            self.indice_direcao
        ]
        self.proxima_mudanca = (
            pygame.time.get_ticks() + intervalo_ms
        )
        self.sprites = None
        self.area_colisao = pygame.Rect(
            round(posicao[0] - 28),
            round(posicao[1] - 34),
            56,
            34,
        )

    def carregar_sprites(self):
        sprites = {}

        for direcao in self.DIRECOES:
            caminho = Path(self.pasta_sprites) / f"{direcao}.png"
            imagem = pygame.image.load(str(caminho)).convert_alpha()
            largura = max(1, round(imagem.get_width() * self.escala))
            altura = max(1, round(imagem.get_height() * self.escala))
            sprites[direcao] = pygame.transform.scale(
                imagem,
                (largura, altura),
            )

        self.sprites = sprites

    def update(self):
        agora = pygame.time.get_ticks()
        if agora < self.proxima_mudanca:
            return

        self.indice_direcao = (
            self.indice_direcao + 1
        ) % len(self.sequencia_direcoes)
        self.direcao = self.sequencia_direcoes[
            self.indice_direcao
        ]
        self.proxima_mudanca = agora + self.intervalo_ms

    def esta_ao_alcance(self, jogador):
        return jogador.rect.colliderect(self.area_interacao)

    def interagir(self, jogador):
        if not self.esta_ao_alcance(jogador):
            return None
        return self.texto

    def draw(self, tela):
        if self.sprites is None:
            raise RuntimeError(
                f"Sprites do Morador {self.nome} não foram carregadas."
            )

        sprite = self.sprites[self.direcao]
        retangulo = sprite.get_rect(
            midbottom=(
                round(self.posicao.x),
                round(self.posicao.y),
            )
        )
        tela.blit(sprite, retangulo)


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


moradores_mercado = [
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


paredes_limites_destinos = [
    retangulo(0, 0, WIDTH, 16),
    retangulo(0, 0, 16, HEIGHT),
    retangulo(WIDTH - 16, 0, WIDTH, HEIGHT),
    retangulo(0, HEIGHT - 16, WIDTH, HEIGHT),
]


paredes_limites_jardim = [
    *paredes_limites_destinos,
    retangulo(0, 0, WIDTH, 505),
    retangulo(0, HEIGHT - 110, WIDTH, HEIGHT),
    retangulo(0, 505, 330, 620),
    retangulo(330, 505, 500, 600),
    retangulo(940, 505, WIDTH, 700),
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


IMAGEM_JARDIM_DIA = "src/imagens/jardim imagem nova de dia.jpeg"
IMAGEM_JARDIM_NOITE = "src/imagens/jardim botânico noite.jpeg"


dialogo_avo_jardim = [
    {"tipo": "petalas", "ligadas": True},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Vó! Procurei a senhora o dia todo. Eu tava com medo."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Menina... tu atravessou a cidade sozinha atrás de mim?"}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "A senhora não voltava. Achei que tinha acontecido alguma coisa."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Desculpa. Hoje é aniversário da tua mãe, e eu não consegui te falar."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Eu lembrei, vó. Só não sabia se podia falar dela."}},
    {"tipo": "abraco", "morador": "avo_jardim"},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Pode. Sempre. Vem cá, me dá um abraço."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Plantei esse ipê quando ela nasceu. Todo ano venho contar pra ele como a gente tá."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "E o que a senhora contou esse ano?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Que eu tava com medo de não dar conta de te criar."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "A senhora dá conta. Só não precisa fazer isso sozinha. Eu tô aqui."}},
    {"tipo": "anoitecer", "cena": "jardim_botanico"},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Olha as luzes acendendo. Foi no Recife que eu aprendi a recomeçar."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Chove, alaga, o calor aperta... e no outro dia tá todo mundo na rua de novo."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "No Mercado de São José eu comprava fruta com tua mãe. Na Cruz do Patrão ela morria de medo e fingia que não."}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Essa cidade guarda um pedaço dela em cada canto."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Me leva em todos?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Levo. Um por um. Mas agora vamos pra casa."}},
    {"tipo": "petalas", "ligadas": False},
    {"tipo": "sumir_morador", "morador": "avo_jardim"},
    {"tipo": "voltar_casa", "morador": "avo_casa"},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Café passado, cuscuz no prato. Senta aqui pertinho de mim."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Vó, como era a risada dela?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Alta. Ela começava a rir antes do fim da piada. Igualzinho a tu."}},
    {"tipo": "dialogo", "texto": {"personagem": "protagonista", "texto": "Ano que vem a gente vai no ipê juntas?"}},
    {"tipo": "dialogo", "texto": {"personagem": "avo", "texto": "Juntas. E dessa vez é tu quem conta pra ele como a gente tá."}},
    {"tipo": "creditos"},
]


moradores_casa = [
    Morador(
        identificador="avo_casa",
        nome="Vovó",
        pasta_sprites="src/sprites/npc avó",
        posicao=(760, 660),
        area_interacao=retangulo(660, 590, 870, 750),
        texto="Fica mais um pouquinho comigo, meu xodó.",
        escala=2.2,
        visivel=False,
    ),
]


moradores_jardim = [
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


cenarios = {
    "casa": {
        "imagem": "src/imagens/casa.png",
        "spawn": (850, 640),
        "paredes": paredes_casa,
        "sobreposicao": sobreposicao_casa,
        "coletaveis": coletaveis_casa,
        "moradores": moradores_casa,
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
        "moradores": moradores_mercado,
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
        "imagem": IMAGEM_JARDIM_DIA,
        "imagem_noite": IMAGEM_JARDIM_NOITE,
        "preservar_proporcao": True,
        "spawn": (560, 700),
        "paredes": paredes_limites_jardim,
        "sobreposicao": [],
        "coletaveis": [],
        "moradores": moradores_jardim,
        "interacoes": [],
        "saidas": [],
    },
}