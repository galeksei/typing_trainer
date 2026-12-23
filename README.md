# Клавиатура — Russian Typing Trainer (ЙЦУКЕН)

A local web application with a Python/FastAPI backend and SQLite storage for learning touch typing on the standard Russian **ЙЦУКЕН** keyboard layout—from the home row to full-keyboard fluency.

## Features

- **15 Progressive Lessons (5 Stages)**
  1. **Home Row (`Основной ряд`)**: `А О В Л` → `Ф Ы Д Ж` → `П Р Э`
  2. **Top Row (`Верхний ряд`)**: `К Е Н Г` → `У Ш Ц Щ` → `Й З Х Ъ`
  3. **Bottom Row & `Ё` (`Нижний ряд и Ё`)**: `М И Т Ь` → `С Б Ч Ю` → `Я Ё` (all 33 Cyrillic letters)
  4. **Capitals, Punctuation & Numbers**: Opposite-hand `Shift`, `. , ! ? - : ;`, `0–9 № % ( ) "`
  5. **Full Keyboard Mastery**: High-frequency Russian words, proverbs (`Пословицы`), and full paragraphs
- **Graduating Rhythm Exam (`⚡ Exam`) at the End of Every Lesson**:
  - Race a live **Beat Ghost** synced to the lesson's target WPM (`15 WPM` on Lesson 1 up to `32 WPM` on Lesson 15) with a pulsing 4-beat Web Audio metronome and combo streak multiplier (`x2`, `x3`, `x4 FEVER!`).
  - **Hearts / Error Budget**: Each mistake shatters a heart (4 mistakes allowed on Lessons 1–6, 3 on Lessons 7–15). Run out of hearts or let the Beat Ghost cross the finish line first and you fail the exam and retry.
  - **Star Graduation Tiers & Multi-Profile Leaderboard**: Passing graduates the lesson and awards **1–3 stars** based on WPM, error count, and accuracy. At the end of every exam, a per-lesson **Exam Leaderboard** ranks all profiles' best passing runs (`🥇 🥈 🥉`).
- **Native OS Russian Input + Automatic Layout Mismatch Detection**: Uses your system's Russian layout, and immediately detects if your OS keyboard is still set to English/non-Russian—prompting you to switch without penalizing your accuracy.
- **Multiple Named Profiles & Automatic Resume**: Switch between named profiles (no passwords). Your exact lesson, exercise checkpoint, stars, best WPM/accuracy, session history, and per-key error stats persist locally in SQLite (`data/typing_trainer.db`).
- **Interactive Finger-Guided ЙЦУКЕН Keyboard**: Finger color-coding, next-key + opposite-hand Shift highlight, optional subtle Latin keycap hints (helpful on English physical keyboards), and toggleable audio feedback.
- **Weak Keys Drill & Custom Text Mode**: Auto-generates drills targeting your highest-error Russian letters, plus a free-typing mode for pasting any Russian text.

## Quick Start

```bash
# 1. Activate the virtual environment
source .venv/bin/activate

# 2. Run the app
python run.py
```

Then open **http://127.0.0.1:8000** in your browser.

To run on a custom host/port:
```bash
HOST=0.0.0.0 PORT=8080 python run.py
```

## Running Tests

```bash
.venv/bin/pytest -v
```

## Project Layout

- `content/ru_jcuken/` — Data-driven Russian ЙЦУКЕН language pack (`meta.yaml`, `stages.yaml`, `word_bank.txt`, and per-lesson YAML files under `lessons/`), structured so additional language/layout packs can be added cleanly.
- `backend/` — FastAPI server (`main.py`), SQLite layer (`database.py`), and modular curriculum loader/drills (`curriculum/`).
- `frontend/` — Offline-ready single-page web UI (`index.html`, `styles.css`, `app.js`).

## Switching to Russian Keyboard Layout

- **Linux (GNOME / KDE)**: `Super + Space` (add Russian in *Settings → Keyboard → Input Sources*)
- **Windows**: `Win + Space` or `Alt + Shift`
- **macOS**: `⌘ + Space` or `Fn / 🌐` (add Russian – PC in *System Settings → Keyboard → Input Sources*)

## Contributing

Contributions are welcome! All changes go through Pull Requests against `main`. See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup, testing commands, and curriculum guidelines.

## License

This project is licensed under the [MIT License](LICENSE).
