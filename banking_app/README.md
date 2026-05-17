# VIBE FUNDS

Professional mock banking website with dashboard, balance, send, receive, and sign up / login functionality.

## Overview
- Frontend: `templates/index.html`, `static/css/styles.css`, `static/js/script.js`
- Backend: `app.py` (Flask server, mock API, session support)
- Data: `mock_data.json` (mock user balances and transactions)

## Run locally
1. Open a terminal in `banking_app`
2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Start the app:
   ```bash
   python app.py
   ```
4. Open the browser at: `http://127.0.0.1:5000`

## Deployment
For a free hosting option, use one of these services:
- Replit: create a new Python Web repl and upload this folder
- Render: connect your GitHub repo and deploy as a Web Service
- Railway: create a new project and deploy the Flask app

Once deployed, the platform will provide a public URL that can be accessed from phones and any device.

## Notes
- This project uses mock data only; there are no real transactions.
- Users send money using usernames.
- The receive feature is implemented as a money request flow.
