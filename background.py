from config import *
from assets import load_image


class Background:
    """Fondo del juego: una imagen pequeña repetida (en mosaico) hasta cubrir toda la ventana"""

    def __init__(self, image_name=BACKGROUND_IMAGE):
        self.image = load_image(image_name)
        self.tile_width = self.image.get_width()  # Ancho de cada baldosa del mosaico
        self.tile_height = self.image.get_height()  # Alto de cada baldosa del mosaico
        self.offset = 0  # Reto 23: cuántos píxeles ha bajado ya el fondo

    def update(self):
        """Reto 23: baja el fondo un poco en cada fotograma para dar sensación de avanzar por el espacio"""
        # Al llegar al alto de una baldosa vuelve a 0: como el mosaico se repite, el salto no se nota
        self.offset = (self.offset + BACKGROUND_SCROLL_SPEED) % self.tile_height

    def draw(self, surface):
        """Dibuja la imagen repetida en filas y columnas hasta llenar la ventana"""
        # Reto 23: la primera fila empieza una baldosa por encima de la ventana, para que no quede un hueco arriba al bajar
        for x in range(0, WIDTH, self.tile_width):
            for y in range(self.offset - self.tile_height, HEIGHT, self.tile_height):
                surface.blit(self.image, (x, y))
