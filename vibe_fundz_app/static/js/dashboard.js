/* ========================================
   VIBE FUNDS - Dashboard JavaScript
   Main Dashboard Functionality
   ======================================== */

// DOM Elements
const sendBtn = document.getElementById('sendBtn');
const receiveBtn = document.getElementById('receiveBtn');
const sendModal = document.getElementById('sendModal');
const receiveModal = document.getElementById('receiveModal');
const closeSendModal = document.getElementById('closeSendModal');
const closeReceiveModal = document.getElementById('closeReceiveModal');
const sendForm = document.getElementById('sendForm');
const receiverUsernameInput = document.getElementById('receiverUsername');
const userSuggestions = document.getElementById('userSuggestions');
const copyUsernameBtn = document.getElementById('copyUsernameBtn');
const refreshBtn = document.getElementById('refreshBtn');
const balanceAmount = document.getElementById('balanceAmount');
const userDisplay = document.getElementById('userDisplay');
const transactionsList = document.getElementById('transactionsList');
const displayUsername = document.getElementById('displayUsername');
const sendError = document.getElementById('sendError');

// Debounce function
function debounce(func, delay) {
    let timeoutId;
    return function (...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func(...args), delay);
    };
}

// Initialize Dashboard
async function initDashboard() {
    await loadUserInfo();
    await loadTransactions();
}

// Load User Information
async function loadUserInfo() {
    try {
        const response = await fetch('/api/user-info');
        
        if (response.ok) {
            const user = await response.json();
            balanceAmount.textContent = user.balance.toFixed(2);
            userDisplay.textContent = `Welcome, ${user.username}!`;
            displayUsername.textContent = user.username;
        } else {
            console.error('Failed to load user info');
        }
    } catch (error) {
        console.error('Error loading user info:', error);
    }
}

// Load Transactions
async function loadTransactions() {
    try {
        transactionsList.innerHTML = '<p class="loading">Loading transactions...</p>';
        
        const response = await fetch('/api/transactions');
        
        if (response.ok) {
            const transactions = await response.json();
            
            if (transactions.length === 0) {
                transactionsList.innerHTML = '<p class="loading">No transactions yet. Start by sending or receiving money!</p>';
                return;
            }
            
            transactionsList.innerHTML = '';
            
            transactions.forEach(transaction => {
                const transactionEl = createTransactionElement(transaction);
                transactionsList.appendChild(transactionEl);
            });
        } else {
            transactionsList.innerHTML = '<p class="loading">Failed to load transactions</p>';
        }
    } catch (error) {
        console.error('Error loading transactions:', error);
        transactionsList.innerHTML = '<p class="loading">Error loading transactions</p>';
    }
}

// Create Transaction Element
function createTransactionElement(transaction) {
    const isSent = transaction.type === 'sent';
    const el = document.createElement('div');
    el.className = 'transaction-item';
    
    const date = new Date(transaction.date);
    const dateStr = date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    el.innerHTML = `
        <div class="transaction-details">
            <div class="transaction-header">
                <div class="transaction-type ${transaction.type}">${isSent ? '↑' : '↓'}</div>
                <span class="transaction-user">${transaction.other_user}</span>
            </div>
            <p class="transaction-description">${transaction.description || (isSent ? 'Money sent' : 'Money received')}</p>
        </div>
        <div class="transaction-amount ${transaction.type}">
            ${isSent ? '−' : '+'}$${Math.abs(transaction.amount).toFixed(2)}
        </div>
        <div class="transaction-date">${dateStr}</div>
    `;
    
    return el;
}

// Modal Management
function openSendModal() {
    sendModal.style.display = 'flex';
    receiverUsernameInput.focus();
}

function closeSendModalFunc() {
    sendModal.style.display = 'none';
    sendForm.reset();
    userSuggestions.style.display = 'none';
    sendError.style.display = 'none';
}

function openReceiveModal() {
    receiveModal.style.display = 'flex';
}

function closeReceiveModalFunc() {
    receiveModal.style.display = 'none';
}

// Close modal when clicking outside
window.addEventListener('click', (event) => {
    if (event.target === sendModal) {
        closeSendModalFunc();
    }
    if (event.target === receiveModal) {
        closeReceiveModalFunc();
    }
});

// User Search with Debouncing
const searchUsers = debounce(async (query) => {
    if (query.length < 2) {
        userSuggestions.style.display = 'none';
        return;
    }
    
    try {
        const response = await fetch(`/api/search-users?q=${encodeURIComponent(query)}`);
        
        if (response.ok) {
            const users = await response.json();
            
            if (users.length === 0) {
                userSuggestions.style.display = 'none';
                return;
            }
            
            userSuggestions.innerHTML = '';
            
            users.forEach(user => {
                const div = document.createElement('div');
                div.className = 'suggestion-item';
                div.textContent = user.username;
                div.addEventListener('click', () => {
                    receiverUsernameInput.value = user.username;
                    userSuggestions.style.display = 'none';
                    document.getElementById('sendAmount').focus();
                });
                userSuggestions.appendChild(div);
            });
            
            userSuggestions.style.display = 'block';
        }
    } catch (error) {
        console.error('Error searching users:', error);
    }
}, 300);

// Send Money Form
sendForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const receiverUsername = receiverUsernameInput.value.trim();
    const amount = parseFloat(document.getElementById('sendAmount').value);
    const description = document.getElementById('sendDescription').value.trim();
    
    sendError.style.display = 'none';
    
    // Validation
    if (!receiverUsername) {
        sendError.textContent = 'Please enter a recipient username';
        sendError.style.display = 'block';
        return;
    }
    
    if (amount <= 0) {
        sendError.textContent = 'Amount must be greater than 0';
        sendError.style.display = 'block';
        return;
    }
    
    if (isNaN(amount)) {
        sendError.textContent = 'Please enter a valid amount';
        sendError.style.display = 'block';
        return;
    }
    
    try {
        const response = await fetch('/api/send-money', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                receiver_username: receiverUsername,
                amount: amount,
                description: description
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Show success message
            const successMsg = document.createElement('div');
            successMsg.className = 'success-message';
            successMsg.textContent = `Successfully sent $${amount.toFixed(2)} to ${receiverUsername}`;
            successMsg.style.marginBottom = 'var(--spacing-md)';
            sendForm.parentElement.insertBefore(successMsg, sendForm);
            
            // Reset form and close modal
            sendForm.reset();
            userSuggestions.style.display = 'none';
            
            // Reload data
            await loadUserInfo();
            await loadTransactions();
            
            // Close modal after delay
            setTimeout(() => {
                closeSendModalFunc();
            }, 1500);
        } else {
            sendError.textContent = data.message || 'Failed to send money';
            sendError.style.display = 'block';
        }
    } catch (error) {
        console.error('Error sending money:', error);
        sendError.textContent = 'An error occurred. Please try again.';
        sendError.style.display = 'block';
    }
});

// Copy Username
copyUsernameBtn.addEventListener('click', () => {
    const username = displayUsername.textContent;
    navigator.clipboard.writeText(username).then(() => {
        const originalText = copyUsernameBtn.textContent;
        copyUsernameBtn.textContent = 'Copied!';
        setTimeout(() => {
            copyUsernameBtn.textContent = originalText;
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy:', err);
    });
});

// Event Listeners
sendBtn.addEventListener('click', openSendModal);
receiveBtn.addEventListener('click', openReceiveModal);
closeSendModal.addEventListener('click', closeSendModalFunc);
closeReceiveModal.addEventListener('click', closeReceiveModalFunc);
receiverUsernameInput.addEventListener('input', (e) => searchUsers(e.target.value));
refreshBtn.addEventListener('click', loadTransactions);

// Close suggestions when clicking outside
document.addEventListener('click', (e) => {
    if (e.target !== receiverUsernameInput && e.target !== userSuggestions) {
        userSuggestions.style.display = 'none';
    }
});

// Initialize on load
document.addEventListener('DOMContentLoaded', initDashboard);

// Refresh data every 30 seconds
setInterval(loadTransactions, 30000);
