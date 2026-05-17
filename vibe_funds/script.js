const el = id => document.getElementById(id)

let currentUser = null

async function api(path, opts){
  const res = await fetch(path, opts)
  return res.json()
}

async function signupWithUsername(u){
  if(!u) return showToast('Enter a username')
  const created = await api('/api/signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username:u})})
  if(created.error) return showToast(created.error)
  currentUser = created.user.username
  showDashboard()
}

async function createAccount(){
  const fullName = el('signup-name').value.trim()
  const email = el('signup-email').value.trim()
  const username = el('signup-username').value.trim()
  const password = el('signup-password').value.trim()
  if(!fullName || !email || !username || !password) return showToast('Complete all signup fields')
  const res = await api('/api/signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({full_name:fullName,email,username,password})})
  if(res.error) return showToast(res.error)
  currentUser = res.user.username
  showDashboard()
}

async function enter(){
  const u = el('username-input').value.trim()
  if(!u) return showToast('Enter a username to log in')
  const res = await api('/api/balance/' + encodeURIComponent(u))
  if(res.error) return showToast('User not found. Create an account below.')
  currentUser = u
  showDashboard()
}

function showDashboard(){
  const hero = document.querySelector('#hero')
  if(hero) hero.classList.add('hidden')
  document.querySelector('#dashboard').classList.remove('hidden')
  el('dash-username').textContent = `Hello, ${currentUser}`
  el('receive-username').textContent = currentUser
  loadBalance()
  loadTx()
}

async function loadBalance(){
  const b = await api(`/api/balance/${currentUser}`)
  el('balance-amount').textContent = `$${(b.balance||0).toFixed(2)}`
}

async function loadTx(){
  const t = await api(`/api/tx/${currentUser}`)
  const list = el('tx-list'); list.innerHTML=''
  (t.tx||[]).slice().reverse().forEach(tx=>{
    const li = document.createElement('li')
    li.textContent = `${tx.time} — ${tx.type.toUpperCase()} — $${tx.amount} — ${tx.note||''}`
    list.appendChild(li)
  })
}

async function send(){
  const to = el('send-to').value.trim()
  const amount = parseFloat(el('send-amount').value)
  if(!to || !amount || amount<=0) return el('send-msg').textContent = 'Enter valid recipient and amount.'
  const res = await api('/api/send',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({from:currentUser,to,amount})})
  if(res.error) el('send-msg').textContent = res.error
  else{ el('send-msg').textContent = 'Sent (mock).'; loadBalance(); loadTx(); }
}

async function credit(){
  const amount = parseFloat(el('credit-amount').value)
  if(!amount || amount<=0) return el('funds-msg').textContent = 'Enter a valid amount.'
  const res = await api('/api/credit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({to:currentUser,amount})})
  if(res.error) el('funds-msg').textContent = res.error
  else{ el('funds-msg').textContent = 'Account credited (mock).'; el('credit-amount').value=''; loadBalance(); loadTx(); }
}

async function debit(){
  const amount = parseFloat(el('debit-amount').value)
  if(!amount || amount<=0) return el('funds-msg').textContent = 'Enter a valid amount.'
  const res = await api('/api/debit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({from:currentUser,amount})})
  if(res.error) el('funds-msg').textContent = res.error
  else{ el('funds-msg').textContent = 'Account debited (mock).'; el('debit-amount').value=''; loadBalance(); loadTx(); }
}

function logout(){ currentUser=null; document.querySelector('#dashboard').classList.add('hidden'); const hero=document.querySelector('#hero'); if(hero) hero.classList.remove('hidden') }

function showToast(msg){ alert(msg) }

// UI wiring
el('btn-create').addEventListener('click',createAccount)
el('btn-enter').addEventListener('click',enter)
el('btn-send').addEventListener('click',send)
el('btn-logout').addEventListener('click',logout)
el('btn-credit').addEventListener('click',credit)
el('btn-debit').addEventListener('click',debit)
el('btn-signup').addEventListener('click',createAccount)
el('hero-signup').addEventListener('click',createAccount)
el('btn-login').addEventListener('click',enter)
el('hero-login').addEventListener('click',enter)
el('username-input').addEventListener('keydown', e => { if (e.key === 'Enter') enter() })

window.addEventListener('load',()=>{})
