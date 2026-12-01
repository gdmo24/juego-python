import os

from config import *

# progress.txt está junto a este archivo, sin importar desde dónde se lance el juego
PROGRESS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), PROGRESS_FILE)


def load_unlocked_level():
    """Reto 27: devuelve el número del nivel más alto desbloqueado (1 si todavía no hay progreso guardado)"""
    if not os.path.exists(PROGRESS_PATH):
        return 1  # Al principio solo está desbloqueado el nivel 1
    with open(PROGRESS_PATH, encoding="utf-8") as file:
        text = file.read().strip()
    if text.isdigit():
        # Nunca menos de 1 ni más niveles de los que existen, aunque alguien edite el archivo a mano
        return max(1, min(len(LEVELS), int(text)))
    return 1  # Si el archivo está estropeado, se empieza de cero


def save_unlocked_level(level_number):
    """Reto 27: guarda en el archivo el número del nivel más alto desbloqueado"""
    with open(PROGRESS_PATH, "w", encoding="utf-8") as file:
        file.write(str(level_number))
