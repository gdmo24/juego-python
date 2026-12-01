import pygame
import random

from config import *
from assets import load_image

class Obstacle:
    """An obstacle that the player must avoid"""

    def __init__(self, size=None, center=None, side_speed=0, image_name=None, speed_range=(2, 7)):
        """Create a meteor. Without parameters, it appears at random above the screen.
        Challenge 21: the fragments of a broken meteor are created by giving their size, centre, side speed and image"""
        if size is None:
            size = random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)  # Random size in pixels
        if image_name is None:
            image_name = random.choice(METEOR_IMAGES)
        self.size = size  # Challenge 21: saved to know if it is big enough to split
        self.original_image = load_image(image_name, width=size)  # Challenge 20: unrotated image, used to make every rotation
        self.image = self.original_image
        if center is None:
            x = random.randint(0, WIDTH - size)
            self.rect = self.image.get_rect(bottomleft=(x, 0))
        else:
            self.rect = self.image.get_rect(center=center)
        self.speed_range = speed_range  # Challenge 24: minimum and maximum speed depending on the level
        self.speed = random.randint(speed_range[0], speed_range[1])  # Random speed for the obstacle
        self.side_speed = side_speed  # Challenge 21: pixels per frame sideways (0 = falls straight down)
        # Challenge 20: each meteor rotates with a random starting angle and rotation speed
        self.angle = random.uniform(0, 360)  # Current angle in degrees
        self.rotation_speed = random.uniform(-METEOR_MAX_ROTATION_SPEED, METEOR_MAX_ROTATION_SPEED)  # Degrees per frame (negative = the other way)
        # The centre is saved separately because the rect changes size when rotating
        self.center_x = self.rect.centerx
        self.center_y = self.rect.centery
        self.rotate()

    def rotate(self):
        """Challenge 20: rotate the image to the current angle and update its rect and mask"""
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        # When rotated, the image takes up a bigger square; it is moved so the centre stays in place
        self.rect = self.image.get_rect(center=(self.center_x, self.center_y))
        # The mask marks which pixels of the image are rock and which are transparent (Challenge 20: precise collision)
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        """Move the obstacle down (and sideways if it is a fragment) and rotate it"""
        self.center_y += self.speed
        self.center_x += self.side_speed
        self.angle = (self.angle + self.rotation_speed) % 360  # % 360 keeps the angle between 0 and 359
        self.rotate()

    def split(self):
        """Challenge 21: if the meteor is big, return two smaller fragments that move out to the sides.
        If it is small, return an empty list (it is destroyed without splitting)"""
        if self.size < METEOR_SPLIT_MIN_SIZE:
            return []
        fragment_size = max(OBSTACLE_MIN_SIZE, self.size // 2)  # Each fragment is half the size, without going below the minimum
        center = (self.center_x, self.center_y)
        left_piece = Obstacle(fragment_size, center, -FRAGMENT_SIDE_SPEED, random.choice(METEOR_FRAGMENT_IMAGES), self.speed_range)
        right_piece = Obstacle(fragment_size, center, FRAGMENT_SIDE_SPEED, random.choice(METEOR_FRAGMENT_IMAGES), self.speed_range)
        return [left_piece, right_piece]

    def is_off_screen(self):
        """Check if the obstacle has left the screen (at the bottom or, for fragments, at the sides)"""
        return self.rect.top > HEIGHT or self.rect.right < 0 or self.rect.left > WIDTH

    def draw(self, surface):
        """Draw the obstacle on the given surface"""
        surface.blit(self.image, self.rect)
