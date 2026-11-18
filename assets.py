import os

import pygame

# Caché de imágenes ya cargadas, indexada por (nombre de archivo, ancho).
_image_cache = {}

# Ruta absoluta a la carpeta "assets" junto a este archivo, para que los
# recursos se carguen bien sin importar desde qué carpeta se lance el juego.
ASSETS_PATH = os.path.join(os.path.dirname(__file__), "assets")

def find_image(filename):
    """Devuelve la ruta completa de un recurso buscándolo en todas las subcarpetas de assets."""
    # Recorre la carpeta assets de forma recursiva; os.walk devuelve cada carpeta con sus archivos.
    for folder, subfolders, files in os.walk(ASSETS_PATH):
        # Devuelve la primera coincidencia encontrada.
        if filename in files:
            return os.path.join(folder, filename)
    # Ninguna carpeta contiene el archivo: lanza un error en vez de devolver None.
    raise FileNotFoundError(f"Asset '{filename}' not found in assets folder.")


def load_image(filename, width=None):
    """Carga una imagen con transparencia. Si se indica width, la escala a ese ancho manteniendo la proporción."""
    key = (filename, width)
    # Solo se carga del disco la primera vez; después se reutiliza la de la caché.
    if key not in _image_cache:
        # convert_alpha() conserva la transparencia y acelera el dibujado.
        image = pygame.image.load(find_image(filename)).convert_alpha()
        if width is not None:
            # Calcula el alto a partir del ancho para no deformar la imagen.
            aspect_ratio = image.get_height() / image.get_width()
            height = int(width * aspect_ratio)
            image = pygame.transform.scale(image, (width, height))
        _image_cache[key] = image
    return _image_cache[key]