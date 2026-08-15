"""
4-Color Match (Mastermind-style) - Original Project
-------------------------------------------------------
The original terminal game: the computer picks a secret 4-color
code, and the player has 10 tries to guess it, getting feedback
on how many colors are in the correct position and how many are
the right color in the wrong position.

One real bug from the original was fixed here: check_code()
built its color_counts dictionary with

    if color not in color_counts:
        color_counts[color] = 0
        color_counts[color] += 1

which always set every color's count to 1, even if that color
appeared more than once in the secret code. That made the
"incorrect position" count wrong whenever the code contained a
repeated color. It's now a normal frequency count, matching the
game's actual Mastermind rules. Everything else (colors, code
length, number of tries, game flow) is unchanged.

Run it directly for the original terminal experience:
    python color.py

The browser version in app.py reuses check_code() and
generate_code() from game_logic.py, one guess at a time, instead
of blocking on input().
"""
from game_logic import COLORS, CODE_LENGTH, TRIES, generate_code, check_code


def guess_code():
    while True:
        guess = list(input("Enter your guess (e.g., R G B Y): ").upper().split(" "))
        if len(guess) != CODE_LENGTH:
            print(f"Please enter {CODE_LENGTH} colors.")
            continue
        invalid = False
        for color in guess:
            if color not in COLORS:
                print(f"Invalid color: {color}. Please choose from {', '.join(COLORS)}.")
                invalid = True
                break
        if not invalid:
            return guess


def play():
    code = generate_code()
    print("Welcome to Mastermind!")
    print(f"Available colors: {', '.join(COLORS)}")
    print(f"You have {TRIES} tries to guess the code.")

    for attempt in range(1, TRIES + 1):
        guess = guess_code()
        correct_position, incorrect_position = check_code(guess, code)

        if correct_position == CODE_LENGTH:
            print(f"Congratulations! You've guessed the code in {attempt} tries!")
            break
        print(f"Correct position: {correct_position}, Incorrect position: {incorrect_position}")
    else:
        print(f"Sorry, you've used all tries. The correct code was: {''.join(code)}")


if __name__ == "__main__":
    play()
