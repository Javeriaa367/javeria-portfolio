CHAPTERS = [
    {
        "number": 1,
        "title": "Kivora",
        "tagline": "A full-stack AI-powered wellbeing app — Flask, database, auth, and an AI layer working as one system.",
        "route": "chapter_kivora",
        "accent": "#818CF8",
        "featured": True,
        "state_label": "Explore Original Project",
        "badge_class": "badge-pending",
        "tech": ["Flask", "scikit-learn", "SQLite"],
    },
    {
        "number": 2,
        "title": "Social Media & Mental Well-being",
        "tagline": "A real Flask ML app predicting addiction risk and wellbeing.",
        "route": "chapter_social_media",
        "accent": "#22D3EE",
        "state_label": "Live / Fully Interactive",
        "badge_class": "badge-live",
        "tech": ["Flask", "scikit-learn", "pandas"],
    },
    {
        "number": 3,
        "title": "E-commerce Spending Prediction",
        "tagline": "Predicting customer spend from behavioral data.",
        "route": "chapter_ecommerce",
        "accent": "#14B8A6",
        "state_label": "Source Recovery Pending",
        "badge_class": "badge-pending",
        "tech": ["Python", "pandas", "scikit-learn"],
    },
    {
        "number": 4,
        "title": "Python Project Book",
        "tagline": "Five small Python projects, playable in one Flask site.",
        "route": "chapter_python_book",
        "accent": "#8B5CF6",
        "state_label": "Live / Fully Interactive",
        "badge_class": "badge-live",
        "tech": ["Flask", "Python"],
    },
    {
        "number": 5,
        "title": "Smart Bank Management System",
        "tagline": "A C++/Qt OOP banking system, reimagined for the browser.",
        "route": "chapter_smart_bank",
        "accent": "#6366F1",
        "state_label": "Web Adaptation",
        "badge_class": "badge-web-adapt",
        "tech": ["C++", "Qt", "OOP"],
    },
    {
        "number": 6,
        "title": "Password Manager",
        "tagline": "Fernet-encrypted password storage — demoed with fake data only.",
        "route": "chapter_password_manager",
        "accent": "#38BDF8",
        "state_label": "Web Adaptation",
        "badge_class": "badge-web-adapt",
        "tech": ["Python", "Fernet / cryptography"],
    },
    {
        "number": 7,
        "title": "C++ Tetris — Raylib",
        "tagline": "A native C++ game, adapted for the browser.",
        "route": "chapter_tetris",
        "accent": "#A78BFA",
        "state_label": "Web Adaptation",
        "badge_class": "badge-web-adapt",
        "tech": ["C++", "Raylib"],
    },
    {
        "number": 8,
        "title": "Currency Converter",
        "tagline": "Live exchange-rate conversion, Flask-powered.",
        "route": "chapter_currency",
        "accent": "#2DD4BF",
        "state_label": "Live / Fully Interactive",
        "badge_class": "badge-live",
        "tech": ["Flask", "REST API"],
    },
    {
        "number": 9,
        "title": "Alarm Clock",
        "tagline": "A working browser clock and countdown alarm.",
        "route": "chapter_alarm",
        "accent": "#F59E0B",
        "state_label": "Live / Fully Interactive",
        "badge_class": "badge-live",
        "tech": ["Flask", "JavaScript"],
    },
    {
        "number": 10,
        "title": "Calculator",
        "tagline": "A Qt desktop calculator, rebuilt for the web.",
        "route": "chapter_calculator",
        "accent": "#7C3AED",
        "state_label": "Web Adaptation",
        "badge_class": "badge-web-adapt",
        "tech": ["C++", "Qt", "JavaScript"],
    },
]


def get_chapter(number):
    return next((c for c in CHAPTERS if c["number"] == number), None)


def prev_next(number):
    prev_c = get_chapter(number - 1) if number > 1 else None
    next_c = get_chapter(number + 1) if number < len(CHAPTERS) else None
    return prev_c, next_c
