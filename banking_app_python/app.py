from flask import Flask, send_from_directory, jsonify, request, session, redirect, url_for
import os
import json
from datetime import datetime
import secrets

BASE_DIR = os.path.dirname(__file__)
DATA_FILE = os.path.join(BASE_DIR, 'mock_data.json')

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = os.environ.get('SECRET_KEY') or secrets.token_hex(16)

# --- Data helpers ---
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    # default mock data
    data = {
        'users': {
            'john_smith': {
                'username': 'john_smith',
                'full_name': 'John Smith',
                'email': 'john@example.com',
                'password': 'password123',
                'balance': 5000.0
            },
            'sarah_jones': {
                'username': 'sarah_jones',
                'full_name': 'Sarah Jones',
                'email': 'sarah@example.com',
                'password': 'password123',
                'balance': 3500.0
            }
        },
        'transactions': []
    }
    save_data(data)
    return data


def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)


data = load_data()

# --- Static site ---
@app.route('/')
def index():
    return send_from_directory('templates', 'index.html')

@app.route('/<path:filename>')
def static_files(filename):
    # serve css/js inside static and template html
    if filename.startswith('static/'):
        return send_from_directory('.', filename)
    return send_from_directory('templates', filename)

# --- API endpoints (mock) ---
@app.route('/api/signup', methods=['POST'])
def api_signup():
    payload = request.json or {}
    username = payload.get('username','').strip()
    full_name = payload.get('full_name','').strip()
    email = payload.get('email','').strip()
    password = payload.get('password','').strip()

    if not all([username, full_name, email, password]):
        return jsonify({'error':'missing_fields'}), 400
    if username in data['users']:
        return jsonify({'error':'username_taken'}), 400

    data['users'][username] = {
        'username': username,
        'full_name': full_name,
        'email': email,
        'password': password,
        'balance': 1000.0
    }
    save_data(data)
    return jsonify({'ok':True, 'user': data['users'][username]})

@app.route('/api/login', methods=['POST'])
def api_login():
    payload = request.json or {}
    username = payload.get('username','').strip()
    password = payload.get('password','').strip()
    user = data['users'].get(username)
    if not user or user.get('password') != password:
        return jsonify({'error':'invalid_credentials'}), 401
    session['username'] = username
    return jsonify({'ok':True, 'user': user})

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.pop('username', None)
    return jsonify({'ok':True})

@app.route('/api/send', methods=['POST'])
def api_send():
    if 'username' not in session:
        return jsonify({'error':'not_authenticated'}), 401
    payload = request.json or {}
    recipient = payload.get('recipient','').strip()
    amount = payload.get('amount')
    note = payload.get('note','')

    try:
        amount = float(amount)
    except Exception:
        return jsonify({'error':'invalid_amount'}), 400

    sender = session['username']
    if recipient not in data['users']:
        return jsonify({'error':'recipient_not_found'}), 404
    if recipient == sender:
        return jsonify({'error':'cannot_send_self'}), 400
    if amount <= 0 or amount > data['users'][sender]['balance']:
        return jsonify({'error':'insufficient_funds'}), 400

    data['users'][sender]['balance'] -= amount
    data['users'][recipient]['balance'] += amount
    tx = {
        'id': len(data['transactions'])+1,
        'from': sender,
        'to': recipient,
        'amount': amount,
        'note': note,
        'timestamp': datetime.utcnow().isoformat()
    }
    data['transactions'].append(tx)
    save_data(data)
    return jsonify({'ok':True, 'transaction': tx})

@app.route('/api/transactions')
def api_transactions():
    if 'username' not in session:
        return jsonify({'error':'not_authenticated'}), 401
    username = session['username']
    user_txs = [t for t in data['transactions'] if t['from']==username or t['to']==username]
    return jsonify({'transactions': user_txs})

# --- Run ---
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
