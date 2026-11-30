NOMES_ITENS = {
    "chave_vovo": "Chave do quarto da vó",
    "cartao_vem": "Cartão VEM",
    "dinheiro": "Dinheiro",
}

ORDEM_COLETAVEIS = ("chave_vovo", "cartao_vem", "dinheiro")


def interacao_mais_proxima(jogador, interacoes, alcance=80):
    centro_x, centro_y = jogador.rect.center
    candidata = None
    menor_distancia = alcance * alcance

    for interacao in interacoes:
        area = interacao["area"]
        ponto_x = max(area.left, min(centro_x, area.right))
        ponto_y = max(area.top, min(centro_y, area.bottom))
        distancia = (centro_x - ponto_x) ** 2 + (centro_y - ponto_y) ** 2

        if distancia <= menor_distancia:
            candidata = interacao
            menor_distancia = distancia

    return candidata


def executar_interacao(jogador, interacao, progresso):
    acao = interacao["acao"]

    if acao == "dialogo":
        return None, interacao["texto"]

    if acao == "coletar":
        item = interacao["item"]

        if item == "cartao_vem" and not progresso["quarto_aberto"]:
            return None, "A porta do quarto da vó ainda está trancada."

        if jogador.possui_item(item):
            return None, f"Você já pegou: {NOMES_ITENS[item]}."

        jogador.adicionar_item(item)
        quantidade = sum(
            jogador.possui_item(coletavel)
            for coletavel in ORDEM_COLETAVEIS
        )
        return None, f"Você encontrou {NOMES_ITENS[item]} ({quantidade}/3)."

    if acao == "abrir_quarto":
        if not jogador.possui_item("chave_vovo"):
            return None, "A porta está trancada. Procure a chave no vaso da sala."

        if progresso["quarto_aberto"]:
            return None, "O quarto da vó está aberto. O bilhete e o cartão estão lá dentro."

        progresso["quarto_aberto"] = True
        return None, "A chave abriu o quarto. Há um bilhete e um cartão VEM lá dentro."

    if acao == "ler_bilhete":
        if not progresso["quarto_aberto"]:
            return None, "A porta do quarto da vó ainda está trancada."

        progresso["lista_lida"] = True
        return None, (
            "O bilhete da vó diz: “Pode fazer as compras no Mercado de São José "
            "enquanto não volto. Compre arroz, feijão e bananas.”"
        )

    if acao == "porta_cozinha":
        requisitos = (
            ("chave_vovo", "a chave do quarto"),
            ("cartao_vem", "o cartão VEM"),
            ("dinheiro", "o dinheiro da cozinha"),
        )
        faltando = [
            nome for item, nome in requisitos
            if not jogador.possui_item(item)
        ]
        if not progresso["lista_lida"]:
            faltando.append("ler o bilhete da vó")
        if faltando:
            return None, "Antes de sair, falta: " + ", ".join(faltando) + "."

        return "rua", "Com tudo em mãos, você sai de casa para procurar o ônibus."

    if acao == "onibus_mercado":
        if not jogador.possui_item("cartao_vem"):
            return None, "Você precisa do cartão VEM para pegar o ônibus."
        if progresso["compras_feitas"]:
            progresso["missao_concluida"] = True
            return "casa", "Você usa o cartão VEM para voltar para casa com as compras."
        if not jogador.possui_item("dinheiro"):
            return None, "Você precisa do dinheiro para fazer as compras."

        return "mercado", "Você usa o cartão VEM e vai ao Mercado de São José."

    if acao == "sair_mercado":
        if not progresso["compras_feitas"]:
            return None, "Faça as compras da lista antes de sair do mercado."

        return "rua", "Você sai do mercado e vai até o ponto de ônibus."

    if acao == "comprar":
        if progresso["compras_feitas"]:
            return None, "As compras da vó já estão prontas."
        if not jogador.possui_item("cartao_vem"):
            return None, "Você precisa do cartão VEM para voltar para casa."
        if not jogador.possui_item("dinheiro"):
            return None, "Você precisa do dinheiro para pagar as compras."

        jogador.inventario.remove("dinheiro")
        progresso["compras_feitas"] = True
        return None, "Você comprou arroz, feijão e bananas da lista da vó."

    raise ValueError(f"Ação de interação desconhecida: {acao}")
