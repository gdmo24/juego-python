import pygame

from config import *
from assets import find_image

# Cache of sounds already loaded, indexed by file name
_sound_cache = {}


def play_sound(filename):
    """Play a sound from the assets folder. If the computer has no audio, do nothing"""
    if not pygame.mixer.get_init():
        return  # Without a sound card the game works the same, just silently
    # Only load from disk the first time; after that, reuse the cached one
    if filename not in _sound_cache:
        # find_image finds any file inside assets, sounds too
        sound = pygame.mixer.Sound(find_image(filename))
        sound.set_volume(SOUND_VOLUME)
        _sound_cache[filename] = sound
    _sound_cache[filename].play()
