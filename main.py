import pygame
from player import Player

largura = 1200
altura = 896

# CENAS E SEUS CAMINHOS 
tela_inicial = pygame.image.load("src/imagens/Tela_inicial.jpg")
tela_inicial = pygame.transform.scale(tela_inicial, (largura, altura))
casa = pygame.image.load("src/imagens/casa.jpg")
casa = pygame.transform.scale(casa, (largura, altura))

#COLISÕES E AFINS
jogador = Player(190, 245)
paredes = []

# CONFIGURAÇÕES DA ENGINE
relogio = pygame.time.Clock()
pygame.init()
janela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Pelas Ruas Que Andei")
cena = "inicio"

# BOTÕES DA TELA INICIAL
botao_jogar = pygame.Rect(444, 394, 310, 124)
botao_sair = pygame.Rect(443, 537, 312, 122)
botao_creditos = pygame.Rect(953, 777, 199, 78)

game_ativo = True

while game_ativo:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            game_ativo = False
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if cena == "inicio":
                if botao_jogar.collidepoint(evento.pos):
                    cena = "casa"
                elif botao_sair.collidepoint(evento.pos):
                    game_ativo = False
                elif botao_creditos.collidepoint(evento.pos):
                    cena = "creditos"
    

    if cena == "inicio":
        janela.blit(tela_inicial, (0, 0))
    elif cena == "casa":
        janela.blit(casa, (0, 0))
        teclas = pygame.key.get_pressed()
        jogador.move(teclas, paredes)
        jogador.update()
        janela.blit(casa, (0, 0))
        jogador.draw(janela)




    pygame.display.flip()
    relogio.tick(60)