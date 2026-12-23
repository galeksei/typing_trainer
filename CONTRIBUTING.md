# Contributing to Клавиатура (Russian Typing Trainer)

Thanks for your interest in contributing! Whether you want to fix a bug, improve the Russian ЙЦУКЕН curriculum, refine the Rhythm Mastery Exam, or polish the UI, pull requests are welcome.

## Getting Started

1. **Fork & clone the repository**
   ```bash
   git clone https://github.com/galeksei/typing_trainer.git
   cd typing_trainer
   ```

2. **Set up a Python 3.12+ virtual environment**
   ```bash
   python3 -m venv .venv
   # If python3-venv is unavailable on Ubuntu/Debian:
   # python3 -m virtualenv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Run the app locally**
   ```bash
   python run.py
   ```
   Open **http://127.0.0.1:8000** in your browser. Local SQLite data is stored in `data/typing_trainer.db` (ignored by git).

## Workflow & Pull Requests

`main` is protected—all changes must go through a Pull Request.

1. **Create a descriptive branch off `main`**
   ```bash
   git checkout main
   git pull origin main
   git checkout -b feat/your-feature-name
   ```
   Suggested prefixes: `feat/`, `fix/`, `docs/`, `refactor/`, `test/`.

2. **Make your changes**
   - **Content / Language Packs (`content/<language_layout>/`)**: Curriculum data lives outside Python code in YAML + plain-text files (`meta.yaml`, `stages.yaml`, `lessons/01_*.yaml`, `word_bank.txt`), making it easy to edit Russian lessons or add new language/layout packs later.
   - **Backend (`backend/`)**: FastAPI routes (`main.py`), SQLite persistence (`database.py`), modular curriculum loader & drills (`curriculum/`), and Pydantic schemas (`models.py`).
   - **Frontend (`frontend/`)**: Vanilla HTML/CSS/JS (`index.html`, `styles.css`, `app.js`) with zero external runtime CDN dependencies so the app works offline.
   - **Curriculum edits**: Lessons 1–9 in `content/ru_jcuken/lessons/` strictly introduce characters progressively—any new exercise or exam text in Lessons 1–9 must only use letters introduced up to that lesson (enforced by automated tests and Pydantic validation).
   - **Database changes**: Keep SQLite schema changes backwards-compatible with safe migrations (`PRAGMA table_info` / `ALTER TABLE`) so existing user progress is preserved.

3. **Run checks before committing**
   ```bash
   # Backend & curriculum test suite
   .venv/bin/pytest -v

   # Frontend JavaScript syntax check (if Node.js is installed)
   node --check frontend/app.js
   ```

4. **Commit, push, and open a Pull Request**
   ```bash
   git add <files>
   git commit -m "Clear, concise summary of your change"
   git push -u origin feat/your-feature-name
   ```
   Open a Pull Request against `main` describing:
   - What changed and why
   - How you tested it (including screenshots/notes for UI changes)

## Reporting Issues

If you run into a bug (e.g., OS keyboard layout edge cases, exam timing issues, or Russian typography/wording fixes), please open an issue with your OS, browser, and steps to reproduce.

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
