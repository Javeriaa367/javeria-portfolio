"""
Core Mastermind rules for the Color Match game, shared by the
terminal version (color.py) and the Flask web version (app.py).
"""
import random
from collections import Counter

COLORS = ["R", "G", "B", "Y", "O", "P"]
CODE_LENGTH = 4
TRIES = 10

COLOR_NAMES = {
    "R": "Red",
    "G": "Green",
    "B": "Blue",
    "Y": "Yellow",
    "O": "Orange",
    "P": "Purple",
}


def generate_code():
    """Return a list of CODE_LENGTH random colors, e.g. ['R','G','B','Y']."""
    return [random.choice(COLORS) for _ in range(CODE_LENGTH)]


def check_code(guess, code):
    """Compare a guess to the secret code.

    Returns (correct_position, incorrect_position):
    - correct_position: colors that match both color and position
    - incorrect_position: colors that are in the code but in the
      wrong position (each code color can only be "used up" once,
      matching standard Mastermind scoring)
    """
    color_counts = Counter(code)
    correct_position = 0

    for guess_color, code_color in zip(guess, code):
        if guess_color == code_color:
            correct_position += 1
            color_counts[guess_color] -= 1

    incorrect_position = 0
    for guess_color, code_color in zip(guess, code):
        if guess_color != code_color and color_counts.get(guess_color, 0) > 0:
            incorrect_position += 1
            color_counts[guess_color] -= 1

    return correct_position, incorrect_position
