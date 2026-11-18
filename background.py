from assets import load_image
from config import WIDTH, HEIGHT, BACKGROUND_IMAGE, BACKGROUND_SPEED


class Background:
    """Fondo espacial que baja poco a poco, para que parezca que la nave avanza hacia arriba."""

    def __init__(self):
        self.image = load_image(BACKGROUND_IMAGE)
        self.tile_width = self.image.get_width()  # 256 píxeles
        self.tile_height = self.image.get_height()  # 256 píxeles
        self.offset_y = 0  # Cuánto ha bajado el fondo dentro de una baldosa

    def move(self):
        """Baja el fondo; al recorrer una baldosa entera vuelve a 0 sin que se note el salto."""
        self.offset_y = (self.offset_y + BACKGROUND_SPEED) % self.tile_height

    def draw(self, screen):
        """Repite la imagen como baldosas hasta cubrir la ventana."""
        # Empieza una baldosa por encima de la pantalla para que nunca quede un hueco arriba.
        for x in range(0, WIDTH, self.tile_width):
            for y in range(-self.tile_height, HEIGHT, self.tile_height):
                screen.blit(self.image, (x, y + self.offset_y))
