const api = {
  login: '/api/login',
  signup: '/api/signup',
  logout: '/api/logout',
  profile: '/api/profile',
  send: '/api/send',
  request: '/api/request',
  transactions: '/api/transactions'
};

const el = id => document.getElementById(id);
const toggleClass = (el, className, condition) => el.classList.toggle(className, condition);

async function postJson(url, body) {
  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  });
  return response.json();
}

function setMessage(message) {
  if (!message) return;
  alert(message);
}

function setAuthenticated(isAuthenticated) {
  toggleClass(el('dashboardPanel'), 'hidden', !isAuthenticated);
  toggleClass(el('authCard'), 'hidden', isAuthenticated);
  el('logoutButton').hidden = !isAuthenticated;
}

function formatCurrency(value) {
  return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(value);
}

function makeActivityItem(tx) {
  const container = document.createElement('div');
  container.className = 'activity-item';

  const title = document.createElement('h4');
  const details = document.createElement('p');

  if (tx.type === 'transfer') {
    title.textContent = `${tx.from} sent ${formatCurrency(tx.amount)} to ${tx.to}`;
    details.textContent = tx.note ? tx.note : 'Transfer completed.';
  } else {
    title.textContent = `${tx.from} requested ${formatCurrency(tx.amount)} from ${tx.to}`;
    details.textContent = tx.note ? tx.note : 'Request created.';
  }

  const timestamp = document.createElement('span');
  timestamp.textContent = new Date(tx.timestamp).toLocaleString();
  timestamp.style.display = 'block';
  timestamp.style.marginTop = '10px';
  timestamp.style.color = '#8f9bac';
  timestamp.style.fontSize = '0.92rem';

  container.appendChild(title);
  container.appendChild(details);
  container.appendChild(timestamp);
  return container;
}

async function refreshActivity() {
  const response = await fetch(api.transactions);
  const activityList = el('activityList');
  const count = el('activityCount');

  if (!response.ok) {
    activityList.innerHTML = '<div class="placeholder">Login to view activity.</div>';
    count.textContent = '0 items';
    return;
  }

  const data = await response.json();
  const transactions = data.transactions || [];

  activityList.innerHTML = '';
  count.textContent = `${transactions.length} item${transactions.length === 1 ? '' : 's'}`;

  if (!transactions.length) {
    activityList.innerHTML = '<div class="placeholder">No transactions yet. Send or request funds to see activity.</div>';
    return;
  }

  transactions.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
  transactions.forEach(tx => activityList.appendChild(makeActivityItem(tx)));
}

async function loadProfile() {
  const response = await fetch(api.profile);
  const data = await response.json();
  if (data.logged_in) {
    el('balanceValue').textContent = formatCurrency(data.user.balance);
    setAuthenticated(true);
    refreshActivity();
  } else {
    setAuthenticated(false);
  }
}

function menuSwitch(showLogin) {
  toggleClass(el('showLogin'), 'active', showLogin);
  toggleClass(el('showSignup'), 'active', !showLogin);
  toggleClass(el('loginForm'), 'hidden', !showLogin);
  toggleClass(el('signupForm'), 'hidden', showLogin);
}

window.addEventListener('DOMContentLoaded', () => {
  menuSwitch(true);
  loadProfile();

  el('showLogin').addEventListener('click', () => menuSwitch(true));
  el('showSignup').addEventListener('click', () => menuSwitch(false));

  el('loginButton').addEventListener('click', async () => {
    const username = el('loginUsername').value.trim();
    const password = el('loginPassword').value.trim();
    const result = await postJson(api.login, { username, password });
    if (result.ok) {
      setMessage('Welcome back.');
      el('balanceValue').textContent = formatCurrency(result.user.balance);
      setAuthenticated(true);
      refreshActivity();
    } else {
      setMessage('Login failed. Please check your username and password.');
    }
  });

  el('signupButton').addEventListener('click', async () => {
    const full_name = el('signupName').value.trim();
    const username = el('signupUsername').value.trim();
    const email = el('signupEmail').value.trim();
    const password = el('signupPassword').value.trim();
    const result = await postJson(api.signup, { full_name, username, email, password });
    if (result.ok) {
      setMessage('Account created successfully.');
      el('balanceValue').textContent = formatCurrency(result.user.balance);
      setAuthenticated(true);
      refreshActivity();
    } else {
      setMessage('Unable to create account: ' + (result.error || 'check fields.'));
    }
  });

  el('logoutButton').addEventListener('click', async () => {
    await postJson(api.logout, {});
    setAuthenticated(false);
    menuSwitch(true);
  });

  el('sendButton').addEventListener('click', async () => {
    const recipient = el('sendRecipient').value.trim();
    const amount = el('sendAmount').value.trim();
    const note = el('sendNote').value.trim();
    const result = await postJson(api.send, { recipient, amount, note });
    if (result.ok) {
      setMessage('Transfer completed.');
      await loadProfile();
      refreshActivity();
    } else {
      setMessage('Send failed: ' + (result.error || 'review input.'));
    }
  });

  el('requestButton').addEventListener('click', async () => {
    const sender = el('requestFrom').value.trim();
    const amount = el('requestAmount').value.trim();
    const note = el('requestNote').value.trim();
    const result = await postJson(api.request, { sender, amount, note });
    if (result.ok) {
      setMessage('Request submitted.');
      refreshActivity();
    } else {
      setMessage('Request failed: ' + (result.error || 'review input.'));
    }
  });
});
