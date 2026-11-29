import pygame
from player import Player
from cenas import cenarios
from settings import WIDTH, HEIGHT

# CENAS E SEUS CAMINHOS 
def posicionar_jogador(jogador, nome_cena):
    spawn_x, spawn_y = cenarios[nome_cena]["spawn"]
    jogador.rect.topleft = (spawn_x, spawn_y)

tela_inicial = pygame.image.load("src/imagens/Tela_inicial.jpg")
tela_inicial = pygame.transform.scale(tela_inicial, (WIDTH, HEIGHT))
fundos = {}
for nome, info in cenarios.items():
    imagem = pygame.image.load(info["imagem"])
    fundos[nome] = pygame.transform.scale(imagem, (WIDTH, HEIGHT))

#COLISÕES E AFINS
jogador = Player(850, 640)

# CONFIGURAÇÕES DA ENGINE
relogio = pygame.time.Clock()
pygame.init()
janela = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pelas Ruas Que Andei")
cena = "inicio"

# BOTÕES DA TELA INICIAL
botao_jogar = pygame.Rect(444, 394, 310, 124)
botao_sair = pygame.Rect(443, 537, 312, 122)
botao_creditos = pygame.Rect(953, 777, 199, 78)

game_ativo = True

while game_ativo:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: #CASO O EVENTO SEJA SAIR
            game_ativo = False
        if evento.type == pygame.MOUSEBUTTONDOWN: #CASO HAJA CLIQUE DO MOUSE
            if cena == "inicio":
                if botao_jogar.collidepoint(evento.pos):
                    cena = "casa"
                    posicionar_jogador(jogador, cena)
                elif botao_sair.collidepoint(evento.pos):
                    game_ativo = False
                elif botao_creditos.collidepoint(evento.pos):
                    cena = "creditos"


    if cena == "inicio":
        janela.blit(tela_inicial, (0, 0))
    elif cena in cenarios:
        info = cenarios[cena]
        teclas = pygame.key.get_pressed()
        jogador.move(teclas, info["paredes"])
        jogador.update()
        janela.blit(fundos[cena], (0, 0))
        jogador.draw(janela)
        for area, base in info["sobreposicao"]:
            if jogador.rect.bottom < base:
                janela.blit(fundos[cena], area.topleft, area)

    pygame.display.flip()
    relogio.tick(60)