import os

from config import *

# progress.txt is next to this file, no matter where the game is launched from
PROGRESS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), PROGRESS_FILE)


def load_unlocked_level():
    """Challenge 27: return the number of the highest unlocked level (1 if no progress has been saved yet)"""
    if not os.path.exists(PROGRESS_PATH):
        return 1  # At first only level 1 is unlocked
    with open(PROGRESS_PATH, encoding="utf-8") as file:
        text = file.read().strip()
    if text.isdigit():
        # Never less than 1 or more levels than exist, even if someone edits the file by hand
        return max(1, min(len(LEVELS), int(text)))
    return 1  # If the file is broken, start from scratch


def save_unlocked_level(level_number):
    """Challenge 27: save the number of the highest unlocked level to the file"""
    with open(PROGRESS_PATH, "w", encoding="utf-8") as file:
        file.write(str(level_number))
