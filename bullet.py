import pygame

from config import *
from assets import load_image


class Bullet:
    """Un disparo que avanza en línea recta: hacia arriba si speed es negativa y hacia abajo si es positiva"""

    def __init__(self, x, y, speed, image_name=BULLET_IMAGE):
        self.image = load_image(image_name)
        self.rect = self.image.get_rect(center=(x, y))  # El disparo sale centrado en el punto indicado
        self.mask = pygame.mask.from_surface(self.image)  # Reto 20: píxeles del láser, para las colisiones precisas
        self.speed = speed

    def move(self):
        """Mueve el disparo en vertical"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Comprueba si el disparo ha salido por arriba o por abajo de la pantalla"""
        return self.rect.bottom < 0 or self.rect.top > HEIGHT

    def draw(self, surface):
        """Dibuja el disparo en la superficie indicada"""
        surface.blit(self.image, self.rect)
