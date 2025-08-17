# Customer Service Chatbot (Rule-based + Simple NLP)

A from-scratch, production-ready *starter* chatbot for Customer Service that mixes:
- **Rules** (regex/keyword intent detection & small talk)
- **Simple NLP** (TF-IDF + cosine similarity over a FAQ knowledge base)
- **Flask web UI** with a clean chat interface
- **Train script** to (re)build the FAQ vector index
- **Unit tests** for confidence

> Perfect for learning chatbot design, intent handling, fallbacks, and a light-weight retrieval flow without LLMs.

---

## Features

- ⚙️ **Hybrid engine**: Rules first, then TF-IDF FAQ retrieval as fallback.
- 📚 **Pluggable FAQ KB**: Edit `data/faqs.csv` to update knowledge.
- 🧪 **Tests**: Run `pytest` or `python -m pytest` to validate core behavior.
- 🌐 **Web UI**: Flask app with a minimal, clean chat experience.
- 🧰 **No heavy deps**: Simple scikit-learn, pandas, Flask.

---

## Project structure

```
customer-service-chatbot/
├── app.py                      # Flask web app
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── data/
│   └── faqs.csv               # Your FAQ knowledge base
├── models/                     # Vectorizer + matrix saved here (created after training)
├── scripts/
│   └── train_faq_model.py     # Build TF-IDF model from FAQs
├── src/
│   └── chatbot/
│       ├── __init__.py
│       ├── rules.py           # Rule-based intents & small talk
│       ├── faq_model.py       # TF-IDF model utilities
│       └── bot.py             # Orchestrates rules + FAQ retrieval
├── static/
│   └── style.css              # UI styles
├── templates/
│   └── index.html             # Chat front-end
└── tests/
    └── test_bot.py            # Minimal unit tests
```

---

## Quickstart

1) **Create & activate a virtualenv**
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
```

2) **Install dependencies**
```bash
pip install -r requirements.txt
```

3) **Inspect/edit FAQs**
Open `data/faqs.csv` and adjust questions/answers for your business.

4) **Train the FAQ model** (creates files under `models/`)
```bash
python scripts/train_faq_model.py
```

5) **Run the web app**
```bash
python app.py
# App will start on http://127.0.0.1:5000
```

6) **Run tests (optional)**
```bash
python -m pytest -q
```

---

## How it works

### Rules first
`src/chatbot/rules.py` contains:
- small talk (hi/hello/thanks/bye)
- escalation (`agent`, `human`)
- complaint detector
- order number extractor
- a few intent keywords (`return`, `refund`, etc.)

If a rule matches confidently, the bot answers immediately.

### FAQ retrieval next
`src/chatbot/faq_model.py` builds a TF-IDF vector for all FAQ questions.  
At runtime, user message → TF-IDF → cosine similarity against the FAQ matrix → best match.  
If similarity ≥ **0.35** (default), the answer is returned; otherwise a helpful fallback is shown.

---

## Customize

- Edit **threshold** in `src/chatbot/bot.py` (`FAQ_THRESHOLD`).
- Add new **rules/regex** to `src/chatbot/rules.py`.
- Add/modify **FAQs** in `data/faqs.csv` and re-run the train script.
- Style the UI in `static/style.css` and `templates/index.html`.

---

## GitHub: Step-by-step commands

From inside `customer-service-chatbot/`:

```bash
# 1) Initialize a new repo
git init

# 2) Add everything
git add .

# 3) First commit
git commit -m "Initial commit: rule-based + TF-IDF Customer Service Chatbot"

# 4) Create a new GitHub repo (in browser) and copy its URL (e.g., https://github.com/yourname/customer-service-chatbot.git)
# 5) Add remote
git remote add origin https://github.com/yourname/customer-service-chatbot.git

# 6) Push main branch
git branch -M main
git push -u origin main
```

> Tip: If you have 2FA, set up a GitHub Personal Access Token and use it as your password for HTTPS pushes.

---

## Deployment notes

- Works on Python 3.10+.
- For production behind a server, use `gunicorn` and a reverse proxy (nginx). Example:
  ```bash
  pip install gunicorn
  gunicorn -w 2 -b 0.0.0.0:8000 app:app
  ```

---

## License
MIT — see `LICENSE`.
