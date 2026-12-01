import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """Un obstáculo que el jugador debe esquivar"""

    def __init__(self, size=None, center=None, side_speed=0, image_name=None, speed_range=(2, 7)):
        """Crea un meteorito. Sin parámetros, aparece al azar encima de la pantalla.
        Reto 21: los trozos de un meteorito roto se crean indicando su tamaño, su centro, su velocidad lateral y su imagen"""
        if size is None:
            size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Tamaño aleatorio en píxeles
        if image_name is None:
            image_name = random.choice(METEOR_IMAGES)
        self.size = size  # Reto 21: se guarda para saber si es lo bastante grande para partirse
        self.original_image = load_image(image_name, width=size)  # Reto 20: imagen sin girar, de la que salen todos los giros
        self.image = self.original_image
        if center is None:
            x = random.randint(0, WIDTH - size)
            self.rect = self.image.get_rect(bottomleft=(x, 0))
        else:
            self.rect = self.image.get_rect(center=center)
        self.speed_range = speed_range  # Reto 24: velocidad mínima y máxima según el nivel
        self.speed = random.randint(speed_range[0], speed_range[1])  # Velocidad aleatoria para el obstáculo
        self.side_speed = side_speed  # Reto 21: píxeles por fotograma hacia los lados (0 = cae recto)
        # Reto 20: cada meteorito gira con un ángulo inicial y una velocidad de giro al azar
        self.angle = random.uniform(0, 360)  # Ángulo actual en grados
        self.rotation_speed = random.uniform(-METEOR_MAX_ROTATION_SPEED, METEOR_MAX_ROTATION_SPEED)  # Grados por fotograma (negativo = al revés)
        # El centro se guarda aparte porque el rect cambia de tamaño al girar
        self.center_x = self.rect.centerx
        self.center_y = self.rect.centery
        self.rotate()

    def rotate(self):
        """Reto 20: gira la imagen según el ángulo actual y actualiza su rect y su máscara"""
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        # Al girar, la imagen ocupa un cuadrado más grande; se recoloca para que el centro no se mueva
        self.rect = self.image.get_rect(center=(self.center_x, self.center_y))
        # La máscara marca qué píxeles de la imagen son roca y cuáles transparentes (Reto 20: colisión precisa)
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        """Mueve el obstáculo hacia abajo (y hacia el lado si es un trozo) y lo hace girar"""
        self.center_y += self.speed
        self.center_x += self.side_speed
        self.angle = (self.angle + self.rotation_speed) % 360  # % 360 mantiene el ángulo entre 0 y 359
        self.rotate()

    def split(self):
        """Reto 21: si el meteorito es grande, devuelve dos trozos más pequeños que salen hacia los lados.
        Si es pequeño, devuelve una lista vacía (se destruye sin partirse)"""
        if self.size < METEOR_SPLIT_MIN_SIZE:
            return []
        fragment_size = max(OBSTACLE_MIN_SIZE, self.size // 2)  # Cada trozo mide la mitad, sin bajar del mínimo
        center = (self.center_x, self.center_y)
        left_piece = Obstacle(fragment_size, center, -FRAGMENT_SIDE_SPEED, random.choice(METEOR_FRAGMENT_IMAGES), self.speed_range)
        right_piece = Obstacle(fragment_size, center, FRAGMENT_SIDE_SPEED, random.choice(METEOR_FRAGMENT_IMAGES), self.speed_range)
        return [left_piece, right_piece]

    def is_off_screen(self):
        """Comprueba si el obstáculo ha salido de la pantalla (por abajo o, si es un trozo, por los lados)"""
        return self.rect.top > HEIGHT or self.rect.right < 0 or self.rect.left > WIDTH

    def draw(self, surface):
        """Dibuja el obstáculo en la superficie indicada"""
        surface.blit(self.image, self.rect)
