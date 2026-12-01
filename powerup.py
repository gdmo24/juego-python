import pygame
import random

from assets import load_image

from config import *


class PowerUp:
    """A special object that falls down the screen and gives an effect to the player who collects it"""

    SPEED = "speed"    # Temporary speed boost
    LIFE = "life"      # Gets back one life
    SHIELD = "shield"  # Temporary invulnerability

    # Colour and letter shown for each type of power-up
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
        self.kind = random.choice(list(self.IMAGES))  # Random effect
        self.image = load_image(self.IMAGES[self.kind], width=POWERUP_SIZE)
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(bottomleft=(x, 0))
        self.speed = POWERUP_FALL_SPEED

    def move(self):
        """Move the power-up down the screen"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Check if the power-up has left the screen"""
        return self.rect.y > HEIGHT

    def apply(self, player, now):
        """Give this power-up's effect to the player at the given game time"""
        if self.kind == self.SPEED:
            player.activate_speed_boost(now)
        elif self.kind == self.LIFE:
            player.add_life()
        elif self.kind == self.SHIELD:
            player.activate_shield(now)

    def draw(self, surface, font):
        """Draw the power-up icon on the given surface"""
        surface.blit(self.image, self.rect)
