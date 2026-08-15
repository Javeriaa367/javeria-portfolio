# Python Project Book

A collection of Python projects I built from scratch — from a first
random-number guessing game to an object-oriented aim trainer — presented
as one playable Flask portfolio site.

Live demo: _add your Render URL here after deploying_

## Overview

This repo takes five separate Python projects I wrote while learning, and
wires them into a single Flask application. Each project keeps its own
original logic in its own folder under `projects/`; the web pages call
into that logic through Flask routes rather than reimplementing the games.
Where a project could reasonably run in a browser, it's fully playable on
its project page. Where it couldn't (the aim trainer uses pygame, which
opens a native window), the original file is preserved as-is and the page
explains the honest browser adaptation instead.

A sixth project from the original archive, a password manager, is
intentionally **not** included here — it stored real credentials and
doesn't belong in a public portfolio.

## Projects

### 1. Random Number Guessing Game — Beginner
Pick a range, the app secretly picks a number inside it, and you guess
until you find it, with above/below hints each try.
**Concepts:** variables, loops, conditionals, input validation, `random`.

### 2. Computer Basics Quiz — Beginner
Three questions about CPU, RAM, and PSU, with running score tracking and a
final percentage.
**Concepts:** conditionals, string methods, score tracking.
**Bug fixed:** the original CPU question compared a lower-cased answer
against a mixed-case string, so it could never be marked correct. Now
compares lower-to-lower like the other two questions.

### 3. Choose Your Own Adventure — Intermediate
A branching story: a dark forest, then either a river or a bear, leading
to one of four endings.
**Concepts:** nested conditionals, branching state, string formatting.

### 4. 4-Color Match (Mastermind) — Intermediate
Crack a hidden 4-color code in 10 tries, with feedback on exact and
partial matches each round.
**Concepts:** functions, `collections.Counter`, loops, game-state tracking.
**Bug fixed:** the original scoring function always recorded a count of 1
per color regardless of how many times it appeared in the secret code, so
codes with a repeated color under-counted "wrong position" matches. Now
uses `collections.Counter` for correct duplicate handling.

### 5. Aim Trainer — Advanced / Interactive
A reflex game built with pygame: circular targets spawn, grow, then
shrink away if you don't click them in time.
**Concepts:** object-oriented programming (a `Target` class), a game loop,
timed events.
**Note:** pygame renders to a native desktop window and can't run inside a
browser page. The original `aim.py` is unchanged and runnable locally; the
project's browser demo is a JavaScript/canvas re-implementation of the
same target growth logic, with click scoring, a timer, and accuracy added
on top since a web page has no console output to show those in.

## Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** server-rendered Jinja2 templates, vanilla JavaScript (no
  frontend framework/build step), plain CSS with custom properties
- **Original game libraries:** Python standard library (`random`,
  `collections`) and pygame (aim trainer, local-only)
- **Production server:** gunicorn
- **Testing:** pytest

## Features

- All 5 original projects, browsable and (for 4 of 5) fully playable in
  the browser via session-backed Flask routes
- Each project page documents what it does, why it was built, how it
  works, what was learned, and shows the real source code
- Two real bugs found in the original code are fixed and documented,
  rather than silently patched
- Responsive, accessible layout (keyboard focus states, reduced-motion
  support)
- No secrets, credentials, or the password manager project anywhere in
  this repo

## Project Structure

```
python-project-book/
├── app.py                  # Flask app: routes, project metadata
├── requirements.txt        # Web app dependencies (Flask, gunicorn)
├── Procfile                # Render/Heroku-style start command
├── README.md
├── .gitignore
│
├── projects/
│   ├── random_number/
│   │   ├── guessgame.py    # original terminal game
│   │   └── game_logic.py   # shared logic used by the Flask routes
│   ├── quiz_game/
│   │   ├── quizz.py
│   │   └── questions.py
│   ├── adventure_game/
│   │   ├── adventure.py
│   │   └── story.py
│   ├── color_match/
│   │   ├── color.py
│   │   └── game_logic.py
│   └── aim_trainer/
│       ├── aim.py                  # original pygame game, unchanged
│       └── requirements-local.txt  # pygame, only needed to run aim.py locally
│
├── templates/
│   ├── base.html, index.html, about.html, 404.html
│   ├── project_base.html   # shared layout for all project detail pages
│   └── projects/           # one template per project's demo widget
│
├── static/
│   ├── css/base.css
│   ├── js/                 # one file per playable game's browser logic
│   └── images/
│
└── tests/
    └── test_app.py         # route tests + regression tests for both fixed bugs
```

## How to Run Locally

```bash
git clone <this-repo>
cd python-project-book
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000.

To run the original standalone terminal versions of a game:

```bash
cd projects/random_number && python guessgame.py
cd projects/quiz_game && python quizz.py
cd projects/adventure_game && python adventure.py
cd projects/color_match && python color.py
```

To run the original pygame aim trainer (opens a desktop window, not a
browser page):

```bash
cd projects/aim_trainer
pip install -r requirements-local.txt
python aim.py
```

## Running Tests

```bash
pip install pytest
python -m pytest tests/ -v
```

20 tests cover every route, the full playthrough of each game, input
validation, and regression tests for both bugs described above.

## Deployment (Render)

1. Push this repo to GitHub.
2. In Render, create a new **Web Service** from the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app` (already set in `Procfile`)
5. Render sets the `PORT` environment variable automatically; `app.py`
   reads it via `os.environ.get("PORT", 5000)` and binds to `0.0.0.0`, so
   no code changes are needed.
6. Optionally set a `SECRET_KEY` environment variable in Render's
   dashboard for stable session signing across restarts (the app
   generates a random one at startup if it's not set, which is fine for a
   portfolio demo but means sessions reset on redeploy).

## What I Learned

Building the individual projects taught me the basics — input validation,
loops, conditionals, functions, and eventually a first taste of OOP with
pygame. Putting them together into this portfolio taught me something
different: going back through my own old code carefully enough to find
real bugs (the quiz's case-sensitivity issue, the color-match duplicate
counting issue), and thinking about which parts of a terminal program can
honestly become a web feature versus which parts would need to be faked.

## Future Improvements

- Add a persistent leaderboard/high-score list for the aim trainer
- Add more questions to the quiz game and randomize their order
- Expand the adventure game's story tree with more branches
- Add a dark/light theme toggle
- Replace the in-memory random `SECRET_KEY` fallback with a required
  environment variable for production use
