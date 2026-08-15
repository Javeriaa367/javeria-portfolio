"""
Choose Your Own Adventure - Original Project
-----------------------------------------------
The original branching story: forest -> (left: river -> swim/walk)
or (right: bear -> fight/run). Logic is unchanged from the
original script, just wrapped in a function so it can be run
directly.

Run it directly for the original terminal experience:
    python adventure.py

The browser version in app.py walks the exact same story tree
(story.py) one click at a time instead of blocking on input().
"""


def play():
    name = input("What is your name? ")
    print("Welcome to the adventure, " + name + "!")

    answer = input(
        "You are in a dark forest. Do you want to go left or right? "
    ).lower()

    if answer == "left":
        answer = input(
            "You see a river. Do you want to swim across or walk along the bank? "
        ).lower()

        if answer == "swim":
            print("You swim across the river and find an alligator!")
        elif answer == "walk":
            print("You walk along the bank and find a treasure chest!")
        else:
            print("Invalid choice. Please choose swim or walk.")

    elif answer == "right":
        answer = input("You encounter a bear! Do you want to fight or run? ").lower()

        if answer == "fight":
            print("You fight the bear and win! You find a hidden cave with treasure!")
        elif answer == "run":
            print("You run away from the bear and find a safe path out of the forest!")
        else:
            print("Invalid choice. Please choose fight or run.")

    else:
        print("Invalid choice. Please choose left or right.")


if __name__ == "__main__":
    play()
