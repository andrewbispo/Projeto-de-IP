
from pathlib import Path

import pygame
from settings import *


class Player:
    SPRITE_SCALE = 3.5

    DIRECTION_NAMES = {
        "cima": "north",
        "baixo": "south",
        "esquerda": "west",
        "direita": "east",
    }

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 60, 28)
        self.estado = "parado"
        self.direcao = "baixo"
        self.inventario = set()
        self.lulacoins = 0
        self.coletaveis_coletados = set()
        self.sprites = self.load_sprites()

        self.speed = PLAYER_SPEED
        self.lives = PLAYER_LIVES

        self.boost_active = False
        self.boost_end = 0

        self.invulnerable_until = 0

    def adicionar_item(self, item_id):
        self.inventario.add(item_id)

    def possui_item(self, item_id):
        return item_id in self.inventario

    def adicionar_lulacoins(
        self,
        quantidade: int,
        coletavel_id: str,
    ) -> bool:
        if quantidade <= 0:
            raise ValueError("A quantidade de LulaCoins deve ser positiva.")
        if coletavel_id in self.coletaveis_coletados:
            return False

        self.lulacoins += quantidade
        self.coletaveis_coletados.add(coletavel_id)
        return True

    def load_sprites(self):
        sprites = {"parado": {}, "andando": {}}
        sprite_dir = Path("src/sprites/courier/assets")

        for direction, folder in self.DIRECTION_NAMES.items():
            for state, action in (("parado", "idle"), ("andando", "walk")):
                frame_dir = sprite_dir / action / folder
                frames = []

                for frame_path in sorted(frame_dir.glob("*.png")):
                    frame = pygame.image.load(str(frame_path))
                    size = (
                        round(frame.get_width() * self.SPRITE_SCALE),
                        round(frame.get_height() * self.SPRITE_SCALE),
                    )
                    frames.append(pygame.transform.scale(frame, size))

                if not frames:
                    raise FileNotFoundError(
                        f"Nenhuma sprite encontrada em {frame_dir}"
                    )

                sprites[state][direction] = frames

        return sprites

    def mover_e_colidir(self, deslocamento, paredes, eixo):
        if deslocamento == 0:
            return

        deslocamento = int(deslocamento)
        if deslocamento == 0:
            return

        if eixo == "x":
            self.rect.x += deslocamento
        else:
            self.rect.y += deslocamento

        for parede in paredes:
            if not self.rect.colliderect(parede):
                continue

            if eixo == "x":
                if deslocamento > 0:
                    self.rect.right = parede.left
                else:
                    self.rect.left = parede.right
            else:
                if deslocamento > 0:
                    self.rect.bottom = parede.top
                else:
                    self.rect.top = parede.bottom

    def move(self, keys, walls):
        dx = 0
        dy = 0

        if keys[pygame.K_w]:
            dy -= self.speed

        if keys[pygame.K_s]:
            dy += self.speed

        if keys[pygame.K_a]:
            dx -= self.speed

        if keys[pygame.K_d]:
            dx += self.speed

        if dx != 0 or dy != 0:
            self.estado = "andando"

            if abs(dx) > abs(dy):
                self.direcao = "direita" if dx > 0 else "esquerda"
            else:
                self.direcao = "baixo" if dy > 0 else "cima"

        else:
            self.estado = "parado"
            return

        if dx != 0 and dy != 0:
            dx = round(dx * 0.707106)
            dy = round(dy * 0.707106)

        for _ in range(abs(dx)):
            self.mover_e_colidir(1 if dx > 0 else -1, walls, "x")

        for _ in range(abs(dy)):
            self.mover_e_colidir(1 if dy > 0 else -1, walls, "y")

    def activate_boost(self):
        self.speed = BOOST_SPEED
        self.boost_active = True
        self.boost_end = pygame.time.get_ticks() + BOOST_DURATION

    def update(self):
        now = pygame.time.get_ticks()

        if self.boost_active and now >= self.boost_end:
            self.speed = PLAYER_SPEED
            self.boost_active = False

    def take_damage(self):
        now = pygame.time.get_ticks()

        if now < self.invulnerable_until:
            return

        self.lives -= 1
        self.invulnerable_until = now + 1500

    def draw(self, screen):
        now = pygame.time.get_ticks()

        if now < self.invulnerable_until:
            if now // 150 % 2 == 0:
                return

        frames = self.sprites[self.estado][self.direcao]
        frame_duration = 100 if self.estado == "andando" else 300
        frame_index = now // frame_duration % len(frames)
        sprite = frames[frame_index]

        pivot_x, pivot_y = (32, 51) if self.estado == "andando" else (24, 47)

        position = sprite.get_rect(
            topleft=(
                self.rect.centerx - round(pivot_x * self.SPRITE_SCALE),
                self.rect.bottom - round(pivot_y * self.SPRITE_SCALE),
            )
        )

        screen.blit(sprite, position)
