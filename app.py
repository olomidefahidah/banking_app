from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import json
import os
from datetime import datetime
import secrets

app = Flask(__name__)

# Production-ready configuration
app.secret_key = os.environ.get('SECRET_KEY') or secrets.token_hex(16)
app.config['DEBUG'] = os.environ.get('FLASK_ENV') == 'development'

# Mock data storage
DATA_FILE = 'mock_data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return get_default_data()

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_default_data():
    return {
        'users': {
            'john_smith': {
                'username': 'john_smith',
                'full_name': 'John Smith',
                'email': 'john@example.com',
                'password': 'password123',
                'balance': 5000.00
            },
            'sarah_jones': {
                'username': 'sarah_jones',
                'full_name': 'Sarah Jones',
                'email': 'sarah@example.com',
                'password': 'password123',
                'balance': 3500.00
            },
            'mike_wilson': {
                'username': 'mike_wilson',
                'full_name': 'Mike Wilson',
                'email': 'mike@example.com',
                'password': 'password123',
                'balance': 8200.00
            },
            'emma_davis': {
                'username': 'emma_davis',
                'full_name': 'Emma Davis',
                'email': 'emma@example.com',
                'password': 'password123',
                'balance': 4100.00
            }
        },
        'transactions': [
            {
                'id': 1,
                'from_user': 'john_smith',
                'to_user': 'sarah_jones',
                'amount': 150.00,
                'note': 'Dinner payment',
                'timestamp': datetime.now().isoformat(),
                'type': 'sent'
            },
            {
                'id': 2,
                'from_user': 'mike_wilson',
                'to_user': 'john_smith',
                'amount': 200.00,
                'note': 'Concert tickets',
                'timestamp': datetime.now().isoformat(),
                'type': 'received'
            },
            {
                'id': 3,
                'from_user': 'sarah_jones',
                'to_user': 'emma_davis',
                'amount': 75.00,
                'note': 'Coffee',
                'timestamp': datetime.now().isoformat(),
                'type': 'sent'
            }
        ]
    }

# Load initial data
data = load_data()

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if not username or not password:
            flash('Please enter both username and password.', 'error')
            return redirect(url_for('login'))

        user = data['users'].get(username)
        if not user or user['password'] != password:
            flash('Invalid username or password.', 'error')
            return redirect(url_for('login'))

        session['username'] = username
        return redirect(url_for('dashboard'))

    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        full_name = request.form.get('full_name', '').strip()
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        if not all([full_name, username, email, password]):
            flash('Please fill in all fields.', 'error')
            return redirect(url_for('signup'))

        if len(username) < 3:
            flash('Username must be at least 3 characters long.', 'error')
            return redirect(url_for('signup'))

        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'error')
            return redirect(url_for('signup'))

        if '@' not in email:
            flash('Please enter a valid email address.', 'error')
            return redirect(url_for('signup'))

        if username in data['users']:
            flash('Username already taken. Please choose another.', 'error')
            return redirect(url_for('signup'))

        if any(user['email'] == email for user in data['users'].values()):
            flash('Email already registered. Please use another.', 'error')
            return redirect(url_for('signup'))

        data['users'][username] = {
            'username': username,
            'full_name': full_name,
            'email': email,
            'password': password,
            'balance': 1000.00
        }
        save_data(data)

        session['username'] = username
        flash('Account created successfully! Welcome to VIBE FUNDS.', 'success')
        return redirect(url_for('dashboard'))

    return render_template('signup.html')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    user = data['users'][username]

    # Get user's transactions
    user_transactions = [
        t for t in data['transactions']
        if t['from_user'] == username or t['to_user'] == username
    ]
    user_transactions.sort(key=lambda x: x['timestamp'], reverse=True)

    # Calculate statistics
    total_sent = sum(
        t['amount'] for t in user_transactions
        if t['from_user'] == username and t['type'] == 'sent'
    )
    total_received = sum(
        t['amount'] for t in user_transactions
        if t['to_user'] == username and t['type'] == 'received'
    )

    return render_template('dashboard.html',
                         user=user,
                         transactions=user_transactions[:5],  # Recent transactions
                         total_sent=total_sent,
                         total_received=total_received,
                         transaction_count=len(user_transactions))

@app.route('/send', methods=['GET', 'POST'])
def send():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    user = data['users'][username]

    if request.method == 'POST':
        recipient_username = request.form.get('recipient_username', '').strip()
        amount = request.form.get('amount', '').strip()
        note = request.form.get('note', '').strip()

        try:
            amount = float(amount)
        except ValueError:
            flash('Please enter a valid amount.', 'error')
            return redirect(url_for('send'))

        if not recipient_username:
            flash('Please enter recipient\'s username.', 'error')
            return redirect(url_for('send'))

        if recipient_username not in data['users']:
            flash('Recipient username not found.', 'error')
            return redirect(url_for('send'))

        if recipient_username == username:
            flash('You cannot send money to yourself.', 'error')
            return redirect(url_for('send'))

        if amount <= 0:
            flash('Please enter a valid amount.', 'error')
            return redirect(url_for('send'))

        if amount > user['balance']:
            flash('Insufficient balance. Please check your available funds.', 'error')
            return redirect(url_for('send'))

        # Process transaction
        user['balance'] -= amount
        data['users'][recipient_username]['balance'] += amount

        transaction = {
            'id': len(data['transactions']) + 1,
            'from_user': username,
            'to_user': recipient_username,
            'amount': amount,
            'note': note or 'Money transfer',
            'timestamp': datetime.now().isoformat(),
            'type': 'sent'
        }
        data['transactions'].append(transaction)
        save_data(data)

        flash(f'Successfully sent ${amount:.2f} to {data["users"][recipient_username]["full_name"]}', 'success')
        return redirect(url_for('dashboard'))

    return render_template('send.html', user=user)

@app.route('/receive', methods=['GET', 'POST'])
def receive():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    user = data['users'][username]

    if request.method == 'POST':
        requester_username = request.form.get('requester_username', '').strip()
        amount = request.form.get('amount', '').strip()
        reason = request.form.get('reason', '').strip()

        try:
            amount = float(amount)
        except ValueError:
            flash('Please enter a valid amount.', 'error')
            return redirect(url_for('receive'))

        if not requester_username:
            flash('Please enter username of person to request from.', 'error')
            return redirect(url_for('receive'))

        if requester_username not in data['users']:
            flash('User not found.', 'error')
            return redirect(url_for('receive'))

        if requester_username == username:
            flash('You cannot request money from yourself.', 'error')
            return redirect(url_for('receive'))

        if amount <= 0:
            flash('Please enter a valid amount.', 'error')
            return redirect(url_for('receive'))

        flash(f'Request sent to {data["users"][requester_username]["full_name"]} for ${amount:.2f}', 'success')
        return redirect(url_for('dashboard'))

    return render_template('receive.html', user=user)

@app.route('/transactions')
def transactions():
    if 'username' not in session:
        return redirect(url_for('login'))

    username = session['username']
    user = data['users'][username]

    # Get all user's transactions
    user_transactions = [
        t for t in data['transactions']
        if t['from_user'] == username or t['to_user'] == username
    ]
    user_transactions.sort(key=lambda x: x['timestamp'], reverse=True)

    return render_template('transactions.html', user=user, transactions=user_transactions)

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('index'))

@app.route('/api/users/search')
def search_users():
    if 'username' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    query = request.args.get('q', '').strip().lower()
    current_user = session['username']

    if not query:
        return jsonify([])

    # Find matching users (excluding current user)
    matches = []
    for username, user_data in data['users'].items():
        if username != current_user and (
            query in username.lower() or
            query in user_data['full_name'].lower()
        ):
            matches.append({
                'username': username,
                'full_name': user_data['full_name']
            })

    return jsonify(matches[:5])  # Limit to 5 results

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=app.config['DEBUG'])