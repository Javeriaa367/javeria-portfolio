# Javeria Amjad Malik — Project Book

An interactive portfolio built as one project book with ten chapters, in the
same visual/UX style as the Python Project Book chapter (dark "reading room"
aesthetic, index-card panels, chapter numbering, lamplight accent color).

## Running it

```
pip install -r requirements.txt
python app.py
```

Visit http://localhost:5000

## Architecture

- `app.py` — the main Flask app: homepage, nav pages, and 9 of the 10 chapters
- `chapters_data.py` — single source of truth for chapter metadata (used by
  the homepage grid, the Project Book index, and prev/next chapter nav)
- `subapps/python_project_book/` — the original Python Project Book Flask app,
  copied in **unmodified** and mounted at `/project-book-app` via Werkzeug's
  `DispatcherMiddleware`, so it keeps its own routes/templates/static files
  exactly as they were
- `subapps/*_source/` — original source files for the four native
  (C++/Qt/Raylib) projects, kept for honest attribution since those can't run
  in a browser as-is
- `ml/` — the real trained scikit-learn model behind Chapter 02, plus the
  training script that produced it
- `templates/chapters/` — one template per chapter

## Chapter states

- **Live / Fully Interactive** — Social Media ML, Python Project Book,
  Currency Converter, Alarm Clock
- **Web Adaptation** — Smart Bank, Password Manager, Tetris, Calculator
  (all originally native C++/Qt/Raylib apps, rebuilt in JS/Flask to run in
  a browser; each chapter says so explicitly and links to the real source)
- **Explore Original Project** — Kivora (too large/sensitive to embed live)
- **Source Recovery Pending** — E-commerce Spending Prediction (the uploaded
  prediction script was corrupted; the chapter says so rather than faking it)

## Honesty notes

- The Social Media ML chapter's accuracy (~45% on a 3-class problem) is the
  real measured number from `ml/train_social_media.py`, not polished up.
- The Password Manager demo never touches the original project's real
  `key.key` / `passwords.txt` — it runs on a fake in-memory vault only.
- The Currency Converter needs a real `EXCHANGE_RATE_API_KEY` environment
  variable to hit the live API; no key is hardcoded anywhere in this repo.
- Kivora is described accurately from its real source (routes, tests,
  requirements.txt) but not embedded live, since it needs production secrets
  (Stripe, Gemini, OAuth, an encryption key) to run safely.

## Still needs your input

- Which Kivora source copy is canonical (two existed in what was uploaded)
- Real contact links for the Contact page (currently placeholders)
- The five originally-`.rar` projects (Smart Bank, Tetris, Currency
  Converter, Alarm Clock, Calculator) were uploaded as `.zip` and are now
  fully wired in — nothing left blocked there
