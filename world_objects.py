from pathlib import Path

import pygame


_COLLECTIBLE_SPRITES = {
    "chave": ("key_A_bronze.png", 3),
    "cartao_vem": ("vem_sprite.png", 2),
    "dinheiro": ("dinheiro.png", 3),
}
_sprite_cache = {}


def _draw_collectible(screen, tipo, position):
    if tipo not in _sprite_cache:
        filename, scale = _COLLECTIBLE_SPRITES[tipo]
        path = Path("src/sprites/coletaveis") / filename
        image = pygame.image.load(str(path))
        size = (image.get_width() * scale, image.get_height() * scale)
        _sprite_cache[tipo] = pygame.transform.scale(image, size)

    sprite = _sprite_cache[tipo]
    screen.blit(sprite, sprite.get_rect(center=position))


def _draw_note(screen, position):
    x, y = position
    paper = pygame.Rect(x - 19, y - 24, 38, 48)
    pygame.draw.rect(screen, (83, 63, 46), paper.move(3, 3))
    pygame.draw.rect(screen, (250, 239, 199), paper)
    pygame.draw.rect(screen, (190, 166, 115), paper, 2)
    for offset in (-11, -4, 3, 10):
        pygame.draw.line(
            screen,
            (115, 129, 128),
            (paper.left + 6, y + offset),
            (paper.right - 6, y + offset),
            2,
        )
    pygame.draw.circle(screen, (186, 69, 58), (x, paper.top + 5), 3)


def _draw_padlock(screen, position):
    x, y = position
    pygame.draw.arc(screen, (84, 61, 38), (x - 8, y - 12, 16, 20), 0, 3.14, 4)
    pygame.draw.rect(screen, (88, 59, 31), (x - 12, y - 2, 24, 20), border_radius=3)
    pygame.draw.rect(screen, (224, 172, 65), (x - 9, y + 1, 18, 14), border_radius=2)
    pygame.draw.circle(screen, (79, 57, 34), (x, y + 7), 2)
    pygame.draw.rect(screen, (79, 57, 34), (x - 1, y + 7, 2, 4))


def _draw_bedroom_door(screen, area, is_open):
    if not is_open:
        _draw_padlock(screen, area.center)
        return

    opening = area.inflate(-8, -8)
    pygame.draw.rect(screen, (31, 25, 30), opening)
    pygame.draw.rect(screen, (118, 79, 48), area, 6)
    pygame.draw.polygon(
        screen,
        (146, 98, 56),
        (
            (opening.left + 2, opening.top + 2),
            (opening.left + 35, opening.top + 18),
            (opening.left + 35, opening.bottom - 18),
            (opening.left + 2, opening.bottom - 2),
        ),
    )
    pygame.draw.circle(
        screen,
        (240, 197, 84),
        (opening.left + 28, opening.centery),
        3,
    )


def _draw_kitchen_door(screen, position):
    x, y = position
    door = pygame.Rect(x - 25, y - 35, 50, 58)
    pygame.draw.rect(screen, (58, 41, 31), door.inflate(8, 8))
    pygame.draw.rect(screen, (133, 82, 47), door)
    pygame.draw.rect(screen, (181, 125, 71), door.inflate(-8, -8), 2)
    pygame.draw.circle(screen, (244, 197, 78), (door.right - 8, y - 5), 3)


def _draw_bus_stop(screen, position, with_bus):
    x, y = position
    pole_x = x - 24
    pygame.draw.rect(screen, (53, 58, 66), (pole_x - 2, y + 16, 5, 55))
    pygame.draw.rect(screen, (44, 58, 88), (pole_x - 18, y - 24, 36, 42), border_radius=3)
    pygame.draw.rect(screen, (106, 181, 211), (pole_x - 14, y - 20, 28, 34), border_radius=2)
    pygame.draw.rect(screen, (36, 73, 99), (pole_x - 8, y - 12, 16, 9))
    pygame.draw.rect(screen, (255, 255, 255), (pole_x - 6, y + 1, 12, 3))

    if with_bus:
        bus = pygame.Rect(x + 7, y + 13, 70, 38)
        pygame.draw.rect(screen, (50, 62, 79), bus.move(0, 5), border_radius=5)
        pygame.draw.rect(screen, (197, 79, 62), bus, border_radius=5)
        pygame.draw.rect(screen, (231, 138, 82), (bus.left + 5, bus.top + 5, 60, 4))
        for window_x in (bus.left + 8, bus.left + 25, bus.left + 42):
            pygame.draw.rect(screen, (170, 214, 218), (window_x, bus.top + 11, 13, 12))
        pygame.draw.rect(screen, (241, 220, 158), (bus.right - 10, bus.top + 26, 5, 5))
        pygame.draw.circle(screen, (39, 43, 48), (bus.left + 16, bus.bottom), 6)
        pygame.draw.circle(screen, (39, 43, 48), (bus.right - 15, bus.bottom), 6)
        pygame.draw.circle(screen, (180, 184, 178), (bus.left + 16, bus.bottom), 2)
        pygame.draw.circle(screen, (180, 184, 178), (bus.right - 15, bus.bottom), 2)


def _draw_groceries(screen, position):
    x, y = position
    rice = pygame.Rect(x - 35, y - 19, 23, 39)
    beans = pygame.Rect(x - 6, y - 15, 21, 35)
    pygame.draw.rect(screen, (86, 66, 48), rice.move(2, 3))
    pygame.draw.rect(screen, (238, 224, 185), rice)
    pygame.draw.rect(screen, (160, 125, 77), rice, 2)
    pygame.draw.rect(screen, (142, 91, 57), beans.move(2, 3))
    pygame.draw.rect(screen, (181, 122, 76), beans)
    pygame.draw.rect(screen, (92, 60, 42), beans, 2)
    for offset in (0, 7, 14):
        pygame.draw.ellipse(screen, (237, 197, 55), (x + 17 + offset, y - 12 + offset // 3, 18, 9))
        pygame.draw.ellipse(screen, (160, 117, 36), (x + 17 + offset, y - 12 + offset // 3, 18, 9), 1)


def _draw_grocery_bag(screen, position):
    x, y = position
    bag = pygame.Rect(x - 23, y - 25, 46, 48)
    pygame.draw.rect(screen, (91, 67, 45), bag.move(3, 4))
    pygame.draw.rect(screen, (186, 137, 83), bag)
    pygame.draw.rect(screen, (125, 88, 52), bag, 3)
    pygame.draw.arc(screen, (75, 58, 43), (x - 12, y - 39, 24, 25), 0, 3.14, 3)
    pygame.draw.rect(screen, (213, 192, 139), (x - 14, y - 11, 28, 3))


def _draw_market_exit(screen, position):
    x, y = position
    exit_area = pygame.Rect(x - 34, y - 37, 68, 74)
    pygame.draw.rect(screen, (59, 52, 48), exit_area)
    pygame.draw.rect(screen, (143, 111, 77), exit_area, 5)
    pygame.draw.rect(screen, (28, 34, 39), exit_area.inflate(-12, -12))
    pygame.draw.polygon(
        screen,
        (174, 123, 71),
        (
            (exit_area.left + 7, exit_area.top + 8),
            (x + 8, exit_area.top + 18),
            (x + 8, exit_area.bottom - 12),
            (exit_area.left + 7, exit_area.bottom - 5),
        ),
    )
    pygame.draw.circle(screen, (244, 196, 81), (x + 2, y), 3)


def draw_world_objects(screen, interacoes, jogador, progresso, foreground=False):
    for interacao in interacoes:
        visual = interacao.get("visual")
        if not visual:
            continue

        if visual.get("requer_quarto_aberto") and not progresso["quarto_aberto"]:
            continue

        item = interacao.get("item")
        if item and jogador.possui_item(item):
            continue

        tipo = visual["tipo"]
        coletavel = tipo in {"chave", "cartao_vem", "dinheiro", "bilhete"}
        if coletavel != foreground:
            continue
        posicao = visual["posicao"]

        if tipo in _COLLECTIBLE_SPRITES:
            _draw_collectible(screen, tipo, posicao)
        elif tipo == "porta_quarto":
            _draw_bedroom_door(
                screen,
                interacao["area"],
                progresso["quarto_aberto"],
            )
        elif tipo == "bilhete":
            _draw_note(screen, posicao)
        elif tipo == "porta_saida":
            _draw_kitchen_door(screen, posicao)
        elif tipo == "parada_onibus":
            _draw_bus_stop(screen, posicao, visual.get("with_bus", False))
        elif tipo == "banca_compras":
            if progresso["compras_feitas"]:
                bolsa_x = min(jogador.rect.centerx + 46, screen.get_width() - 24)
                bolsa_y = jogador.rect.bottom - 16
                _draw_grocery_bag(screen, (bolsa_x, bolsa_y))
            else:
                _draw_groceries(screen, posicao)
        elif tipo == "saida_mercado":
            _draw_market_exit(screen, posicao)
        else:
            raise ValueError(f"Tipo de objeto visual desconhecido: {tipo}")
