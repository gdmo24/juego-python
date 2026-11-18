import pygame
import random

from assets import load_image

from config import *


class PowerUp:
    """Un objeto especial que cae por la pantalla y da un efecto al jugador que lo recoge"""

    SPEED = "speed"    # Aumento temporal de velocidad
    LIFE = "life"      # Recupera una vida
    SHIELD = "shield"  # Invulnerabilidad temporal

    # Color y letra que se muestran para cada tipo de power-up
    STYLES = {
        SPEED: ((255, 215, 0), "S"),
        LIFE: ((0, 220, 90), "L"),
        SHIELD: ((180, 180, 255), "I"),
    }

    IMAGES = {
        SPEED: SPEED_POWERUP_IMAGE,
        LIFE: LIFE_POWERUP_IMAGE,
        SHIELD: SHIELD_POWERUP_IMAGE,
    }

    def __init__(self):
        self.kind = random.choice(list(self.IMAGES))  # Efecto aleatorio
        self.image = load_image(self.IMAGES[self.kind], width=POWERUP_SIZE)
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(bottomleft=(x, 0))
        self.speed = POWERUP_FALL_SPEED

    def move(self):
        """Mueve el power-up hacia abajo por la pantalla"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Comprueba si el power-up ha salido de la pantalla"""
        return self.rect.y > HEIGHT

    def apply(self, player, now):
        """Da el efecto de este power-up al jugador en el tiempo de partida indicado"""
        if self.kind == self.SPEED:
            player.activate_speed_boost(now)
        elif self.kind == self.LIFE:
            player.add_life()
        elif self.kind == self.SHIELD:
            player.activate_shield(now)

    def draw(self, surface, font):
        """Dibuja el power-up como un círculo con su letra, para distinguirlo de los obstáculos cuadrados"""
        surface.blit(self.image, self.rect)
