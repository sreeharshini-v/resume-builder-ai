# AI Resume Builder

A full-stack resume builder built with Flask, SQLite, HTML, CSS and JavaScript. It supports accounts, saved resumes, AI-assisted writing and PDF export.

## Requirements
- Python 3.10+
- pip
- An OpenAI API key for live AI writing (the rest of the app works without one)

## Setup (Windows PowerShell)

```powershell
cd AI_Resume_Builder
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configure
Open `.env` and set:
- `SECRET_KEY` to a long random secret
- `OPENAI_API_KEY` to your API key

Keep `.env` private. Never upload it to GitHub.

## Run

```powershell
python app.py
```

Open http://127.0.0.1:5000

Register an account, create a resume, save it, preview it and download the PDF.

## Notes
- AI writing uses `gpt-4o-mini` through the OpenAI Python SDK.
- If no API key is configured, the AI endpoint returns a setup reminder rather than making a paid API call.
- AI suggestions can be inaccurate. Review all details and never include achievements or qualifications that are not true.
- This is a learning/demo project. Before public deployment, add CSRF protection, rate limiting, secure cookie settings, production database migrations, robust validation, and HTTPS.
