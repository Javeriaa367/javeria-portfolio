"""
Quiz Game - Original Project
-------------------------------
The original terminal quiz about basic computer hardware acronyms
(CPU, RAM, PSU), lightly cleaned up.

One real bug from the original was fixed here: the CPU question
compared `answer.lower()` against `"Central processing Unit"`
(not lower-cased), so a correct lowercase answer could never
match. It now compares lower-to-lower like the other two
questions.

Run it directly for the original terminal experience:
    python quizz.py

The browser version in app.py drives the same three questions
through questions.py, one at a time, instead of blocking on
input().
"""
from questions import QUESTIONS


def play():
    print("Welcome to my computer quiz")
    playing = input("Do you wanna play??? ")
    if playing.lower() != "yes":
        return

    print("Okay!! Let's play :)")
    score = 0
    total = len(QUESTIONS)

    for question in QUESTIONS:
        answer = input(question["prompt"])
        if answer.lower().strip() == question["answer"]:
            print("You are correct")
            score += 1
        else:
            print("you are incorrect")

    print("you scored " + str(score) + " out of " + str(total))
    print("You got " + str(score / total * 100) + "%")


if __name__ == "__main__":
    play()
