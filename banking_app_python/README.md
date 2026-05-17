VIBE FUNDS - Simple Flask + Static Demo

This is a minimal Flask server that serves a professional-looking static front-end (HTML/CSS/JS) and provides mock API endpoints for signup, login, send, and transactions.

Run locally:

```bash
cd "C:\Users\DELL\Documents\banking app\banking_app_python"
python -m pip install -r requirements.txt
python app.py
```

Open: http://127.0.0.1:5000

To deploy:
- Push this folder to GitHub
- Use Render (connect repo, create Web Service) or Railway
- Set environment variable `SECRET_KEY`

Files:
- `app.py` - Flask server
- `templates/index.html` - Static front-end
- `static/css/styles.css` - Styles
- `static/js/script.js` - Front-end logic
- `mock_data.json` - Data (auto-created)
- `render.yaml` - Render config
