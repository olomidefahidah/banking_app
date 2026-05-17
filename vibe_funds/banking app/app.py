from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import json, os, time

DATA_FILE = os.path.join(os.path.dirname(__file__), 'mock_data.json')

def load_data():
    if not os.path.exists(DATA_FILE):
        return {'users':{},'tx':{}}
    with open(DATA_FILE,'r') as f:
        return json.load(f)

def save_data(d):
    with open(DATA_FILE,'w') as f:
        json.dump(d,f,indent=2)

app = Flask(__name__, static_folder='..', static_url_path='')
CORS(app)

@app.route('/')
def root():
    return app.send_static_file('index.html')

@app.route('/api/signup', methods=['POST'])
def signup():
    payload = request.json or {}
    username = (payload.get('username') or '').strip()
    full_name = (payload.get('full_name') or '').strip()
    email = (payload.get('email') or '').strip()
    password = (payload.get('password') or '').strip()
    if not username or not full_name or not email or not password:
        return jsonify({'error':'full signup details required'}),400
    d = load_data()
    users = d.setdefault('users',{})
    if username in users:
        return jsonify({'error':'username already exists'}),400
    users[username] = {
        'username': username,
        'full_name': full_name,
        'email': email,
        'password': password,
        'balance': 100.0,
        'created_at': time.strftime('%Y-%m-%d %H:%M:%S')
    }
    d.setdefault('tx',{})[username] = []
    save_data(d)
    return jsonify({'user':users[username]})

@app.route('/api/balance/<username>')
def balance(username):
    d = load_data()
    u = d.get('users',{}).get(username)
    if not u:
        return jsonify({'error':'user not found'}),404
    return jsonify({'balance':u.get('balance',0)})

@app.route('/api/tx/<username>')
def tx_list(username):
    d = load_data()
    return jsonify({'tx': d.get('tx',{}).get(username,[])})

@app.route('/api/send', methods=['POST'])
def send():
    payload = request.json or {}
    frm = payload.get('from')
    to = payload.get('to')
    amt = float(payload.get('amount') or 0)
    if not frm or not to or amt<=0:
        return jsonify({'error':'invalid payload'}),400
    d = load_data()
    users = d.setdefault('users',{})
    if frm not in users:
        return jsonify({'error':'sender not found'}),404
    if to not in users:
        return jsonify({'error':'recipient not found'}),404
    if users[frm]['balance'] < amt:
        return jsonify({'error':'insufficient funds'}),400
    users[frm]['balance'] -= amt
    users[to]['balance'] += amt
    t = {'time':time.strftime('%Y-%m-%d %H:%M:%S'),'type':'debit','amount':amt,'note':f'sent to {to}'}
    d.setdefault('tx',{}).setdefault(frm,[]).append(t)
    t2 = {'time':t['time'],'type':'credit','amount':amt,'note':f'received from {frm}'}
    d.setdefault('tx',{}).setdefault(to,[]).append(t2)
    save_data(d)
    return jsonify({'ok':True})


@app.route('/api/credit', methods=['POST'])
def credit():
    payload = request.json or {}
    to = payload.get('to')
    amt = float(payload.get('amount') or 0)
    if not to or amt<=0:
        return jsonify({'error':'invalid payload'}),400
    d = load_data()
    users = d.setdefault('users',{})
    if to not in users:
        return jsonify({'error':'recipient not found'}),404
    users[to]['balance'] += amt
    t = {'time':time.strftime('%Y-%m-%d %H:%M:%S'),'type':'credit','amount':amt,'note':'manual credit'}
    d.setdefault('tx',{}).setdefault(to,[]).append(t)
    save_data(d)
    return jsonify({'ok':True})


@app.route('/api/debit', methods=['POST'])
def debit():
    payload = request.json or {}
    frm = payload.get('from')
    amt = float(payload.get('amount') or 0)
    if not frm or amt<=0:
        return jsonify({'error':'invalid payload'}),400
    d = load_data()
    users = d.setdefault('users',{})
    if frm not in users:
        return jsonify({'error':'user not found'}),404
    if users[frm]['balance'] < amt:
        return jsonify({'error':'insufficient funds'}),400
    users[frm]['balance'] -= amt
    t = {'time':time.strftime('%Y-%m-%d %H:%M:%S'),'type':'debit','amount':amt,'note':'manual debit'}
    d.setdefault('tx',{}).setdefault(frm,[]).append(t)
    save_data(d)
    return jsonify({'ok':True})

if __name__=='__main__':
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    # seed file if missing
    if not os.path.exists(DATA_FILE):
        save_data({'users':{},'tx':{}})
    app.run(host='0.0.0.0', port=5000, debug=True)
