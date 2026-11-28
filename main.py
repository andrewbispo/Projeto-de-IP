import pygame
from player import Player

#FUNÇÃO FÓRMULA PARA CALCULAR AUTOMATICAMENTE TAMANHO DE OBJETOS
def retangulo(x1, y1, x2, y2):
    return pygame.Rect(x1, y1, x2 - x1, y2 - y1)

largura = 1200
altura = 896

# CENAS E SEUS CAMINHOS 
tela_inicial = pygame.image.load("src/imagens/Tela_inicial.jpg")
tela_inicial = pygame.transform.scale(tela_inicial, (largura, altura))
casa = pygame.image.load("src/imagens/casa.jpg")
casa = pygame.transform.scale(casa, (largura, altura))

#COLISÕES E AFINS
jogador = Player(850, 640)
paredes = [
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
        if evento.type == pygame.QUIT: #CASO O EVENTO SEJA SAIR
            game_ativo = False
        if evento.type == pygame.MOUSEBUTTONDOWN: #CASO HAJA CLIQUE DO MOUSE
            if cena == "inicio":
                if botao_jogar.collidepoint(evento.pos):
                    cena = "casa"
                elif botao_sair.collidepoint(evento.pos):
                    game_ativo = False
                elif botao_creditos.collidepoint(evento.pos):
                    cena = "creditos"
            elif cena == "casa":
                print(evento.pos)
    

    if cena == "inicio":
        janela.blit(tela_inicial, (0, 0))
    elif cena == "casa":
        janela.blit(casa, (0, 0))
        teclas = pygame.key.get_pressed()
        jogador.move(teclas, paredes)
        jogador.update()
        janela.blit(casa, (0, 0))
        jogador.draw(janela)

        #DESENHAR AS PAREDES PARA VISUALIZAÇÃO APENAS, DEVE SER REMVOIDO DEPOIS VIU
        for parede in paredes:
            pygame.draw.rect(janela, (255, 0, 0), parede, 2)




    pygame.display.flip()
    relogio.tick(60)