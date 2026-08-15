import os
import json
import base64
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.middleware.dispatcher import DispatcherMiddleware

from chapters_data import CHAPTERS, get_chapter, prev_next

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-key-change-in-production")

BASE_DIR = os.path.dirname(__file__)


@app.context_processor
def inject_chapters():
    return {"chapters": CHAPTERS}


# ---------------------------------------------------------------- core pages
@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/skills")
def skills():
    return render_template("skills.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/project-book")
def chapters():
    return render_template("chapters.html")


def chapter_ctx(number):
    ch = get_chapter(number)
    prev_c, next_c = prev_next(number)
    return {"chapter": ch, "prev_chapter": prev_c, "next_chapter": next_c}


# ---------------------------------------------------------- 01 · Kivora
@app.route("/project-book/kivora")
def chapter_kivora():
    return render_template("chapters/kivora.html", **chapter_ctx(1))


# --------------------------------------------------- 02 · Social Media ML
SOCIAL_FIELDS = [
    ("Daily_Usage_Hours", "Daily usage (hours)", "0.1", 0, 24),
    ("Platforms_Used_Count", "Platforms used", "1", 0, 15),
    ("Posts_Per_Week", "Posts per week", "1", 0, 100),
    ("Notifications_Per_Day", "Notifications per day", "1", 0, 500),
    ("FOMO_Score", "FOMO score (0-10)", "0.1", 0, 10),
    ("Social_Comparison_Score", "Social comparison score (0-10)", "0.1", 0, 10),
    ("Validation_Seeking_Score", "Validation seeking score (0-10)", "0.1", 0, 10),
    ("Scroll_Without_Purpose", "Aimless scrolling score (0-10)", "0.1", 0, 10),
    ("Sleep_Hours", "Sleep (hours)", "0.1", 0, 14),
    ("Physical_Activity_Hrs_Week", "Physical activity (hrs/week)", "0.1", 0, 40),
]

_social_model = None
_social_encoder = None
_social_meta = None


def load_social_model():
    global _social_model, _social_encoder, _social_meta
    if _social_model is None:
        import joblib

        ml_dir = os.path.join(BASE_DIR, "ml")
        _social_model = joblib.load(os.path.join(ml_dir, "addiction_model.joblib"))
        _social_encoder = joblib.load(os.path.join(ml_dir, "addiction_label_encoder.joblib"))
        with open(os.path.join(ml_dir, "model_meta.json")) as f:
            _social_meta = json.load(f)
    return _social_model, _social_encoder, _social_meta


@app.route("/project-book/social-media-ml", methods=["GET", "POST"])
def chapter_social_media():
    model, encoder, meta = load_social_model()
    prediction = None
    if request.method == "POST":
        try:
            import pandas as pd

            keys = [k for k, *_ in SOCIAL_FIELDS]
            row = pd.DataFrame([[float(request.form[k]) for k in keys]], columns=keys)
            pred_idx = model.predict(row)[0]
            prediction = encoder.inverse_transform([pred_idx])[0]
        except Exception:
            prediction = "Could not compute — check the values entered."
    ctx = chapter_ctx(2)
    ctx.update(fields=SOCIAL_FIELDS, prediction=prediction, meta=meta)
    return render_template("chapters/social_media.html", **ctx)


# --------------------------------------------------------- 03 · E-commerce
@app.route("/project-book/ecommerce")
def chapter_ecommerce():
    return render_template("chapters/ecommerce.html", **chapter_ctx(3))


# ------------------------------------------------- 04 · Python Project Book
@app.route("/project-book/python-project-book")
def chapter_python_book():
    return redirect("/project-book-app/")


# --------------------------------------------------------- 05 · Smart Bank
_bank_accounts = []
_bank_next_id = 1


@app.route("/project-book/smart-bank", methods=["GET", "POST"])
def chapter_smart_bank():
    global _bank_next_id
    message = None
    if request.method == "POST":
        action = request.form.get("action")
        if action == "create":
            name = request.form.get("name", "").strip()
            try:
                balance = float(request.form.get("balance", 0))
            except ValueError:
                balance = 0.0
            if name:
                _bank_accounts.append({"id": _bank_next_id, "name": name, "balance": balance})
                message = f"Account #{_bank_next_id} created for {name}."
                _bank_next_id += 1
        elif action == "transact":
            try:
                acc_id = int(request.form.get("acc_id"))
                amount = float(request.form.get("amount", 0))
            except (TypeError, ValueError):
                acc_id, amount = None, 0
            acc = next((a for a in _bank_accounts if a["id"] == acc_id), None)
            if acc:
                if amount < 0 and abs(amount) > acc["balance"]:
                    message = "Insufficient funds for that withdrawal."
                else:
                    acc["balance"] += amount
                    message = f"Applied {amount:+.2f} to account #{acc_id}. New balance: ${acc['balance']:.2f}"
    ctx = chapter_ctx(5)
    ctx.update(accounts=_bank_accounts, message=message)
    return render_template("chapters/smart_bank.html", **ctx)


# --------------------------------------------------- 06 · Password Manager
try:
    from cryptography.fernet import Fernet
    _demo_key = Fernet.generate_key()
    _fernet = Fernet(_demo_key)
except Exception:
    _fernet = None

_demo_vault = []


@app.route("/project-book/password-manager", methods=["GET", "POST"])
def chapter_password_manager():
    added = None
    if request.method == "POST" and _fernet:
        site = request.form.get("site", "")
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        token = _fernet.encrypt(password.encode()).decode()
        entry = {"site": site, "username": username, "token": token}
        _demo_vault.append(entry)
        added = entry
    ctx = chapter_ctx(6)
    ctx.update(added=added, vault=_demo_vault)
    return render_template("chapters/password_manager.html", **ctx)


# -------------------------------------------------------------- 07 · Tetris
@app.route("/project-book/tetris")
def chapter_tetris():
    return render_template("chapters/tetris.html", **chapter_ctx(7))


# --------------------------------------------------- 08 · Currency Converter
@app.route("/project-book/currency-converter", methods=["GET", "POST"])
def chapter_currency():
    result = None
    if request.method == "POST":
        api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
        amount = request.form.get("amount", "0")
        from_cur = request.form.get("from_cur", "USD").upper()
        to_cur = request.form.get("to_cur", "EUR").upper()
        if not api_key:
            result = ("No EXCHANGE_RATE_API_KEY configured on this server, so I can't "
                       "reach the live rate API right now — set that environment "
                       "variable to enable real conversions.")
        else:
            try:
                import requests

                amt = float(amount)
                url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_cur}"
                resp = requests.get(url, timeout=6)
                resp.raise_for_status()
                rates = resp.json().get("conversion_rates", {})
                if to_cur not in rates:
                    result = f"Unknown currency code: {to_cur}"
                else:
                    converted = amt * rates[to_cur]
                    result = f"{amt} {from_cur} = {converted:.2f} {to_cur}"
            except Exception as e:
                result = f"Conversion failed: {e}"
    return render_template("chapters/currency.html", result=result, **chapter_ctx(8))


# -------------------------------------------------------------- 09 · Alarm
@app.route("/project-book/alarm-clock")
def chapter_alarm():
    return render_template("chapters/alarm.html", **chapter_ctx(9))


# ---------------------------------------------------------- 10 · Calculator
@app.route("/project-book/calculator")
def chapter_calculator():
    return render_template("chapters/calculator.html", **chapter_ctx(10))


# ---------------------------------------------------------------- error page
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


# --------------------------- mount the untouched Python Project Book app --
import importlib.util

import sys

ppb_app_path = os.path.join(BASE_DIR, "subapps", "python_project_book", "app.py")
spec = importlib.util.spec_from_file_location("python_project_book_app", ppb_app_path)
ppb_module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ppb_module  # so Flask(__name__) inside it resolves root_path correctly
spec.loader.exec_module(ppb_module)
ppb_flask_app = ppb_module.app

application = DispatcherMiddleware(app, {
    "/project-book-app": ppb_flask_app,
})

if __name__ == "__main__":
    from werkzeug.serving import run_simple
    port = int(os.environ.get("PORT", 5000))
    run_simple("0.0.0.0", port, application, use_reloader=True, use_debugger=True)
