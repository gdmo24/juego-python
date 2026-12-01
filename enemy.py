import pygame
import random

from config import *
from assets import load_image
from bullet import Bullet


class Enemy:
    """Challenge 22: enemy ship that comes in from the top, patrols from side to side and shoots downwards"""

    def __init__(self, now, shoot_delay=ENEMY_SHOOT_DELAY):
        self.image = load_image(random.choice(ENEMY_IMAGES), width=ENEMY_WIDTH)
        self.mask = pygame.mask.from_surface(self.image)  # For precise collisions (Challenge 20)
        x = random.randint(0, WIDTH - self.image.get_width())
        self.rect = self.image.get_rect(bottomleft=(x, 0))  # Starts just above the screen
        self.target_y = random.randint(ENEMY_MIN_Y, ENEMY_MAX_Y)  # Height it moves down to and patrols at
        self.side_speed = random.choice([-ENEMY_SPEED, ENEMY_SPEED])  # Starts moving left or right
        self.lives = ENEMY_LIVES
        self.shoot_delay = shoot_delay  # Challenge 24: time between shots depending on the level
        # Time of the last shot; with a random value, the ships do not all shoot at once
        self.last_shot_time = now - random.randint(0, shoot_delay)

    def move(self):
        """Move down to its patrol height and then move from side to side, bouncing off the edges"""
        if self.rect.y < self.target_y:
            self.rect.y += ENEMY_SPEED
        else:
            self.rect.x += self.side_speed
            if self.rect.left <= 0 or self.rect.right >= WIDTH:
                self.side_speed = -self.side_speed  # Change direction when touching an edge
                self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))  # Keep it inside the window

    def shoot(self, now):
        """Return a shot going down if the waiting time has passed. Otherwise, return None"""
        if now - self.last_shot_time < self.shoot_delay:
            return None
        self.last_shot_time = now
        return Bullet(self.rect.centerx, self.rect.bottom, ENEMY_BULLET_SPEED, ENEMY_BULLET_IMAGE)

    def take_hit(self):
        """Lose a life when shot. Return True if the ship is destroyed"""
        self.lives -= 1
        return self.lives <= 0

    def draw(self, surface):
        """Draw the enemy ship on the given surface"""
        surface.blit(self.image, self.rect)
