import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """Un obstáculo que el jugador debe esquivar"""

    def __init__(self):
        size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Tamaño aleatorio en píxeles
        image_name= random.choice(METEOR_IMAGES)
        self.original_image = load_image(image_name, width=size)  # Reto 20: imagen sin girar, de la que salen todos los giros
        self.image = self.original_image
        x = random.randint(0, WIDTH - size)
        self.rect = self.image.get_rect(bottomleft=(x, 0))
        self.speed = random.randint(2, 7)  # Velocidad aleatoria para el obstáculo
        # Reto 20: cada meteorito gira con un ángulo inicial y una velocidad de giro al azar
        self.angle = random.uniform(0, 360)  # Ángulo actual en grados
        self.rotation_speed = random.uniform(-METEOR_MAX_ROTATION_SPEED, METEOR_MAX_ROTATION_SPEED)  # Grados por fotograma (negativo = al revés)
        self.center_y = self.rect.centery  # El centro se guarda aparte porque el rect cambia de tamaño al girar
        self.rotate()

    def rotate(self):
        """Reto 20: gira la imagen según el ángulo actual y actualiza su rect y su máscara"""
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        # Al girar, la imagen ocupa un cuadrado más grande; se recoloca para que el centro no se mueva
        self.rect = self.image.get_rect(center=(self.rect.centerx, self.center_y))
        # La máscara marca qué píxeles de la imagen son roca y cuáles transparentes (Reto 20: colisión precisa)
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        """Mueve el obstáculo hacia abajo por la pantalla y lo hace girar"""
        self.center_y += self.speed
        self.angle = (self.angle + self.rotation_speed) % 360  # % 360 mantiene el ángulo entre 0 y 359
        self.rotate()

    def is_off_screen(self):
        """Comprueba si el obstáculo ha salido de la pantalla"""
        return self.rect.top > HEIGHT

    def draw(self, surface):
        """Dibuja el obstáculo en la superficie indicada"""
        surface.blit(self.image, self.rect)
