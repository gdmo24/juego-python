import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """Un obstáculo que el jugador debe esquivar"""

    def __init__(self):
        size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Tamaño aleatorio en píxeles
        image_name= random.choice(METEOR_IMAGES)
        self.image = load_image(image_name, width=size)
        x = random.randint(0, WIDTH - size)
        self.rect = self.image.get_rect(bottomleft=(x, 0))
        self.speed = random.randint(2, 7)  # Velocidad aleatoria para el obstáculo

    def move(self):
        """Mueve el obstáculo hacia abajo por la pantalla"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Comprueba si el obstáculo ha salido de la pantalla"""
        return self.rect.y > HEIGHT

    def draw(self, surface):
        """Dibuja el obstáculo en la superficie indicada"""
        surface.blit(self.image, self.rect)
