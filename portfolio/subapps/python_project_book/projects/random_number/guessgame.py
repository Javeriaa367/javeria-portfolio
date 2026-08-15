"""
Random Number Generator - Original Project
--------------------------------------------
This is the original command-line game, lightly cleaned up
(the logic is untouched: pick an upper bound, generate a random
number, and let the player guess until they get it).

Run it directly for the original terminal experience:
    python guessgame.py

The browser version in app.py reuses the exact same rules
(random.randrange(0, top_of_range), above/below hints, guess
counter) through game_logic.py so both versions share one
source of truth.
"""
import random


def play():
    top_of_range = input("Type a number: ")
    if top_of_range.isdigit():
        top_of_range = int(top_of_range)
        if top_of_range <= 0:
            print("Please enter a number larger than 0 next time.")
            return
    else:
        print("Please enter a number next time.")
        return

    random_number = random.randrange(0, top_of_range)
    guesses = 0

    while True:
        guesses += 1
        user_guess = input("Make your guess: ")
        if user_guess.isdigit():
            user_guess = int(user_guess)
        else:
            print("Please enter a number next time.")
            continue

        if user_guess == random_number:
            print("You are correct!")
            break
        elif user_guess > random_number:
            print("Uhmmm, you were above the number! Better luck next time.")
        else:
            print("You were below the number! Better luck next time.")

    print(f"You got it in {guesses} guesses")


if __name__ == "__main__":
    play()
