
import pygame
from settings import WIDTH, HEIGHT


class SistemaCutscenes:

    def __init__(self, cenarios):

        self.imagens = {}
        self.cutscenes_vistas = set()
        self.passos_ativos = []
        self.imagem_atual = None
        self.repetir_viagem = True

        self.carregar_imagens(cenarios)

    # Carrega as imagens das cutscenes
    def carregar_imagens(self, cenarios):

        for info in cenarios.values():

            passos = list(info.get("cutscene_chegada", []))

            for interacao in info.get("interacoes", []):
                passos.extend(interacao.get("passos", []))

            for item in info["coletaveis"]:
                passos.extend(item.passos)

            for morador in info.get("moradores", []):
                passos.extend(morador.passos)

            for passo in passos:

                caminho = passo.get("imagem")

                if caminho and caminho not in self.imagens:

                    imagem = pygame.image.load(caminho).convert()

                    self.imagens[caminho] = pygame.transform.scale(
                        imagem, (WIDTH, HEIGHT)
                    )

    # Inicia uma sequência de acontecimentos
    def iniciar(self, passos):
        self.passos_ativos = list(passos)

    # Inicia a cutscene de chegada ao cenário
    def iniciar_chegada(self, nome_cena, cenarios):

        chegada = cenarios[nome_cena].get("cutscene_chegada")

        if chegada and (
            self.repetir_viagem
            or nome_cena not in self.cutscenes_vistas
        ):
            self.cutscenes_vistas.add(nome_cena)
            self.iniciar(chegada)
            return True

        return False

    # Avança para o próximo acontecimento
    def proximo_passo(
        self,
        jogador,
        itens_por_id,
        processador=None,
    ):

        if self.passos_ativos:

            if processador is not None:
                (
                    self.passos_ativos,
                    texto,
                    aberto,
                    imagem,
                ) = processador(
                    self.passos_ativos,
                    jogador,
                )
                self.imagem_atual = imagem
                return texto, aberto

            passo = self.passos_ativos.pop(0)

            if passo["tipo"] == "recompensa":

                coletavel = itens_por_id.get(passo["item"])

                if coletavel is None:
                    jogador.adicionar_item(passo["item"])
                else:
                    coletavel.conceder_recompensa(jogador)

                self.imagem_atual = None
                return "", False

            elif passo["tipo"] == "cutscene":

                self.imagem_atual = passo.get("imagem")
                return passo.get("texto") or "", True

            else:

                self.imagem_atual = None
                return passo["texto"], True

        self.imagem_atual = None
        return "", False

    # Encerra a imagem atual
    def fechar_imagem(self):
        self.imagem_atual = None

    # Limpa a sequência ao trocar de cenário
    def limpar(self):
        self.passos_ativos = []
        self.imagem_atual = None

    # Desenha a cutscene na tela
    def desenhar(self, tela):

        if self.imagem_atual is not None:

            tela.blit(
                self.imagens[self.imagem_atual],
                (0, 0)
            )