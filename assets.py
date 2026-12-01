import os

import pygame

# Cache of images already loaded, indexed by (file name, width).
_image_cache = {}

# Absolute path to the "assets" folder next to this file, so that
# resources load correctly no matter which folder the game is launched from.
ASSETS_PATH = os.path.join(os.path.dirname(__file__), "assets")

def find_image(filename):
    """Return the full path of a resource by searching every subfolder of assets."""
    # Walk the assets folder recursively; os.walk returns each folder with its files.
    for folder, subfolders, files in os.walk(ASSETS_PATH):
        # Return the first match found.
        if filename in files:
            return os.path.join(folder, filename)
    # No folder contains the file: raise an error instead of returning None.
    raise FileNotFoundError(f"Asset '{filename}' not found in assets folder.")


def load_image(filename, width=None):
    """Load an image with transparency. If width is given, scale it to that width keeping its proportions."""
    key = (filename, width)
    # Only load from disk the first time; after that, reuse the cached one.
    if key not in _image_cache:
        # convert_alpha() keeps the transparency and speeds up drawing.
        image = pygame.image.load(find_image(filename)).convert_alpha()
        if width is not None:
            # Work out the height from the width so the image is not stretched.
            aspect_ratio = image.get_height() / image.get_width()
            height = int(width * aspect_ratio)
            image = pygame.transform.scale(image, (width, height))
        _image_cache[key] = image
    return _image_cache[key]