# Yoga Asana (Flask)

A simple Flask app that generates yoga asana information using Google GenAI and shows images/videos from the `static/` folder.

## Local setup

```bash
python -m venv venv
venv\Scripts\activate  # on Windows
pip install -r requirements.txt
set GOOGLE_GENAI_API_KEY=YOUR_KEY_HERE  # PowerShell: $env:GOOGLE_GENAI_API_KEY="YOUR_KEY_HERE"
python app.py
```

App runs on http://localhost:5000

## Environment variables
- `GOOGLE_GENAI_API_KEY` (required)

## Deploy to Render
1. Push this repo to GitHub.
2. Create a new Web Service on Render.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Environment → add `GOOGLE_GENAI_API_KEY` with your key.
6. Python version is set via `runtime.txt`.

## Deploy via Heroku (optional)
```bash
heroku create
heroku config:set GOOGLE_GENAI_API_KEY=YOUR_KEY
git push heroku main
```
