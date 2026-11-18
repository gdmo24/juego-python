import os

from config import *

# scores.txt está junto a este archivo, sin importar desde dónde se lance el juego
SCORES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), SCORES_FILE)


def load_scores():
    """Lee todas las puntuaciones guardadas y las devuelve como (nombre, puntuación) de mayor a menor"""
    scores = []
    if not os.path.exists(SCORES_PATH):
        return scores  # Todavía no hay partidas guardadas

    with open(SCORES_PATH, encoding="utf-8") as file:
        for line in file:
            # Cada línea tiene el formato: nombre;puntuación
            parts = line.strip().rsplit(";", 1)
            if len(parts) == 2 and parts[1].isdigit():
                scores.append((parts[0], int(parts[1])))

    scores.sort(key=lambda entry: entry[1], reverse=True)
    return scores


def top_scores(count=TOP_SCORES_COUNT):
    """Devuelve las mejores puntuaciones, de mayor a menor"""
    return load_scores()[:count]


def save_score(name, score):
    """Añade una nueva puntuación al final del archivo"""
    with open(SCORES_PATH, "a", encoding="utf-8") as file:
        file.write(f"{name};{score}\n")
