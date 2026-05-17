// ==================== APPLICATION STATE ====================
let currentUser = null;
let users = {};
let transactions = [];

// ==================== INITIALIZATION ====================
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

function initializeApp() {
    loadDataFromStorage();
    setupEventListeners();
    checkAuthStatus();
}

function setupEventListeners() {
    // Prevent form submissions on enter for better UX
    document.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA') {
            e.preventDefault();
        }
    });
}

// ==================== LOCAL STORAGE ====================
function saveDataToStorage() {
    localStorage.setItem('vibeFundsUsers', JSON.stringify(users));
    localStorage.setItem('vibeFundsTransactions', JSON.stringify(transactions));
    if (currentUser) {
        localStorage.setItem('vibeFundsCurrentUser', JSON.stringify(currentUser));
    }
}

function loadDataFromStorage() {
    const storedUsers = localStorage.getItem('vibeFundsUsers');
    const storedTransactions = localStorage.getItem('vibeFundsTransactions');
    const storedCurrentUser = localStorage.getItem('vibeFundsCurrentUser');

    users = storedUsers ? JSON.parse(storedUsers) : {};
    transactions = storedTransactions ? JSON.parse(storedTransactions) : [];
    currentUser = storedCurrentUser ? JSON.parse(storedCurrentUser) : null;

    // Initialize with mock data if empty
    if (Object.keys(users).length === 0) {
        initializeMockData();
    }
}

function initializeMockData() {
    users = {
        'john_smith': {
            username: 'john_smith',
            accountNumber: '1001234567',
            fullName: 'John Smith',
            email: 'john@example.com',
            password: 'password123', // Mock - never do this in production
            balance: 5000
        },
        'sarah_jones': {
            username: 'sarah_jones',
            accountNumber: '1002345678',
            fullName: 'Sarah Jones',
            email: 'sarah@example.com',
            password: 'password123',
            balance: 3500
        },
        'mike_wilson': {
            username: 'mike_wilson',
            accountNumber: '1003456789',
            fullName: 'Mike Wilson',
            email: 'mike@example.com',
            password: 'password123',
            balance: 8200
        },
        'emma_davis': {
            username: 'emma_davis',
            accountNumber: '1004567890',
            fullName: 'Emma Davis',
            email: 'emma@example.com',
            password: 'password123',
            balance: 4100
        }
    };

    transactions = [
        {
            id: 1,
            from: 'john_smith',
            to: 'sarah_jones',
            amount: 150,
            note: 'Dinner payment',
            timestamp: Date.now() - 86400000 * 2,
            type: 'sent'
        },
        {
            id: 2,
            from: 'mike_wilson',
            to: 'john_smith',
            amount: 200,
            note: 'Concert tickets',
            timestamp: Date.now() - 86400000,
            type: 'received'
        },
        {
            id: 3,
            from: 'sarah_jones',
            to: 'emma_davis',
            amount: 75,
            note: 'Coffee',
            timestamp: Date.now() - 3600000 * 5,
            type: 'sent'
        }
    ];

    saveDataToStorage();
}

// ==================== AUTHENTICATION ====================
function checkAuthStatus() {
    if (currentUser) {
        showAppInterface();
        updateDashboard();
    } else {
        showAuthInterface();
    }
}

function toggleAuthForms() {
    const loginForm = document.getElementById('loginForm');
    const signupForm = document.getElementById('signupForm');

    loginForm.classList.toggle('active');
    signupForm.classList.toggle('active');

    // Clear form fields
    clearAuthForms();
}

function clearAuthForms() {
    document.getElementById('loginUsername').value = '';
    document.getElementById('loginPassword').value = '';
    document.getElementById('signupFullName').value = '';
    document.getElementById('signupUsername').value = '';
    document.getElementById('signupEmail').value = '';
    document.getElementById('signupPassword').value = '';
}

function handleLogin() {
    const username = document.getElementById('loginUsername').value.trim();
    const password = document.getElementById('loginPassword').value.trim();

    // Validation
    if (!username || !password) {
        showNotification('Please enter both username and password.');
        return;
    }

    // Check if user exists
    if (!users[username]) {
        showNotification('Username not found. Please sign up first.');
        return;
    }

    // Check password
    if (users[username].password !== password) {
        showNotification('Incorrect password. Please try again.');
        return;
    }

    // Login successful
    currentUser = users[username];
    saveDataToStorage();
    clearAuthForms();
    showAppInterface();
    updateDashboard();
}

function handleSignup() {
    const fullName = document.getElementById('signupFullName').value.trim();
    const username = document.getElementById('signupUsername').value.trim();
    const email = document.getElementById('signupEmail').value.trim();
    const password = document.getElementById('signupPassword').value.trim();

    // Validation
    if (!fullName || !username || !email || !password) {
        showNotification('Please fill in all fields.');
        return;
    }

    if (username.length < 3) {
        showNotification('Username must be at least 3 characters long.');
        return;
    }

    if (password.length < 6) {
        showNotification('Password must be at least 6 characters long.');
        return;
    }

    if (!email.includes('@')) {
        showNotification('Please enter a valid email address.');
        return;
    }

    // Check if username already exists
    if (users[username]) {
        showNotification('Username already taken. Please choose another.');
        return;
    }

    // Check if email already exists
    const emailExists = Object.values(users).some(user => user.email === email);
    if (emailExists) {
        showNotification('Email already registered. Please use another.');
        return;
    }

    // Create new user
    users[username] = {
        username: username,
        fullName: fullName,
        email: email,
        password: password,
        balance: 1000 // Starting balance
    };

    currentUser = users[username];
    saveDataToStorage();
    clearAuthForms();
    showNotification('Account created successfully! Welcome to VIBE FUNDS.');
    setTimeout(() => {
        showAppInterface();
        updateDashboard();
    }, 1500);
}

function handleLogout() {
    currentUser = null;
    localStorage.removeItem('vibeFundsCurrentUser');
    clearAllForms();
    showAuthInterface();
    document.getElementById('loginForm').classList.add('active');
    document.getElementById('signupForm').classList.remove('active');
}

// ==================== UI DISPLAY ====================
function showAuthInterface() {
    document.getElementById('authContainer').style.display = 'flex';
    document.getElementById('appContainer').style.display = 'none';
}

function showAppInterface() {
    document.getElementById('authContainer').style.display = 'none';
    document.getElementById('appContainer').style.display = 'flex';
    document.getElementById('userGreeting').textContent = `Welcome, ${currentUser.fullName}`;
}

// ==================== NAVIGATION ====================
function showSection(sectionId) {
    // Hide all sections
    const sections = document.querySelectorAll('.section');
    sections.forEach(section => section.classList.remove('active'));

    // Remove active state from all nav items
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => item.classList.remove('active'));

    // Show selected section
    document.getElementById(sectionId).classList.add('active');

    // Add active state to corresponding nav item
    document.querySelector(`[data-section="${sectionId}"]`).classList.add('active');

    // Clear form fields when switching sections
    clearAllForms();
}

function showDashboard() {
    showSection('dashboard');
    updateDashboard();
}

function showSend() {
    showSection('send');
    updateMaxAvailable();
}

function showReceive() {
    showSection('receive');
}

function showTransactions() {
    showSection('transactions');
    displayAllTransactions();
}

// ==================== DASHBOARD ====================
function updateDashboard() {
    const userTransactions = transactions.filter(t => t.from === currentUser.username || t.to === currentUser.username);

    // Update account number
    document.getElementById('displayAccountNumber').textContent = currentUser.accountNumber;

    // Update balance
    document.getElementById('displayBalance').textContent = `$${currentUser.balance.toFixed(2)}`;

    // Calculate statistics
    const totalSent = userTransactions
        .filter(t => t.from === currentUser.username && t.type === 'sent')
        .reduce((sum, t) => sum + t.amount, 0);

    const totalReceived = userTransactions
        .filter(t => t.to === currentUser.username && t.type === 'received')
        .reduce((sum, t) => sum + t.amount, 0);

    // Update stats
    document.getElementById('totalSent').textContent = `$${totalSent.toFixed(2)}`;
    document.getElementById('totalReceived').textContent = `$${totalReceived.toFixed(2)}`;
    document.getElementById('transactionCount').textContent = userTransactions.length.toString();

    // Display recent transactions
    displayRecentTransactions(userTransactions);
}

function displayRecentTransactions(userTransactions) {
    const container = document.getElementById('recentTransactions');
    const recentTxs = userTransactions.slice(-5).reverse();

    if (recentTxs.length === 0) {
        container.innerHTML = '<p class="empty-state">No transactions yet</p>';
        return;
    }

    container.innerHTML = recentTxs.map(tx => {
        const isOutgoing = tx.from === currentUser.username;
        const otherUser = isOutgoing ? tx.to : tx.from;
        const transactionType = isOutgoing ? 'Sent to' : 'Received from';
        const amountClass = isOutgoing ? 'sent' : 'received';
        const amountPrefix = isOutgoing ? '-' : '+';

        return `
            <div class="transaction-item">
                <div class="transaction-info">
                    <div class="transaction-type">${transactionType} ${getFullName(otherUser)}</div>
                    <div class="transaction-detail">${formatDate(tx.timestamp)} ${tx.note ? '• ' + tx.note : ''}</div>
                </div>
                <div class="transaction-amount ${amountClass}">${amountPrefix}$${tx.amount.toFixed(2)}</div>
            </div>
        `;
    }).join('');
}

function displayAllTransactions() {
    const container = document.getElementById('allTransactions');
    const userTransactions = transactions
        .filter(t => t.from === currentUser.username || t.to === currentUser.username)
        .sort((a, b) => b.timestamp - a.timestamp);

    if (userTransactions.length === 0) {
        container.innerHTML = '<p class="empty-state">No transactions yet</p>';
        return;
    }

    container.innerHTML = userTransactions.map(tx => {
        const isOutgoing = tx.from === currentUser.username;
        const otherUser = isOutgoing ? tx.to : tx.from;
        const transactionType = isOutgoing ? 'Sent to' : 'Received from';
        const amountClass = isOutgoing ? 'sent' : 'received';
        const amountPrefix = isOutgoing ? '-' : '+';

        return `
            <div class="transaction-item">
                <div class="transaction-info">
                    <div class="transaction-type">${transactionType} ${getFullName(otherUser)}</div>
                    <div class="transaction-detail">${formatDate(tx.timestamp)} ${tx.note ? '• ' + tx.note : ''}</div>
                </div>
                <div class="transaction-amount ${amountClass}">${amountPrefix}$${tx.amount.toFixed(2)}</div>
            </div>
        `;
    }).join('');
}

// ==================== SEND MONEY ====================
function updateMaxAvailable() {
    document.getElementById('maxAvailable').textContent = `$${currentUser.balance.toFixed(2)}`;
}

function handleSendMoney() {
    const recipientAccountNumber = document.getElementById('recipientUsername').value.trim();
    const amount = parseFloat(document.getElementById('sendAmount').value);
    const note = document.getElementById('sendNote').value.trim();

    // Validation
    if (!recipientAccountNumber) {
        showNotification('Please enter recipient\'s account number.');
        return;
    }

    // Find recipient by account number
    let recipientUsername = null;
    for (const username in users) {
        if (users[username].accountNumber === recipientAccountNumber) {
            recipientUsername = username;
            break;
        }
    }

    if (!recipientUsername) {
        showNotification('Account number not found.');
        return;
    }

    if (recipientAccountNumber === currentUser.accountNumber) {
        showNotification('You cannot send money to yourself.');
        return;
    }

    if (!amount || amount <= 0) {
        showNotification('Please enter a valid amount.');
        return;
    }

    if (amount > currentUser.balance) {
        showNotification('Insufficient balance. Please check your available funds.');
        return;
    }

    // Process transaction
    currentUser.balance -= amount;
    users[currentUser.username].balance = currentUser.balance;
    users[recipientUsername].balance += amount;

    // Record transaction
    const transaction = {
        id: transactions.length + 1,
        from: currentUser.username,
        to: recipientUsername,
        amount: amount,
        note: note || 'Money transfer',
        timestamp: Date.now(),
        type: 'sent'
    };

    transactions.push(transaction);
    saveDataToStorage();

    // Show success message
    showNotification(`Successfully sent $${amount.toFixed(2)} to ${getFullName(recipientUsername)}`);

    // Clear form
    document.getElementById('recipientUsername').value = '';
    document.getElementById('sendAmount').value = '';
    document.getElementById('sendNote').value = '';

    // Update dashboard
    setTimeout(() => {
        showDashboard();
    }, 1500);
}

// ==================== RECEIVE MONEY ====================
function handleRequestMoney() {
    const requesterUsername = document.getElementById('requesterUsername').value.trim();
    const amount = parseFloat(document.getElementById('requestAmount').value);
    const reason = document.getElementById('requestNote').value.trim();

    // Validation
    if (!requesterUsername) {
        showNotification('Please enter username of person to request from.');
        return;
    }

    if (!users[requesterUsername]) {
        showNotification('User not found.');
        return;
    }

    if (requesterUsername === currentUser.username) {
        showNotification('You cannot request money from yourself.');
        return;
    }

    if (!amount || amount <= 0) {
        showNotification('Please enter a valid amount.');
        return;
    }

    // Create a request record (in a real app, this would be a separate request system)
    const requestMessage = reason ? `${reason}` : 'Money request';
    showNotification(`Request sent to ${getFullName(requesterUsername)} for $${amount.toFixed(2)}`);

    // Clear form
    document.getElementById('requesterUsername').value = '';
    document.getElementById('requestAmount').value = '';
    document.getElementById('requestNote').value = '';

    setTimeout(() => {
        showDashboard();
    }, 1500);
}

// ==================== NOTIFICATION ====================
function showNotification(message) {
    const modal = document.getElementById('notificationModal');
    const messageElement = document.getElementById('notificationMessage');

    messageElement.textContent = message;
    modal.classList.add('active');
}

function closeNotification() {
    const modal = document.getElementById('notificationModal');
    modal.classList.remove('active');
}

// Close notification when clicking outside
document.addEventListener('click', (e) => {
    const modal = document.getElementById('notificationModal');
    if (e.target === modal) {
        closeNotification();
    }
});

// ==================== UTILITY FUNCTIONS ====================
function getFullName(username) {
    return users[username] ? users[username].fullName : 'Unknown User';
}

function formatDate(timestamp) {
    const date = new Date(timestamp);
    const today = new Date();
    const yesterday = new Date(today);
    yesterday.setDate(yesterday.getDate() - 1);

    if (date.toDateString() === today.toDateString()) {
        return date.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', hour12: true });
    } else if (date.toDateString() === yesterday.toDateString()) {
        return 'Yesterday';
    } else {
        return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: date.getFullYear() !== today.getFullYear() ? 'numeric' : undefined });
    }
}

function clearAllForms() {
    document.getElementById('recipientUsername').value = '';
    document.getElementById('sendAmount').value = '';
    document.getElementById('sendNote').value = '';
    document.getElementById('requesterUsername').value = '';
    document.getElementById('requestAmount').value = '';
    document.getElementById('requestNote').value = '';
}
