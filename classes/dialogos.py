import pygame
from settings import WIDTH, HEIGHT


class SistemaDialogos:
    def __init__(self, personagens):
        self.personagens = personagens
        self.CAMINHO_FONTE = "src/fontes/PressStart2P-Regular.ttf"
        self.CAMINHO_FONTE_RESERVA = "src/fontes/PixelifySans.ttf"

        self.PERSONAGEM_PADRAO = "protagonista"

        self.VELOCIDADE_ANIMACAO_DIALOGO = 0.15

        # 1.0 = tamanho original; menor = caixa menor
        self.ESCALA = 0.75
        e = self.ESCALA

        self.LARGURA_CAIXA = round(1100 * e)
        self.LAYOUT_CAIXA = {
            "retrato_pos": (round(50 * e), round(100 * e)),
            "retrato_tamanho": (round(200 * e), round(200 * e)),
            "nome_centro": (round(402 * e), round(69 * e)),
            "texto_x": round(290 * e),
            "texto_y": round(112 * e),
            "margem_direita": round(65 * e),
            "margem_inferior": round(92 * e),
            "altura_linha": round(28 * e),
            "centralizar_texto": True,
            "cor_nome": (251, 228, 192),
            "cor_texto": (60, 35, 25),
            "dica": "PRESSIONE ENTER",
            "dica_pos": (round(1010 * e), round(246 * e)),
            "cor_dica": (125, 69, 52),
        }
        self.imagens_opcionais = {}
        self.caixa_dialogo = pygame.image.load(
            "src/imagens/caixa_dialogo.png"
        ).convert_alpha()
        # Caixa de diálogo
        self.caixa_dialogo = self.escalar_para_largura(
            self.caixa_dialogo, self.LARGURA_CAIXA
        )
        self.LARGURA_TEXTO_CAIXA = (
            self.caixa_dialogo.get_width()
            - self.LAYOUT_CAIXA["texto_x"]
            - self.LAYOUT_CAIXA["margem_direita"]
        )

        self.LINHAS_TEXTO_CAIXA = max(
            1,
            (
                self.caixa_dialogo.get_height()
                - self.LAYOUT_CAIXA["margem_inferior"]
                - self.LAYOUT_CAIXA["texto_y"]
            ) // self.LAYOUT_CAIXA["altura_linha"],
        )
        self.fonte_item = self.carregar_fonte(
            self.CAMINHO_FONTE, round(16 * e), round(26 * e)
        )
        self.fonte_item.bold = False
        self.fonte_item.italic = False

        self.fonte_nome = self.carregar_fonte(
            self.CAMINHO_FONTE, round(16 * e), round(26 * e)
        )
        self.fonte_nome.bold = False
        self.fonte_nome.italic = False

        self.fonte_nome_meia_noite = self.carregar_fonte(
            self.CAMINHO_FONTE,
            round(10 * e),
            round(18 * e),
        )
        self.fonte_nome_meia_noite.bold = False
        self.fonte_nome_meia_noite.italic = False

        # a dica fica em 8 para continuar legível
        self.fonte_dica = self.carregar_fonte(
            self.CAMINHO_FONTE, 8, 14
        )
        self.fonte_dica.bold = False
        self.fonte_dica.italic = False
        self.progresso_dialogo = 0.0
        self.ultima_fala = None

    def carregar_imagem_opcional(self, caminho):

        if not caminho:
            return None

        if caminho not in self.imagens_opcionais:
            try:
                self.imagens_opcionais[caminho] = (
                    pygame.image.load(caminho).convert_alpha()
                )
            except (pygame.error, OSError):
                self.imagens_opcionais[caminho] = None

        return self.imagens_opcionais[caminho]

    def escalar_para_largura(self, imagem, largura):

        altura = round(
            imagem.get_height() * largura / imagem.get_width()
        )

        return pygame.transform.smoothscale(
            imagem, (largura, altura)
        )

    def carregar_fonte(self, caminho, tamanho, tamanho_reserva):

        for arquivo, tam in (
            (caminho, tamanho),
            (self.CAMINHO_FONTE_RESERVA, tamanho_reserva),
        ):
            try:
                return pygame.font.Font(arquivo, tam)
            except (pygame.error, OSError):
                continue

        return pygame.font.Font(None, tamanho_reserva)

    def paginar_dialogo(self, texto):

        largura_maxima = self.LARGURA_TEXTO_CAIXA
        max_linhas = self.LINHAS_TEXTO_CAIXA
        linhas = []

        for paragrafo in texto.splitlines():

            if not paragrafo:
                linhas.append("")
                continue

            linha_atual = ""

            for palavra in paragrafo.split():

                candidata = (
                    f"{linha_atual} {palavra}".strip()
                )

                if (
                    linha_atual
                    and self.fonte_item.size(candidata)[0]
                    > largura_maxima
                ):
                    linhas.append(linha_atual)
                    linha_atual = palavra
                else:
                    linha_atual = candidata

            if linha_atual:
                linhas.append(linha_atual)

        return [
            "\n".join(
                linhas[inicio:inicio + max_linhas]
            )
            for inicio in range(
                0, len(linhas), max_linhas
            )
        ]

    def normalizar_fala(self, fala):

        if isinstance(fala, str):
            fala = {"texto": fala}

        chave = fala.get(
            "personagem",
            self.PERSONAGEM_PADRAO,
        )

        cadastro = self.personagens.get(chave, {})

        return {
            "chave": chave,
            "texto": fala.get("texto") or "",
            "nome": (
                fala["nome"]
                if "nome" in fala
                else cadastro.get("nome")
            ),
            "retrato": (
                fala["retrato"]
                if "retrato" in fala
                else cadastro.get("retrato")
            ),
        }

    def quebrar_texto(self, texto, fonte, largura_max):

        linhas = []

        for paragrafo in texto.split("\n"):

            atual = ""

            for palavra in paragrafo.split(" "):

                tentativa = (
                    palavra
                    if not atual
                    else atual + " " + palavra
                )

                if (
                    not atual
                    or fonte.size(tentativa)[0]
                    <= largura_max
                ):
                    atual = tentativa
                else:
                    linhas.append(atual)
                    atual = palavra

            linhas.append(atual)

        return linhas

    def desenhar_dialogo(self, tela, aberto, fala_bruta, popup_item_id=None):


        if popup_item_id is not None:

            self.progresso_dialogo = max(
                0.0,
                self.progresso_dialogo
                - self.VELOCIDADE_ANIMACAO_DIALOGO,
            )

            return

        if aberto and fala_bruta:

            self.ultima_fala = self.normalizar_fala(
                fala_bruta
            )

            self.progresso_dialogo = min(
                1.0,
                self.progresso_dialogo
                + self.VELOCIDADE_ANIMACAO_DIALOGO,
            )

        else:

            self.progresso_dialogo = max(
                0.0,
                self.progresso_dialogo
                - self.VELOCIDADE_ANIMACAO_DIALOGO,
            )

        if (
            self.progresso_dialogo <= 0
            or self.ultima_fala is None
        ):
            return

        fala = self.ultima_fala
        layout = self.LAYOUT_CAIXA
        sem_retrato = fala["retrato"] is None

        superficie = self.caixa_dialogo.copy()
        largura, altura = superficie.get_size()

        retrato = None
        if not sem_retrato:
            retrato = self.carregar_imagem_opcional(
                fala["retrato"]
            )

        if retrato is not None:

            area_w, area_h = layout["retrato_tamanho"]

            escala = min(
                area_w / retrato.get_width(),
                area_h / retrato.get_height(),
            )

            retrato = pygame.transform.smoothscale(
                retrato,
                (
                    max(
                        1,
                        int(retrato.get_width() * escala),
                    ),
                    max(
                        1,
                        int(retrato.get_height() * escala),
                    ),
                ),
            )

            pos_x, pos_y = layout["retrato_pos"]

            superficie.blit(
                retrato,
                retrato.get_rect(
                    center=(
                        pos_x + area_w // 2,
                        pos_y + area_h // 2,
                    )
                ),
            )

        if fala["nome"]:

            fonte_nome = (
                self.fonte_nome_meia_noite
                if fala["chave"] == "homem_meia_noite"
                else self.fonte_nome
            )
            nome = fonte_nome.render(
                fala["nome"],
                False,
                layout["cor_nome"],
            )

            nome_posicao = layout["nome_centro"]
            if sem_retrato:
                nome_posicao = (
                    superficie.get_width() // 2,
                    layout["nome_centro"][1],
                )

            superficie.blit(
                nome,
                nome.get_rect(
                    center=nome_posicao
                ),
            )

        y_texto = layout["texto_y"]
        texto_x = layout["texto_x"]
        largura_texto = self.LARGURA_TEXTO_CAIXA

        if sem_retrato:
            texto_x = round(self.LARGURA_CAIXA * 0.08)
            largura_texto = round(
                self.LARGURA_CAIXA * 0.84
            )

        for linha in self.quebrar_texto(
            fala["texto"],
            self.fonte_item,
            largura_texto,
        )[:self.LINHAS_TEXTO_CAIXA]:

            imagem_linha = self.fonte_item.render(
                linha,
                False,
                layout["cor_texto"],
            )

            x_linha = texto_x

            if layout["centralizar_texto"]:

                x_linha += (
                    largura_texto
                    - imagem_linha.get_width()
                ) // 2

            superficie.blit(
                imagem_linha,
                (x_linha, y_texto),
            )

            y_texto += layout["altura_linha"]

        if layout["dica"]:

            dica = self.fonte_dica.render(
                layout["dica"],
                False,
                layout["cor_dica"],
            )

            superficie.blit(
                dica,
                dica.get_rect(
                    midright=layout["dica_pos"]
                ),
            )

        caixa_rect = superficie.get_rect(
            midbottom=(WIDTH // 2, HEIGHT - 20)
        )

        if self.progresso_dialogo < 1.0:

            reduzida = pygame.transform.smoothscale(
                superficie,
                (
                    largura,
                    max(
                        1,
                        int(altura * self.progresso_dialogo),
                    ),
                ),
            )

            reduzida.set_alpha(
                int(255 * self.progresso_dialogo)
            )

            tela.blit(
                reduzida,
                reduzida.get_rect(
                    midbottom=caixa_rect.midbottom
                ),
            )

        else:

            tela.blit(
                superficie,
                caixa_rect,
            )