import pygame
import random

from config import *
from assets import load_image
from bullet import Bullet


class Enemy:
    """Reto 22: nave enemiga que entra desde arriba, patrulla de lado a lado y dispara hacia abajo"""

    def __init__(self, now, shoot_delay=ENEMY_SHOOT_DELAY):
        self.image = load_image(random.choice(ENEMY_IMAGES), width=ENEMY_WIDTH)
        self.mask = pygame.mask.from_surface(self.image)  # Para las colisiones precisas (Reto 20)
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(bottomleft=(x, 0))  # Empieza justo encima de la pantalla
        self.target_y = random.randint(ENEMY_MIN_Y, ENEMY_MAX_Y)  # Altura a la que baja y se queda patrullando
        self.side_speed = random.choice([-ENEMY_SPEED, ENEMY_SPEED])  # Empieza hacia la izquierda o la derecha
        self.lives = ENEMY_LIVES
        self.shoot_delay = shoot_delay  # Reto 24: tiempo entre disparos según el nivel
        # Momento del último disparo; con un valor al azar, las naves no disparan todas a la vez
        self.last_shot_time = now - random.randint(0, shoot_delay)

    def move(self):
        """Baja hasta su altura de patrulla y después se mueve de lado a lado, rebotando en los bordes"""
        if self.rect.y < self.target_y:
            self.rect.y += ENEMY_SPEED
        else:
            self.rect.x += self.side_speed
            if self.rect.left <= 0 or self.rect.right >= WIDTH:
                self.side_speed = -self.side_speed  # Cambia de sentido al tocar un borde
                self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))  # Lo deja dentro de la ventana

    def shoot(self, now):
        """Devuelve un disparo hacia abajo si ha pasado el tiempo de espera. Si no, devuelve None"""
        if now - self.last_shot_time < self.shoot_delay:
            return None
        self.last_shot_time = now
        return Bullet(self.rect.centerx, self.rect.bottom, ENEMY_BULLET_SPEED, ENEMY_BULLET_IMAGE)

    def take_hit(self):
        """Pierde una vida al recibir un disparo. Devuelve True si la nave queda destruida"""
        self.lives -= 1
        return self.lives <= 0

    def draw(self, surface):
        """Dibuja la nave enemiga en la superficie indicada"""
        surface.blit(self.image, self.rect)
