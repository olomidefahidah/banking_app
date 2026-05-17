from flask import Flask, render_template, jsonify, request, session
import json
import os
import secrets
from datetime import datetime

BASE_DIR = os.path.dirname(__file__)
DATA_PATH = os.path.join(BASE_DIR, 'mock_data.json')

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(24))

DEFAULT_DATA = {
    'users': {
        'mila_rose': {
            'username': 'mila_rose',
            'full_name': 'Mila Rose',
            'email': 'mila@vibefunds.com',
            'password': 'finance2026',
            'balance': 6200.00
        },
        'noah_hudson': {
            'username': 'noah_hudson',
            'full_name': 'Noah Hudson',
            'email': 'noah@vibefunds.com',
            'password': 'secure123',
            'balance': 3880.50
        }
    },
    'transactions': []
}


def load_data():
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, 'r', encoding='utf-8') as file:
            return json.load(file)
    save_data(DEFAULT_DATA)
    return DEFAULT_DATA.copy()


def save_data(data):
    with open(DATA_PATH, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=2)


data = load_data()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/profile')
def api_profile():
    username = session.get('username')
    if not username or username not in data['users']:
        return jsonify({'logged_in': False})
    return jsonify({'logged_in': True, 'user': data['users'][username]})


@app.route('/api/signup', methods=['POST'])
def api_signup():
    payload = request.json or {}
    username = payload.get('username', '').strip().lower()
    full_name = payload.get('full_name', '').strip()
    email = payload.get('email', '').strip()
    password = payload.get('password', '').strip()

    if not username or not full_name or not email or not password:
        return jsonify({'error': 'missing_fields'}), 400
    if username in data['users']:
        return jsonify({'error': 'username_taken'}), 400

    data['users'][username] = {
        'username': username,
        'full_name': full_name,
        'email': email,
        'password': password,
        'balance': 1200.00
    }
    save_data(data)
    session['username'] = username
    return jsonify({'ok': True, 'user': data['users'][username]})


@app.route('/api/login', methods=['POST'])
def api_login():
    payload = request.json or {}
    username = payload.get('username', '').strip().lower()
    password = payload.get('password', '').strip()
    user = data['users'].get(username)

    if not user or user.get('password') != password:
        return jsonify({'error': 'invalid_credentials'}), 401

    session['username'] = username
    return jsonify({'ok': True, 'user': user})


@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.pop('username', None)
    return jsonify({'ok': True})


@app.route('/api/send', methods=['POST'])
def api_send():
    if 'username' not in session:
        return jsonify({'error': 'unauthorized'}), 401

    payload = request.json or {}
    sender = session['username']
    recipient = payload.get('recipient', '').strip().lower()
    note = payload.get('note', '').strip()

    try:
        amount = float(payload.get('amount', 0))
    except (TypeError, ValueError):
        return jsonify({'error': 'invalid_amount'}), 400

    if recipient == sender:
        return jsonify({'error': 'cannot_send_self'}), 400
    if recipient not in data['users']:
        return jsonify({'error': 'recipient_not_found'}), 404
    if amount <= 0 or amount > data['users'][sender]['balance']:
        return jsonify({'error': 'insufficient_funds'}), 400

    data['users'][sender]['balance'] -= amount
    data['users'][recipient]['balance'] += amount

    transaction = {
        'id': len(data['transactions']) + 1,
        'type': 'transfer',
        'from': sender,
        'to': recipient,
        'amount': round(amount, 2),
        'note': note,
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    }
    data['transactions'].append(transaction)
    save_data(data)
    return jsonify({'ok': True, 'transaction': transaction})


@app.route('/api/request', methods=['POST'])
def api_request():
    if 'username' not in session:
        return jsonify({'error': 'unauthorized'}), 401

    payload = request.json or {}
    requester = session['username']
    sender = payload.get('sender', '').strip().lower()
    note = payload.get('note', '').strip()

    try:
        amount = float(payload.get('amount', 0))
    except (TypeError, ValueError):
        return jsonify({'error': 'invalid_amount'}), 400

    if sender == requester:
        return jsonify({'error': 'cannot_request_self'}), 400
    if sender not in data['users']:
        return jsonify({'error': 'recipient_not_found'}), 404
    if amount <= 0:
        return jsonify({'error': 'invalid_amount'}), 400

    request_record = {
        'id': len(data['transactions']) + 1,
        'type': 'request',
        'from': requester,
        'to': sender,
        'amount': round(amount, 2),
        'note': note,
        'status': 'pending',
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    }
    data['transactions'].append(request_record)
    save_data(data)
    return jsonify({'ok': True, 'request': request_record})


@app.route('/api/transactions')
def api_transactions():
    if 'username' not in session:
        return jsonify({'error': 'unauthorized'}), 401

    username = session['username']
    result = [tx for tx in data['transactions'] if tx['from'] == username or tx['to'] == username]
    return jsonify({'transactions': result})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
