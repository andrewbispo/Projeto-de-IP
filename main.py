import pygame
from player import Player
from cenas import cenarios
from settings import WIDTH, HEIGHT
from gameplay import (
    NOMES_ITENS,
    executar_interacao,
    interacao_mais_proxima,
)
from world_objects import draw_world_objects

# CENAS E SEUS CAMINHOS 
def posicionar_jogador(jogador, nome_cena, retorno=False):
    info = cenarios[nome_cena]
    spawn = info.get("retorno_spawn", info["spawn"]) if retorno else info["spawn"]
    spawn_x, spawn_y = spawn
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

#AQUI SAO OS ARQUIVOS TRANSPARENTES QUE SÃO USADOS AO LONGO DO JOGO
caixa_dialogo = pygame.image.load(
    "src/imagens/caixa_dialogo.png"
).convert_alpha()

painel_inventario = pygame.image.load(
    "src/imagens/inventario_layout.png"
).convert_alpha()
# -------------------------------------------------------------------------

pygame.display.set_caption("Pelas Ruas Que Andei") #NOME QUE APARECE NA JANELA DO JOGO
cena = "inicio"
interface = {
    "inventario_aberto": False,
    "dialogo_aberto": False,
    "texto_dialogo": "",
}
progresso = {
    "quarto_aberto": False,
    "lista_lida": False,
    "compras_feitas": False,
    "missao_concluida": False,
}
fonte_titulo = pygame.font.Font(None, 44)
fonte_item = pygame.font.Font(None, 30)

def desenhar_dialogo(texto):
    caixa_rect = caixa_dialogo.get_rect(
        midbottom=(WIDTH // 2, HEIGHT - 20)
    )
    janela.blit(caixa_dialogo, caixa_rect)

    max_largura = caixa_rect.width - 76
    linhas = []
    linha_atual = ""
    for palavra in texto.split():
        tentativa = f"{linha_atual} {palavra}".strip()
        if fonte_item.size(tentativa)[0] > max_largura and linha_atual:
            linhas.append(linha_atual)
            linha_atual = palavra
        else:
            linha_atual = tentativa
    if linha_atual:
        linhas.append(linha_atual)

    for indice, linha in enumerate(linhas):
        texto_renderizado = fonte_item.render(linha, True, (35, 35, 35))
        janela.blit(
            texto_renderizado,
            (caixa_rect.x + 38, caixa_rect.y + 48 + indice * 32),
        )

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
                    interface["dialogo_aberto"] = True
                    interface["texto_dialogo"] = (
                        "Acordei no sofá da sala. A vó já saiu; preciso descobrir "
                        "o que ela deixou para mim."
                    )
                elif botao_sair.collidepoint(evento.pos):
                    game_ativo = False
                elif botao_creditos.collidepoint(evento.pos):
                    cena = "creditos"
        if evento.type == pygame.KEYDOWN:  #TECLAS DO TECLADO
            if evento.key == pygame.K_TAB and cena in cenarios:
                interface["inventario_aberto"] = not interface["inventario_aberto"]
                if interface["inventario_aberto"]:
                    interface["dialogo_aberto"] = False
            elif (
                evento.key == pygame.K_e
                and cena in cenarios
                and not interface["inventario_aberto"]
            ):
                if interface["dialogo_aberto"]:
                    interface["dialogo_aberto"] = False
                else:
                    info = cenarios[cena]
                    interacao = interacao_mais_proxima(
                        jogador, info.get("interacoes", [])
                    )
                    if interacao:
                        destino, mensagem = executar_interacao(
                            jogador, interacao, progresso
                        )
                        if destino:
                            cena = destino
                            posicionar_jogador(
                                jogador,
                                cena,
                                retorno=(cena == "casa"),
                            )
                        interface["dialogo_aberto"] = True
                        interface["texto_dialogo"] = mensagem


    if cena == "inicio":
        janela.blit(tela_inicial, (0, 0))
    elif cena in cenarios:
        info = cenarios[cena]
        teclas = pygame.key.get_pressed()
        if not interface["inventario_aberto"] and not interface["dialogo_aberto"]:
            paredes = info["paredes"]
            if "bloqueio_quarto" in info and not progresso["quarto_aberto"]:
                paredes = paredes + [info["bloqueio_quarto"]]
            jogador.move(teclas, paredes)
        else:
            jogador.estado = "parado"
        jogador.update()
        janela.blit(fundos[cena], (0, 0))
        draw_world_objects(
            janela,
            info.get("interacoes", []),
            jogador,
            progresso,
        )
        jogador.draw(janela)
        for area, base in info.get("sobreposicao", []):
            if jogador.rect.bottom < base:
                janela.blit(fundos[cena], area.topleft, area)
        draw_world_objects(
            janela,
            info.get("interacoes", []),
            jogador,
            progresso,
            foreground=True,
        )

        if not interface["inventario_aberto"] and not interface["dialogo_aberto"]:
            interacao = interacao_mais_proxima(
                jogador, info.get("interacoes", [])
            )
            if interacao:
                dica = fonte_item.render(
                    f"E - {interacao['prompt']}", True, (255, 255, 255)
                )
                fundo_dica = dica.get_rect(topleft=(20, 20)).inflate(16, 10)
                pygame.draw.rect(janela, (35, 35, 35), fundo_dica, border_radius=6)
                janela.blit(dica, (20, 20))



    if interface["inventario_aberto"]:
        painel_x = (WIDTH - painel_inventario.get_width())//2
        painel_y = (HEIGHT - painel_inventario.get_height()) // 2
        janela.blit(painel_inventario, (painel_x, painel_y))

        for indice, item_id in enumerate(sorted(jogador.inventario)):
            nome = NOMES_ITENS[item_id]
            texto = fonte_item.render(nome, True, (255, 255, 255))
            janela.blit(
                texto,
                (painel_x + 24, painel_y + 90 + indice * 38),
            )

    if interface["dialogo_aberto"]:
        desenhar_dialogo(interface["texto_dialogo"])

    pygame.display.flip()
    relogio.tick(60)