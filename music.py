import pygame

from assets import find_image
from config import MUSIC_FILE, MUSIC_VOLUME, MUSIC_FADE_TIME


class Music:
    """Looping background music: plays in the menu and in the game, pauses with ESC and can be muted with M."""

    def __init__(self):
        self.muted = False
        self.enabled = True
        try:
            pygame.mixer.music.load(find_image(MUSIC_FILE))
            pygame.mixer.music.set_volume(MUSIC_VOLUME)
        except (pygame.error, FileNotFoundError):
            # No sound card or no file: the game keeps working, but silently.
            self.enabled = False

    def play(self):
        """Start the song from the beginning and repeat it forever (loops=-1)."""
        if self.enabled:
            pygame.mixer.music.play(loops=-1, fade_ms=MUSIC_FADE_TIME)

    def pause(self):
        """Pause the music (used when the game is paused)."""
        if self.enabled:
            pygame.mixer.music.pause()

    def resume(self):
        """Continue the music from where it was paused."""
        if self.enabled:
            pygame.mixer.music.unpause()

    def stop(self):
        """Fade the music out (used when the game ends)."""
        if self.enabled:
            pygame.mixer.music.fadeout(MUSIC_FADE_TIME)

    def toggle_mute(self):
        """Mute or restore the volume without stopping the song."""
        if self.enabled:
            self.muted = not self.muted
            pygame.mixer.music.set_volume(0 if self.muted else MUSIC_VOLUME)
