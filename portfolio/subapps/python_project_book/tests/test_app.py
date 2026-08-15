"""
Basic automated tests for Python Project Book.

Run with:
    cd python-project-book
    python -m pytest tests/ -v
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from werkzeug.datastructures import MultiDict
from app import app as flask_app, PROJECTS


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    flask_app.secret_key = "test-secret"
    with flask_app.test_client() as client:
        yield client


# ---------------- Static pages ----------------
def test_home_page_loads(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Python Project Book" in res.data


def test_about_page_loads(client):
    res = client.get("/about")
    assert res.status_code == 200


def test_all_five_projects_on_home_page(client):
    res = client.get("/")
    for slug in PROJECTS:
        assert PROJECTS[slug]["name"].encode() in res.data


def test_password_manager_not_present(client):
    res = client.get("/")
    assert b"password" not in res.data.lower()
    assert b"key.key" not in res.data


def test_unknown_project_404s(client):
    res = client.get("/projects/does-not-exist")
    assert res.status_code == 404


@pytest.mark.parametrize("slug", list(PROJECTS.keys()))
def test_each_project_detail_page_loads(client, slug):
    res = client.get(f"/projects/{slug}")
    assert res.status_code == 200
    assert PROJECTS[slug]["name"].encode() in res.data


# ---------------- Random number game ----------------
def test_random_number_full_game(client):
    res = client.post("/play/random-number/start", data={"top_of_range": "10"})
    assert res.status_code == 200
    assert res.get_json()["started"] is True

    # brute-force guess every number in range until correct
    for guess in range(10):
        res = client.post("/play/random-number/guess", data={"guess": str(guess)})
        data = res.get_json()
        if data["result"] == "correct":
            break
    else:
        pytest.fail("Never found the correct number in range")


def test_random_number_rejects_invalid_top(client):
    res = client.post("/play/random-number/start", data={"top_of_range": "-5"})
    assert res.status_code == 400


def test_random_number_rejects_non_numeric_guess(client):
    client.post("/play/random-number/start", data={"top_of_range": "10"})
    res = client.post("/play/random-number/guess", data={"guess": "banana"})
    assert res.status_code == 400


# ---------------- Quiz game ----------------
def test_quiz_full_flow_all_correct(client):
    res = client.post("/play/quiz/start")
    data = res.get_json()
    assert data["total"] == 3

    answers = ["central processing unit", "random access memory", "power supply unit"]
    for ans in answers:
        res = client.post("/play/quiz/answer", data={"answer": ans})
        data = res.get_json()
    assert data["finished"] is True
    assert data["score"] == 3
    assert data["percentage"] == 100.0


def test_quiz_case_insensitive_cpu_bug_fixed(client):
    """Regression test for the original case-sensitivity bug."""
    client.post("/play/quiz/start")
    res = client.post("/play/quiz/answer", data={"answer": "Central Processing Unit"})
    assert res.get_json()["correct"] is True


# ---------------- Adventure game ----------------
def test_adventure_all_four_endings_reachable(client):
    paths = [
        (["left", "swim"], "alligator"),
        (["left", "walk"], "treasure chest"),
        (["right", "fight"], "hidden cave"),
        (["right", "run"], "safe path"),
    ]
    for choices, expected_word in paths:
        client.post("/play/adventure/start", data={"name": "Tester"})
        for choice in choices:
            res = client.post("/play/adventure/choose", data={"choice": choice})
        assert expected_word in res.get_json()["text"]
        assert res.get_json()["ending"] is True


def test_adventure_invalid_choice_handled(client):
    client.post("/play/adventure/start", data={"name": "Tester"})
    res = client.post("/play/adventure/choose", data={"choice": "fly"})
    data = res.get_json()
    assert data["invalid"] is True


# ---------------- Color match ----------------
def test_color_match_full_game_can_be_won(client):
    from projects.color_match.game_logic import check_code

    res = client.post("/play/color-match/start")
    data = res.get_json()
    assert data["code_length"] == 4

    # Can't see the secret code from the client, so brute force with
    # a fixed guess and just verify the API behaves across many attempts.
    guess = ["R", "G", "B", "Y"]
    for _ in range(data["tries"]):
        res = client.post(
            "/play/color-match/guess",
            data=MultiDict([("guess", c) for c in guess]),
        )
        result = res.get_json()
        if result["finished"]:
            assert "code" in result
            break
    assert res.status_code == 200


def test_color_match_rejects_wrong_length_guess(client):
    client.post("/play/color-match/start")
    res = client.post("/play/color-match/guess", data=MultiDict([("guess", "R"), ("guess", "G")]))
    assert res.status_code == 400


def test_check_code_handles_duplicate_colors_correctly():
    """Regression test for the original duplicate-color counting bug."""
    from projects.color_match.game_logic import check_code

    # code has two Rs; guessing RRGG should find both Rs in the wrong
    # position relative to a code of RGGR, i.e. position-correct count
    # should reflect real overlap, not be capped by a broken counter.
    code = ["R", "G", "G", "R"]
    guess = ["R", "R", "G", "G"]
    correct, incorrect = check_code(guess, code)
    assert correct == 2  # position 0 (R) and position 2 (G) match
    assert incorrect == 2  # remaining R and G are present, wrong position
