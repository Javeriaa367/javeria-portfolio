"""
Web-adaptation logic for the Random Number Generator game.

Same rules as the original guessgame.py, just split into small
functions so the Flask app can drive one guess at a time instead
of blocking on input().
"""
import random


def new_game(top_of_range: int) -> int:
    """Return a random target number, matching the original
    random.randrange(0, top_of_range) call (upper bound excluded,
    matching the original project's behaviour)."""
    return random.randrange(0, top_of_range)


def check_guess(user_guess: int, target: int) -> str:
    """Return 'correct', 'above', or 'below' for a single guess."""
    if user_guess == target:
        return "correct"
    if user_guess > target:
        return "above"
    return "below"
