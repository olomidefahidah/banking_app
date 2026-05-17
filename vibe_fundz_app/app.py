from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from datetime import datetime
from functools import wraps
import json

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'vibe_funds_secret_2024_secure_key_dev')

# Database configuration
DATABASE = os.environ.get('DATABASE_URL', 'vibefunds.db')
if DATABASE.startswith('sqlite:///'):
    DATABASE = DATABASE.replace('sqlite:///', '')

# Production mode
app.config['ENV'] = os.environ.get('FLASK_ENV', 'development')
app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', False)

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables"""
    conn = get_db_connection()
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT UNIQUE NOT NULL,
                  email TEXT UNIQUE NOT NULL,
                  password TEXT NOT NULL,
                  balance REAL DEFAULT 5000.00,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Transactions table
    c.execute('''CREATE TABLE IF NOT EXISTS transactions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  sender_id INTEGER NOT NULL,
                  receiver_id INTEGER NOT NULL,
                  amount REAL NOT NULL,
                  description TEXT,
                  status TEXT DEFAULT 'completed',
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY(sender_id) REFERENCES users(id),
                  FOREIGN KEY(receiver_id) REFERENCES users(id))''')
    
    conn.commit()
    conn.close()

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Initialize database on startup
init_db()

@app.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """User signup"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        confirm_password = data.get('confirm_password', '')
        
        # Validation
        if not username or not email or not password:
            return jsonify({'success': False, 'message': 'All fields are required'}), 400
        
        if len(username) < 3:
            return jsonify({'success': False, 'message': 'Username must be at least 3 characters'}), 400
        
        if len(password) < 6:
            return jsonify({'success': False, 'message': 'Password must be at least 6 characters'}), 400
        
        if password != confirm_password:
            return jsonify({'success': False, 'message': 'Passwords do not match'}), 400
        
        try:
            conn = get_db_connection()
            c = conn.cursor()
            
            # Check if user exists
            c.execute('SELECT * FROM users WHERE username = ? OR email = ?', (username, email))
            if c.fetchone():
                return jsonify({'success': False, 'message': 'Username or email already exists'}), 400
            
            # Create new user with initial balance
            hashed_password = generate_password_hash(password)
            c.execute('INSERT INTO users (username, email, password, balance) VALUES (?, ?, ?, ?)',
                     (username, email, hashed_password, 5000.00))
            conn.commit()
            
            return jsonify({'success': True, 'message': 'Account created successfully'}), 201
            
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500
        finally:
            conn.close()
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password required'}), 400
        
        try:
            conn = get_db_connection()
            c = conn.cursor()
            c.execute('SELECT * FROM users WHERE username = ?', (username,))
            user = c.fetchone()
            conn.close()
            
            if user and check_password_hash(user['password'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                return jsonify({'success': True, 'message': 'Login successful'}), 200
            else:
                return jsonify({'success': False, 'message': 'Invalid username or password'}), 401
                
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500
    
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/user-info')
@login_required
def get_user_info():
    """Get current user info"""
    try:
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('SELECT id, username, email, balance FROM users WHERE id = ?', (session['user_id'],))
        user = c.fetchone()
        conn.close()
        
        if user:
            return jsonify({
                'id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'balance': user['balance']
            }), 200
        else:
            return jsonify({'message': 'User not found'}), 404
            
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/api/transactions')
@login_required
def get_transactions():
    """Get user transactions"""
    try:
        conn = get_db_connection()
        c = conn.cursor()
        
        # Get all transactions for this user
        c.execute('''SELECT t.id, t.sender_id, t.receiver_id, t.amount, t.description, 
                            t.status, t.created_at,
                            u1.username as sender_username,
                            u2.username as receiver_username
                     FROM transactions t
                     JOIN users u1 ON t.sender_id = u1.id
                     JOIN users u2 ON t.receiver_id = u2.id
                     WHERE t.sender_id = ? OR t.receiver_id = ?
                     ORDER BY t.created_at DESC LIMIT 50''', 
                     (session['user_id'], session['user_id']))
        
        transactions = []
        for row in c.fetchall():
            is_sent = row['sender_id'] == session['user_id']
            transactions.append({
                'id': row['id'],
                'type': 'sent' if is_sent else 'received',
                'other_user': row['receiver_username'] if is_sent else row['sender_username'],
                'amount': row['amount'],
                'description': row['description'],
                'status': row['status'],
                'date': row['created_at']
            })
        
        conn.close()
        return jsonify(transactions), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/api/send-money', methods=['POST'])
@login_required
def send_money():
    """Send money to another user"""
    try:
        data = request.get_json()
        receiver_username = data.get('receiver_username', '').strip()
        amount = data.get('amount', 0)
        description = data.get('description', '').strip()
        
        # Validation
        if not receiver_username:
            return jsonify({'success': False, 'message': 'Receiver username is required'}), 400
        
        if amount <= 0:
            return jsonify({'success': False, 'message': 'Amount must be greater than 0'}), 400
        
        if len(description) > 200:
            return jsonify({'success': False, 'message': 'Description too long'}), 400
        
        conn = get_db_connection()
        c = conn.cursor()
        
        # Get sender info
        c.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
        sender = c.fetchone()
        
        # Get receiver info
        c.execute('SELECT * FROM users WHERE username = ?', (receiver_username,))
        receiver = c.fetchone()
        
        if not receiver:
            return jsonify({'success': False, 'message': 'Recipient username not found'}), 404
        
        if sender['id'] == receiver['id']:
            return jsonify({'success': False, 'message': 'Cannot send money to yourself'}), 400
        
        if sender['balance'] < amount:
            return jsonify({'success': False, 'message': 'Insufficient balance'}), 400
        
        # Process transaction
        new_sender_balance = sender['balance'] - amount
        new_receiver_balance = receiver['balance'] + amount
        
        c.execute('UPDATE users SET balance = ? WHERE id = ?', (new_sender_balance, sender['id']))
        c.execute('UPDATE users SET balance = ? WHERE id = ?', (new_receiver_balance, receiver['id']))
        
        # Record transaction
        c.execute('''INSERT INTO transactions (sender_id, receiver_id, amount, description, status)
                     VALUES (?, ?, ?, ?, 'completed')''',
                 (sender['id'], receiver['id'], amount, description))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Money sent successfully'}), 200
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/api/search-users', methods=['GET'])
@login_required
def search_users():
    """Search for users by username"""
    try:
        query = request.args.get('q', '').strip()
        
        if not query or len(query) < 2:
            return jsonify([]), 200
        
        conn = get_db_connection()
        c = conn.cursor()
        
        c.execute('SELECT id, username FROM users WHERE username LIKE ? AND id != ? LIMIT 10',
                 (f'%{query}%', session['user_id']))
        
        users = [{'id': row['id'], 'username': row['username']} for row in c.fetchall()]
        conn.close()
        
        return jsonify(users), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'message': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'message': 'Server error'}), 500

if __name__ == '__main__':
    # Create mock users for testing (optional)
    conn = get_db_connection()
    c = conn.cursor()
    try:
        # Add demo users if they don't exist
        demo_users = [
            ('john_doe', 'john@example.com', '123456'),
            ('jane_smith', 'jane@example.com', '123456'),
            ('alex_johnson', 'alex@example.com', '123456')
        ]
        
        for username, email, password in demo_users:
            c.execute('SELECT * FROM users WHERE username = ?', (username,))
            if not c.fetchone():
                hashed_password = generate_password_hash(password)
                c.execute('INSERT INTO users (username, email, password, balance) VALUES (?, ?, ?, ?)',
                         (username, email, hashed_password, 5000.00))
        conn.commit()
    except:
        pass
    finally:
        conn.close()
    
    # Use development mode settings
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=debug_mode, host='0.0.0.0', port=port, threaded=True)
