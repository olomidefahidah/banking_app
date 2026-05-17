# VIBE FUNDS (mock)

This is a small professional-looking mock banking app (VIBE FUNDS). It includes a pure frontend (HTML/CSS/JS) and a minimal Flask backend that serves mock data and implements sign-up, send, and balance endpoints.

Run locally:

1. Create a Python venv and install dependencies

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. From the `vibe_funds/banking app` folder run:

```bash
python app.py
```

3. Open `http://localhost:5000` in your browser.

Hosting options (free):

- Render.com: Create a new Web Service (Python) and point to this repo; set the start command `python "banking app/app.py"` and Render will provide a public URL.
- Railway.app or Replit also support quick Python deploys.
- If you only want the static site, you can host `index.html` on GitHub Pages or Netlify.

If you want, I can prepare a GitHub repo and show step-by-step deploy commands for Render or GitHub Pages.
