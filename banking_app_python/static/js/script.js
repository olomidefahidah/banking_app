async function postJSON(url, body){
  const res = await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
  return res.json()
}

function el(id){return document.getElementById(id)}

async function init(){
  // Elements
  const loginCard = el('btnLogin')
  const signupCard = el('btnSignup')
  const showSignup = el('showSignup')
  const showLogin = el('showLogin')
  const signupDiv = el('signupCard')
  const appSection = document.querySelector('.app')
  const authSection = document.querySelector('.auth')

  showSignup.addEventListener('click',()=>{signupDiv.style.display='block';authSection.querySelectorAll('.card')[0].style.display='none'})
  showLogin.addEventListener('click',()=>{signupDiv.style.display='none';authSection.querySelectorAll('.card')[0].style.display='block'})

  el('btnSignup').addEventListener('click', async ()=>{
    const body={username:el('suUser').value,full_name:el('suName').value,email:el('suEmail').value,password:el('suPass').value}
    const res = await postJSON('/api/signup',body)
    if(res.ok){alert('Account created. You are logged in.'); afterLogin(res.user)} else alert('Error: '+(res.error||'unknown'))
  })

  el('btnLogin').addEventListener('click', async ()=>{
    const body={username:el('loginUser').value,password:el('loginPass').value}
    const res = await postJSON('/api/login',body)
    if(res.ok){afterLogin(res.user)} else alert('Login failed')
  })

  el('btnLogout').addEventListener('click', async ()=>{await postJSON('/api/logout',{}); location.reload()})

  el('btnSend').addEventListener('click', async ()=>{
    const body={recipient:el('sendTo').value, amount:el('sendAmount').value, note:el('sendNote').value}
    const res = await postJSON('/api/send',body)
    if(res.ok){alert('Sent'); loadData()} else alert('Error: '+(res.error||'unknown'))
  })

  el('btnRequest').addEventListener('click', ()=>{alert('Request feature is mocked — use Send to simulate')})
}

async function afterLogin(user){
  document.querySelector('.auth').style.display='none'
  document.querySelector('.app').style.display='block'
  el('balance').textContent = '$'+Number(user.balance).toFixed(2)
  await loadData()
}

async function loadData(){
  const res = await fetch('/api/transactions')
  if(res.status===401){return}
  const obj = await res.json()
  const list = el('txList')
  if(!obj.transactions || obj.transactions.length===0){list.textContent='No transactions yet'; return}
  list.innerHTML = obj.transactions.map(t=>`<div style="padding:8px;border-bottom:1px solid #eee">${t.timestamp} — <strong>${t.from}</strong> → <strong>${t.to}</strong> — $${Number(t.amount).toFixed(2)} ${t.note?'<div style="color:#666">'+t.note+'</div>':''}</div>`).join('')
}

window.addEventListener('DOMContentLoaded', init)