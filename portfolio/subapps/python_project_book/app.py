"""
Python Project Book - Flask portfolio application
=====================================================
Wires together five original Python projects (each kept in its
own folder under projects/) into one browsable, playable site.

Routes are grouped by project. Each project's own game logic
lives in projects/<name>/game_logic.py (or story.py / questions.py)
and is imported here rather than re-implemented, so the web
version and the original terminal script share one source of
truth wherever the game state allows it.
"""
import os
import random
import string
import sys

from flask import Flask, render_template, request, session, redirect, url_for, jsonify

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

# NOTE: random_number and color_match each have their own game_logic.py.
# They're imported here via their full package paths (projects.<name>.game_logic)
# rather than a bare "from game_logic import ..." precisely so the two
# same-named modules never collide in sys.modules.
from projects.random_number.game_logic import new_game as rn_new_game, check_guess as rn_check_guess
from projects.quiz_game.questions import QUESTIONS
from projects.adventure_game.story import STORY
from projects.color_match.game_logic import (
    COLORS,
    CODE_LENGTH,
    TRIES as MASTERMIND_TRIES,
    COLOR_NAMES,
    generate_code,
    check_code,
)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "".join(random.choices(string.ascii_letters, k=32)))

# ---------------------------------------------------------------------------
# Project metadata - single source of truth for the home page cards and
# each project's detail page. Difficulty/concepts are based on the actual
# code, not aspirational.
# ---------------------------------------------------------------------------
PROJECTS = {
    "random_number": {
        "name": "Random Number Guessing Game",
        "slug": "random_number",
        "tagline": "Pick a range, guess the number, get warmer or colder.",
        "difficulty": "Beginner",
        "order": 1,
        "concepts": ["Variables", "Loops", "Conditionals", "Input validation", "The random module"],
        "libraries": ["random (Python standard library)"],
        "has_demo": True,
        "source_files": ["guessgame.py", "game_logic.py"],
        "description": (
            "A number-guessing game: you choose the top of a range, the program "
            "secretly picks a random number inside it, and you guess until you "
            "land on it. Each guess tells you whether you went too high or too low."
        ),
        "why": (
            "This was an early project for practicing input validation and loops - "
            "making sure the program never crashes on bad input and keeps asking "
            "until it gets a valid guess."
        ),
        "how": (
            "random.randrange(0, top_of_range) picks the secret number. A while "
            "loop reads guesses, checks isdigit() before converting to int, and "
            "compares the guess to the target to print an 'above' or 'below' hint "
            "until the guess is correct."
        ),
        "learned": (
            "How to validate user input before trusting it, and how a simple "
            "while True loop with a break condition can drive an entire game."
        ),
    },
    "quiz_game": {
        "name": "Computer Basics Quiz",
        "slug": "quiz_game",
        "tagline": "Three quick questions about CPU, RAM, and PSU.",
        "difficulty": "Beginner",
        "order": 2,
        "concepts": ["Variables", "Conditionals", "String methods", "Score tracking", "Percentages"],
        "libraries": ["Python standard library only"],
        "has_demo": True,
        "source_files": ["quizz.py", "questions.py"],
        "description": (
            "A short multiple-question quiz about basic computer hardware "
            "acronyms. It tracks a running score and reports a final percentage."
        ),
        "why": (
            "Built to practice comparing user strings safely (case-insensitive "
            "matching) and keeping a running score across several questions."
        ),
        "how": (
            "Each question is checked with answer.lower().strip() against a "
            "known-good answer key, incrementing a score counter on a match. "
            "The final score is reported as a fraction and a percentage."
        ),
        "learned": (
            "That string comparisons need care: the original CPU question "
            "compared a lower-cased answer to a mixed-case string and could "
            "never match, which is fixed in this version (see the code notes)."
        ),
    },
    "adventure_game": {
        "name": "Choose Your Own Adventure",
        "slug": "adventure_game",
        "tagline": "A dark forest, a river or a bear, and four possible endings.",
        "difficulty": "Intermediate",
        "order": 3,
        "concepts": ["Branching logic", "Nested conditionals", "String formatting", "State/story trees"],
        "libraries": ["Python standard library only"],
        "has_demo": True,
        "source_files": ["adventure.py", "story.py"],
        "description": (
            "A branching text adventure: enter a dark forest, choose left or "
            "right, and follow one of four possible short endings depending on "
            "your choices."
        ),
        "why": (
            "Written to practice nested if/elif/else branching and to see how "
            "quickly a story tree grows even with just two decision points."
        ),
        "how": (
            "Each decision point is a node with a prompt and a dictionary of "
            "choice -> next node. The web version walks the same tree "
            "(story.py) one click at a time; the terminal version walks it "
            "with nested input() calls."
        ),
        "learned": (
            "How repetitive nested if/elif chains get once you add more "
            "branches, and why representing the story as data (a dictionary of "
            "nodes) rather than as more nested ifs makes it easier to extend."
        ),
    },
    "color_match": {
        "name": "4-Color Match (Mastermind)",
        "slug": "color_match",
        "tagline": "Crack a hidden 4-color code in 10 tries or fewer.",
        "difficulty": "Intermediate",
        "order": 4,
        "concepts": ["Functions", "Dictionaries/Counters", "Loops", "Game-state tracking"],
        "libraries": ["random (standard library)", "collections.Counter (standard library)"],
        "has_demo": True,
        "source_files": ["color.py", "game_logic.py"],
        "description": (
            "A Mastermind-style code-breaking game. The computer picks a "
            "secret 4-color sequence and you have 10 tries to guess it, with "
            "feedback each round on how many colors are in the exact right "
            "spot and how many are right color, wrong spot."
        ),
        "why": (
            "This was the project where scoring logic actually got "
            "non-trivial - matching colors by position first, then handling "
            "leftover duplicate colors correctly, is a classic beginner trap."
        ),
        "how": (
            "generate_code() picks 4 random colors. check_code() first counts "
            "exact position matches, then uses a Counter of remaining code "
            "colors to count color-correct-but-wrong-position matches without "
            "double-counting duplicates."
        ),
        "learned": (
            "The original check_code() built its color-count dictionary in a "
            "way that always recorded a count of 1 per color, so guessing a "
            "code with a repeated color under-counted 'wrong position' "
            "matches. Switching to collections.Counter fixed it - a good "
            "reminder to actually test games with duplicate values, not just "
            "the easy cases."
        ),
    },
    "aim_trainer": {
        "name": "Aim Trainer",
        "slug": "aim_trainer",
        "tagline": "Click the growing targets before they shrink away.",
        "difficulty": "Advanced / Interactive",
        "order": 5,
        "concepts": ["Object-oriented programming (a Target class)", "Game loops", "Timed events", "2D drawing"],
        "libraries": ["pygame"],
        "has_demo": True,
        "source_files": ["aim.py"],
        "description": (
            "A reflex/aim-training game built with pygame: circular targets "
            "spawn at random positions, grow, then shrink away if you don't "
            "click them in time."
        ),
        "why": (
            "Built to practice object-oriented programming (a Target class "
            "with its own update/draw methods) and pygame's event loop and "
            "timer events."
        ),
        "how": (
            "A pygame.USEREVENT timer fires every 400ms to spawn a new "
            "Target at a random position. Each Target tracks its own size "
            "and a grow/shrink flag, redrawing itself every frame as "
            "concentric circles."
        ),
        "learned": (
            "How a game loop separates 'update state' from 'draw state', and "
            "why pygame's own window can't run inside a web page - which is "
            "why the browser demo below is an honest JavaScript "
            "re-implementation of the same growth logic, not real pygame."
        ),
        "adaptation_note": (
            "Pygame renders to a native desktop window, so it cannot run "
            "directly inside a browser. The demo below reproduces the same "
            "target growth/shrink behaviour in JavaScript on an HTML canvas, "
            "and adds click scoring, a timer and an accuracy readout since a "
            "browser page has no console output to show those in. The "
            "original pygame source is unchanged and runnable locally - see "
            "the 'Run it locally' instructions on this page."
        ),
    },
}

PROJECT_ORDER = [p["slug"] for p in sorted(PROJECTS.values(), key=lambda p: p["order"])]


def read_source(slug, filename):
    path = os.path.join(BASE_DIR, "projects", slug, filename)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


# ---------------------------------------------------------------------------
# Static pages
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html", projects=[PROJECTS[s] for s in PROJECT_ORDER])


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/projects/<slug>")
def project_detail(slug):
    if slug not in PROJECTS:
        return render_template("404.html"), 404
    project = PROJECTS[slug]
    sources = {fname: read_source(slug, fname) for fname in project["source_files"]}
    return render_template(f"projects/{slug}.html", project=project, sources=sources)


# ---------------------------------------------------------------------------
# Random Number Generator
# ---------------------------------------------------------------------------
@app.route("/play/random-number/start", methods=["POST"])
def rn_start():
    try:
        top = int(request.form.get("top_of_range", ""))
    except ValueError:
        return jsonify({"error": "Please enter a whole number."}), 400
    if top <= 0:
        return jsonify({"error": "Please enter a number larger than 0."}), 400

    session["rn_target"] = rn_new_game(top)
    session["rn_top"] = top
    session["rn_guesses"] = 0
    return jsonify({"started": True, "top_of_range": top})


@app.route("/play/random-number/guess", methods=["POST"])
def rn_guess():
    if "rn_target" not in session:
        return jsonify({"error": "Start a game first."}), 400
    try:
        guess = int(request.form.get("guess", ""))
    except ValueError:
        return jsonify({"error": "Please enter a whole number."}), 400

    session["rn_guesses"] += 1
    result = rn_check_guess(guess, session["rn_target"])
    payload = {"result": result, "guesses": session["rn_guesses"]}
    if result == "correct":
        session.pop("rn_target", None)
    return jsonify(payload)


# ---------------------------------------------------------------------------
# Quiz Game
# ---------------------------------------------------------------------------
@app.route("/play/quiz/start", methods=["POST"])
def quiz_start():
    session["quiz_index"] = 0
    session["quiz_score"] = 0
    return jsonify({"started": True, "total": len(QUESTIONS), "question": QUESTIONS[0]["prompt"]})


@app.route("/play/quiz/answer", methods=["POST"])
def quiz_answer():
    idx = session.get("quiz_index")
    if idx is None or idx >= len(QUESTIONS):
        return jsonify({"error": "Start a new quiz first."}), 400

    answer = request.form.get("answer", "")
    correct = answer.lower().strip() == QUESTIONS[idx]["answer"]
    if correct:
        session["quiz_score"] += 1

    session["quiz_index"] += 1
    finished = session["quiz_index"] >= len(QUESTIONS)

    payload = {
        "correct": correct,
        "score": session["quiz_score"],
        "total": len(QUESTIONS),
        "finished": finished,
    }
    if not finished:
        payload["question"] = QUESTIONS[session["quiz_index"]]["prompt"]
    else:
        payload["percentage"] = round(session["quiz_score"] / len(QUESTIONS) * 100, 1)
    return jsonify(payload)


# ---------------------------------------------------------------------------
# Choose Your Own Adventure
# ---------------------------------------------------------------------------
@app.route("/play/adventure/start", methods=["POST"])
def adventure_start():
    name = (request.form.get("name") or "Adventurer").strip()[:40]
    session["adventure_name"] = name
    session["adventure_node"] = "start"
    node = STORY["start"]
    return jsonify({
        "name": name,
        "text": node["text"],
        "choices": list(node["choices"].keys()),
        "ending": False,
    })


@app.route("/play/adventure/choose", methods=["POST"])
def adventure_choose():
    current_key = session.get("adventure_node")
    if current_key is None:
        return jsonify({"error": "Start the adventure first."}), 400

    current_node = STORY[current_key]
    choice = (request.form.get("choice") or "").lower().strip()

    if choice not in current_node.get("choices", {}):
        return jsonify({
            "text": f"Invalid choice. Please choose {' or '.join(current_node['choices'].keys())}.",
            "choices": list(current_node["choices"].keys()),
            "ending": False,
            "invalid": True,
        })

    next_key = current_node["choices"][choice]
    next_node = STORY[next_key]
    session["adventure_node"] = next_key

    return jsonify({
        "text": next_node["text"],
        "choices": list(next_node.get("choices", {}).keys()),
        "ending": next_node.get("ending", False),
    })


# ---------------------------------------------------------------------------
# 4-Color Match (Mastermind)
# ---------------------------------------------------------------------------
@app.route("/play/color-match/start", methods=["POST"])
def color_start():
    session["cm_code"] = generate_code()
    session["cm_attempt"] = 0
    return jsonify({
        "started": True,
        "colors": COLORS,
        "color_names": COLOR_NAMES,
        "code_length": CODE_LENGTH,
        "tries": MASTERMIND_TRIES,
    })


@app.route("/play/color-match/guess", methods=["POST"])
def color_guess():
    if "cm_code" not in session:
        return jsonify({"error": "Start a game first."}), 400

    guess = request.form.getlist("guess")
    guess = [g.upper() for g in guess]

    if len(guess) != CODE_LENGTH or any(g not in COLORS for g in guess):
        return jsonify({"error": f"Please choose exactly {CODE_LENGTH} valid colors."}), 400

    session["cm_attempt"] += 1
    correct_position, incorrect_position = check_code(guess, session["cm_code"])
    won = correct_position == CODE_LENGTH
    out_of_tries = session["cm_attempt"] >= MASTERMIND_TRIES

    payload = {
        "attempt": session["cm_attempt"],
        "tries": MASTERMIND_TRIES,
        "correct_position": correct_position,
        "incorrect_position": incorrect_position,
        "won": won,
        "finished": won or out_of_tries,
    }
    if won or out_of_tries:
        payload["code"] = session["cm_code"]
        session.pop("cm_code", None)
    return jsonify(payload)


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
