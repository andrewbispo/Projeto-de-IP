
import pygame
import sys
from pathlib import Path 

# importar player
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from player import Player

from fantasmas import Fantasma

pygame.init()

WIDTH = 1200
HEIGHT = 896

janela = pygame.display.set_mode((900, 672))
tela = pygame.Surface((WIDTH, HEIGHT))
pygame.display.set_caption('Cruz do Patrão')


# cenario noite
cenario = pygame.image.load('cruz_do_patrao/imagens/Cruz_noite.png')
cenario = pygame.transform.scale(cenario, (WIDTH, HEIGHT))


#cenario dia
cenario_dia = pygame.image.load('cruz_do_patrao/imagens/Cruz_dia.png')
cenario_dia = pygame.transform.scale(cenario_dia, (WIDTH, HEIGHT))


# imagem separada do monumento para ficar na frente do jogador
monumento = pygame.image.load(
    "cruz_do_patrao/imagens/Monumento_Cruz.png"
).convert_alpha()

monumento = pygame.transform.scale(monumento, (WIDTH, HEIGHT))
pos_monumento = (0, 0)


#imagem separada do monumento de dia para ficar na frente do jogador
monumento_dia = pygame.image.load(
    "cruz_do_patrao/imagens/Monumento_Cruz_dia.png"
).convert_alpha()

monumento_dia = pygame.transform.scale(monumento_dia, (720, 550))
pos_monumento_dia = (240, 50)


#posicao inicial e vidas
jogador = Player(570, 780)
jogador.lives = 3

fantasmas = [
    Fantasma(230, 430, "branco"), # branco 1
    Fantasma(250, 720, "branco"), # branco 2
    Fantasma(400, 250, "branco"), # branco 3

    Fantasma(750, 380, "roxo"), # roxo 1
    Fantasma(800, 720, "roxo"), # roxo 2
    Fantasma(1050, 400, "roxo"), # roxo 3


    Fantasma(900, 720, "azul"), # azul 1
    Fantasma(100, 800, "azul"), # azul 2
    Fantasma(220, 500, "azul"),  # azul 3

    Fantasma(900, 430, "rosa"), # rosa 1
    Fantasma(600, 350, "rosa"), # rosa 2
    Fantasma(950, 780, "rosa")  # rosa 3
]

paredes = [
    # tela
    pygame.Rect(0, 0, WIDTH, 10),
    pygame.Rect(0, HEIGHT - 10, WIDTH, 10),
    pygame.Rect(0, 0, 10, HEIGHT),
    pygame.Rect(WIDTH - 10, 0, 10, HEIGHT),

    # mar 
    pygame.Rect(0, 0, WIDTH, 230),

    # cruz do patrao
    pygame.Rect(470, 420, 260, 160),

    # grades horizontais superiores
    pygame.Rect(180, 325, 245, 25),
    pygame.Rect(725, 325, 240, 25),

    # grades horizontais inferiores
    pygame.Rect(125, 655, 415, 30),
    pygame.Rect(725, 655, 295, 30),

    # grades verticais esquerdas
    pygame.Rect(140, 330, 25, 125),
    pygame.Rect(140, 530, 25, 125),

    # grades verticais direitas
    pygame.Rect(980, 330, 25, 125),
    pygame.Rect(980, 530, 25, 125),

    # arbustos internos
    pygame.Rect(310, 445, 40, 145),
    pygame.Rect(850, 445, 40, 145)

]

clock = pygame.time.Clock()

duracao_noite = 60
tempo_inicial = pygame.time.get_ticks()
fonte = pygame.font.Font(None, 40)

vitoria = False
rodando = True

fonte_vitoria = pygame.font.Font(None, 85)

# area de saida
saida = pygame.Rect(540, 830, 120, 50)

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    #calculo do tempo
    tempo_decorrido = (pygame.time.get_ticks() - tempo_inicial) // 1000
    tempo_restante = max(0, duracao_noite - tempo_decorrido)


    # remove os fantasmas ao amanhecer
    if tempo_restante == 0 and jogador.lives > 0:
        fantasmas.clear()
        vitoria = True


    # botoes do teclado
    keys = pygame.key.get_pressed()

    jogador.move(keys, paredes)
    jogador.update()


    # vê se o jogador chegou a saida 
    if vitoria and jogador.rect.colliderect(saida):
        print("Fase concluída!")
        rodando = False

    for fantasma in fantasmas:
        fantasma.move(paredes)

        # vê se o jogador bateu no fantasma
        if jogador.rect.colliderect(fantasma.rect):
            jogador.take_damage()


    # vê se o jogador ainda tem vidas
    if jogador.lives <= 0:
        print("Game Over!")
        rodando = False


    # amanhece o cenario
    if tempo_restante == 0: 
        tela.blit(cenario_dia, (0, 0))
        monumento = monumento_dia
        pos_monumento = pos_monumento_dia
    else:
        tela.blit(cenario, (0, 0))


    for fantasma in fantasmas:
        fantasma.draw(tela)


    if jogador.rect.bottom < 510:
        jogador.draw(tela)
        tela.blit(monumento, pos_monumento)
    else:
        tela.blit(monumento, pos_monumento)
        jogador.draw(tela)


    # mostra o tempo que resta para amanhecer
    texto_tempo = fonte.render(
        f"Amanhecer: {tempo_restante}s", True, (255, 255, 255)
    )
    tela.blit(texto_tempo, (WIDTH - texto_tempo.get_width() - 20, 20))


    # mensagem de vitoria
    if vitoria:
        mensagem = fonte_vitoria.render(
            "Você sobreviveu! Siga até a saída.", True, (255, 255, 255)
        )

        tela.blit(mensagem, (WIDTH // 2 - mensagem.get_width() // 2, 700))


    # seta indicando a saida
    if vitoria:
        pontos_seta = [
            (585, 780),
            (615, 780),
            (615, 820),
            (635, 820),
            (600, 855),
            (565, 820),
            (585, 820)
        ]

        # preenchimento amarelo
        pygame.draw.polygon(tela, (255, 220, 0), pontos_seta)

        # contorno preto
        pygame.draw.polygon(tela, (0, 0, 0), pontos_seta, 3)


    # escala da tela
    janela.blit(pygame.transform.scale(tela, (900, 672)), (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()


