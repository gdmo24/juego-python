from config import *
from assets import load_image


class Background:
    """Fondo del juego: una imagen pequeña repetida (en mosaico) hasta cubrir toda la ventana"""

    def __init__(self, image_name=BACKGROUND_IMAGE):
        self.image = load_image(image_name)
        self.tile_width = self.image.get_width()  # Ancho de cada baldosa del mosaico
        self.tile_height = self.image.get_height()  # Alto de cada baldosa del mosaico

    def draw(self, surface):
        """Dibuja la imagen repetida en filas y columnas hasta llenar la ventana"""
        for x in range(0, WIDTH, self.tile_width):
            for y in range(0, HEIGHT, self.tile_height):
                surface.blit(self.image, (x, y))
