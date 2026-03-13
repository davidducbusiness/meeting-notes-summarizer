# AI Meeting Notes Summarizer

Paste any meeting transcript → get a structured summary with decisions, action items, and key topics. Powered by Claude API.

**Live demo:** _(add URL after deploy)_

---

## Run Locally

**1. Install dependencies**
```bash
cd app
pip install -r ../requirements.txt
```

**2. Set your API key**
```bash
export ANTHROPIC_API_KEY=your_key_here
```

**3. Start the server**
```bash
uvicorn main:app --reload
```

**4. Open your browser**
```
http://localhost:8000
```

---

## Deploy to Railway

1. Push this folder to a GitHub repo
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Add environment variable: `ANTHROPIC_API_KEY=your_key`
4. Railway auto-detects Python — set start command to:
   ```
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```
5. Done — Railway gives you a public URL

---

## Stack
- **Backend:** Python + FastAPI + Anthropic SDK
- **Model:** claude-haiku (fast, cost-efficient)
- **Frontend:** Single-page HTML/CSS/JS (no framework)
- **Hosting:** Railway (or any platform that runs Python)

---

## Project Structure
```
meeting-notes-summarizer/
├── app/
│   ├── main.py          # FastAPI backend + Claude API call
│   └── static/
│       └── index.html   # Frontend (served by FastAPI)
├── requirements.txt
└── README.md
```
