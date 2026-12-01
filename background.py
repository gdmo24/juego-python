from config import *
from assets import load_image


class Background:
    """Game background: a small image repeated (tiled) until it covers the whole window"""

    def __init__(self, image_name=BACKGROUND_IMAGE):
        self.image = load_image(image_name)
        self.tile_width = self.image.get_width()  # Width of each tile
        self.tile_height = self.image.get_height()  # Height of each tile
        self.offset = 0  # Challenge 23: how many pixels the background has moved down

    def update(self):
        """Challenge 23: move the background down a little every frame to feel like flying through space"""
        # When it reaches the height of a tile it goes back to 0: since the tiles repeat, the jump is not visible
        self.offset = (self.offset + BACKGROUND_SCROLL_SPEED) % self.tile_height

    def draw(self, surface):
        """Draw the image repeated in rows and columns until the window is full"""
        # Challenge 23: the first row starts one tile above the window, so no gap appears at the top while scrolling
        for x in range(0, WIDTH, self.tile_width):
            for y in range(self.offset - self.tile_height, HEIGHT, self.tile_height):
                surface.blit(self.image, (x, y))
