import pygame

from assets import find_image
from config import MUSIC_FILE, MUSIC_VOLUME, MUSIC_FADE_TIME


class Music:
    """Música de fondo en bucle: suena en el menú y en la partida, se pausa con ESC y se puede silenciar con M."""

    def __init__(self):
        self.muted = False
        self.enabled = True
        try:
            pygame.mixer.music.load(find_image(MUSIC_FILE))
            pygame.mixer.music.set_volume(MUSIC_VOLUME)
        except (pygame.error, FileNotFoundError):
            # Sin tarjeta de sonido o sin archivo: el juego sigue funcionando, pero en silencio.
            self.enabled = False

    def play(self):
        """Empieza la canción desde el principio y la repite sin fin (loops=-1)."""
        if self.enabled:
            pygame.mixer.music.play(loops=-1, fade_ms=MUSIC_FADE_TIME)

    def pause(self):
        if self.enabled:
            pygame.mixer.music.pause()

    def resume(self):
        if self.enabled:
            pygame.mixer.music.unpause()

    def stop(self):
        """Apaga la música poco a poco (se usa al perder la partida)."""
        if self.enabled:
            pygame.mixer.music.fadeout(MUSIC_FADE_TIME)

    def toggle_mute(self):
        """Silencia o devuelve el volumen sin parar la canción."""
        if self.enabled:
            self.muted = not self.muted
            pygame.mixer.music.set_volume(0 if self.muted else MUSIC_VOLUME)
