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
        self.mascara_hitbox = pygame.Mask(
            self.rect.size,
            fill=True,
        )
        self.offset_mascara_hitbox = (0, 0)
        self.estado = "parado"
        self.direcao = "baixo"
        self.inventario = set()
        self.lulacoins = 0
        self.coletaveis_coletados = set()
        self.escala_cenario = 1.0
        self.escala_colisao = 1.0
        self.escala_sprite = self.SPRITE_SCALE
        self.sprites_originais = self.load_sprites()
        self.sprites = self.escalar_sprites(
            self.sprites_originais,
            self.escala_sprite,
        )

        self.speed = PLAYER_SPEED
        self.lives = PLAYER_LIVES

        self.boost_active = False
        self.boost_end = 0

        self.invulnerable_until = 0

    def adicionar_item(self, item_id):
        self.inventario.add(item_id)

    def possui_item(self, item_id):
        return item_id in self.inventario

    def remover_item(self, item_id):
        self.inventario.remove(item_id)

    def adicionar_lulacoins(
        self,
        quantidade: int,
        coletavel_id: str,
    ) -> bool:
        if quantidade <= 0:
            raise ValueError("A quantidade de Reais deve ser positiva.")
        if coletavel_id in self.coletaveis_coletados:
            return False

        self.lulacoins += quantidade
        self.coletaveis_coletados.add(coletavel_id)
        return True

    def definir_escala_cenario(self, escala):
        if escala <= 0:
            raise ValueError("A escala do cenário deve ser positiva.")
        if escala == self.escala_cenario:
            return

        self.escala_cenario = escala
        self.escala_sprite = self.SPRITE_SCALE * escala
        self.sprites = self.escalar_sprites(
            self.sprites_originais,
            self.escala_sprite,
        )

    def definir_escala_colisao(self, escala):
        if escala <= 0:
            raise ValueError("A escala da colisão deve ser positiva.")
        if escala == self.escala_colisao:
            return

        self.escala_colisao = escala
        largura = max(1, round(self.rect.width * escala))
        altura = max(1, round(self.rect.height * escala))
        self.mascara_hitbox = pygame.Mask(
            (largura, altura),
            fill=True,
        )
        # ALTERADO: a caixa de colisão fica nos pés (parte de baixo do rect),
        # e não no centro vertical.
        self.offset_mascara_hitbox = (
            (self.rect.width - largura) // 2,
            self.rect.height - altura,
        )

    def load_sprites(self):
        sprites = {"parado": {}, "andando": {}}
        sprite_dir = Path("src/sprites/courier/assets")

        for direction, folder in self.DIRECTION_NAMES.items():
            for state, action in (("parado", "idle"), ("andando", "walk")):
                frame_dir = sprite_dir / action / folder
                frames = []

                for frame_path in sorted(frame_dir.glob("*.png")):
                    frames.append(
                        pygame.image.load(str(frame_path))
                    )

                if not frames:
                    raise FileNotFoundError(
                        f"Nenhuma sprite encontrada em {frame_dir}"
                    )

                sprites[state][direction] = frames

        return sprites

    @staticmethod
    def escalar_sprites(sprites, escala):
        sprites_escalados = {"parado": {}, "andando": {}}

        for estado, direcoes in sprites.items():
            for direcao, frames in direcoes.items():
                sprites_escalados[estado][direcao] = [
                    pygame.transform.scale(
                        frame,
                        (
                            max(1, round(frame.get_width() * escala)),
                            max(1, round(frame.get_height() * escala)),
                        ),
                    )
                    for frame in frames
                ]

        return sprites_escalados

    # NOVO: retângulo da caixa de colisão reduzida (a que realmente colide)
    @property
    def hitbox(self):
        return pygame.Rect(
            self.rect.x + self.offset_mascara_hitbox[0],
            self.rect.y + self.offset_mascara_hitbox[1],
            *self.mascara_hitbox.get_size(),
        )

    # NOVO: um único teste de bloqueio, usando sempre a caixa reduzida
    def _bloqueado(self, paredes, mascara_colisao, areas_npcs):
        caixa = self.hitbox

        if any(caixa.colliderect(parede) for parede in paredes):
            return True

        if any(caixa.colliderect(area) for area in (areas_npcs or [])):
            return True

        if mascara_colisao is not None:
            return (
                mascara_colisao.overlap(
                    self.mascara_hitbox,
                    caixa.topleft,
                )
                is not None
            )

        return False

    def mover_e_colidir(
        self,
        deslocamento,
        paredes,
        eixo,
        mascara_colisao=None,
        areas_npcs=None,
    ):
        if deslocamento == 0:
            return

        deslocamento = int(deslocamento)
        if deslocamento == 0:
            return

        # ALTERADO: paredes, NPCs e máscara usam a mesma caixa reduzida
        if mascara_colisao is not None:
            direcao = 1 if deslocamento > 0 else -1

            # se já estiver dentro de algo, deixa andar para conseguir sair
            ja_preso = self._bloqueado(
                paredes, mascara_colisao, areas_npcs
            )

            for _ in range(abs(deslocamento)):
                if eixo == "x":
                    self.rect.x += direcao
                else:
                    self.rect.y += direcao

                if not ja_preso and self._bloqueado(
                    paredes, mascara_colisao, areas_npcs
                ):
                    if eixo == "x":
                        self.rect.x -= direcao
                    else:
                        self.rect.y -= direcao
                    break

            return

        if eixo == "x":
            self.rect.x += deslocamento
        else:
            self.rect.y += deslocamento

        if any(
            self.rect.colliderect(area)
            for area in (areas_npcs or [])
        ):
            if eixo == "x":
                self.rect.x -= deslocamento
            else:
                self.rect.y -= deslocamento
            return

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

    def move(
        self,
        keys,
        walls,
        collision_mask=None,
        areas_npcs=None,
    ):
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
            self.mover_e_colidir(
                1 if dx > 0 else -1,
                walls,
                "x",
                collision_mask,
                areas_npcs,
            )

        for _ in range(abs(dy)):
            self.mover_e_colidir(
                1 if dy > 0 else -1,
                walls,
                "y",
                collision_mask,
                areas_npcs,
            )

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
                self.rect.centerx - round(pivot_x * self.escala_sprite),
                self.rect.bottom - round(pivot_y * self.escala_sprite),
            )
        )

        screen.blit(sprite, position)