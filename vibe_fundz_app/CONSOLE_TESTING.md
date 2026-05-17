# VIBE FUNDS - Browser Testing Console Commands

If you want to test the API directly from the browser console, use these commands:

## Open Browser Console
Press `F12` → Go to "Console" tab

## Test Commands (Copy & Paste)

### 1. Check if you're logged in
```javascript
fetch('/api/user-info').then(r => r.json()).then(d => console.log('Current user:', d))
```

### 2. Search for users
```javascript
fetch('/api/search-users?q=jane').then(r => r.json()).then(d => console.log('Search results:', d))
```

### 3. Get your transactions
```javascript
fetch('/api/transactions').then(r => r.json()).then(d => console.log('Your transactions:', d))
```

### 4. Send money (TEST COMMAND)
```javascript
fetch('/api/send-money', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    receiver_username: 'jane_smith',
    amount: 50,
    description: 'Test from console'
  })
}).then(r => r.json()).then(d => console.log('Send result:', d))
```

### 5. Get updated balance
```javascript
fetch('/api/user-info').then(r => r.json()).then(d => console.log('Your new balance:', d.balance))
```

---

## Expected Responses

### Successful Send
```json
{
  "success": true,
  "message": "Money sent successfully"
}
```

### User Not Found Error
```json
{
  "success": false,
  "message": "Recipient username not found"
}
```

### Insufficient Balance
```json
{
  "success": false,
  "message": "Insufficient balance"
}
```

### If Not Logged In
```json
(You'll be redirected to login)
```

---

## Troubleshooting from Console

### Check Server Connection
```javascript
console.log(location.origin)  // Should show http://localhost:5000
```

### Check Session
```javascript
fetch('/api/user-info')
  .then(r => {
    console.log('Status:', r.status);
    return r.json();
  })
  .then(d => console.log('Response:', d))
```

### Monitor All Network Requests
1. Go to Console
2. Go to "Network" tab
3. Perform an action (send money, etc)
4. Check requests and responses
