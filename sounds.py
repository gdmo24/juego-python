import pygame

from config import *
from assets import find_image

# Caché de sonidos ya cargados, indexada por nombre de archivo
_sound_cache = {}


def play_sound(filename):
    """Reproduce un sonido de la carpeta assets. Si el ordenador no tiene audio, no hace nada"""
    if not pygame.mixer.get_init():
        return  # Sin tarjeta de sonido el juego funciona igual, solo que en silencio
    # Solo se carga del disco la primera vez; después se reutiliza el de la caché
    if filename not in _sound_cache:
        # find_image busca cualquier archivo dentro de assets, también los sonidos
        sound = pygame.mixer.Sound(find_image(filename))
        sound.set_volume(SOUND_VOLUME)
        _sound_cache[filename] = sound
    _sound_cache[filename].play()
