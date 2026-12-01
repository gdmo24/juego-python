import pygame

from config import *
from assets import load_image


class Bullet:
    """A shot that moves in a straight line: up if speed is negative and down if it is positive"""

    def __init__(self, x, y, speed, image_name=BULLET_IMAGE):
        self.image = load_image(image_name)
        self.rect = self.image.get_rect(center=(x, y))  # The shot starts centred on the given point
        self.mask = pygame.mask.from_surface(self.image)  # Challenge 20: laser pixels, for precise collisions
        self.speed = speed

    def move(self):
        """Move the shot vertically"""
        self.rect.y += self.speed

    def is_off_screen(self):
        """Check if the shot has left the screen at the top or the bottom"""
        return self.rect.bottom < 0 or self.rect.top > HEIGHT

    def draw(self, surface):
        """Draw the shot on the given surface"""
        surface.blit(self.image, self.rect)
