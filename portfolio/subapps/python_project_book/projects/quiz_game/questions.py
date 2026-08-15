"""
The three original quiz questions, factored out so both the
terminal version (quizz.py) and the Flask web version (app.py)
use the exact same question bank and answer key.
"""

QUESTIONS = [
    {
        "prompt": "What does CPU stand for? ",
        "answer": "central processing unit",
    },
    {
        "prompt": "What does RAM stand for? ",
        "answer": "random access memory",
    },
    {
        "prompt": "What does PSU stand for? ",
        "answer": "power supply unit",
    },
]
