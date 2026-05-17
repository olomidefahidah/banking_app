"""
Simple manual test guide for VIBE FUNDS send money feature
Just follow these steps in your browser while the app is running on localhost:5000
"""

print("""
╔════════════════════════════════════════════════════════════════╗
║     VIBE FUNDS - Manual Send Money Test Guide                 ║
║     Test the app locally at: http://localhost:5000            ║
╚════════════════════════════════════════════════════════════════╝

STEP 1: SIGN UP FIRST USER (ALICE)
─────────────────────────────────
1. Go to http://localhost:5000
2. Click "Sign Up"
3. Enter these details:
   - Username: alice_test
   - Email: alice@test.com
   - Password: password123
   - Confirm Password: password123
4. Click "Create Account"
5. You'll be redirected to login

STEP 2: SIGN UP SECOND USER (BOB)
──────────────────────────────────
1. On the login page, click "Sign Up"
2. Enter these details:
   - Username: bob_test
   - Email: bob@test.com
   - Password: password123
   - Confirm Password: password123
3. Click "Create Account"

STEP 3: LOGIN AS ALICE
──────────────────────
1. Go to http://localhost:5000/login
2. Enter:
   - Username: alice_test
   - Password: password123
3. Click "Sign In"
4. You should see the Dashboard with $5,000 balance

STEP 4: SEND MONEY FROM ALICE TO BOB
──────────────────────────────────────
1. Click the "Send Money" button (↑)
2. In the modal:
   - Enter "bob_test" in the "Send To" field
   - Wait for suggestion to appear, then click it
   - Enter $100 in the "Amount" field
   - Enter "Payment for lunch" in the description (optional)
3. Click "Send Money"
4. You should see:
   ✅ Success message
   ✅ Balance updated from $5,000 to $4,900
   ✅ Transaction appears in "Recent Transactions"

STEP 5: VERIFY TRANSACTION HISTORY
───────────────────────────────────
1. Check the "Recent Transactions" section
2. You should see:
   - Type: SENT (with ↑ arrow and red color)
   - Amount: $100
   - Recipient: bob_test
   - Description: Payment for lunch
   - Timestamp: current date/time

STEP 6: LOGIN AS BOB AND CHECK RECEIPT
──────────────────────────────────────
1. Click "Logout" (top right)
2. Go to http://localhost:5000/login
3. Login with:
   - Username: bob_test
   - Password: password123
4. Check Bob's balance - should be $5,100 (received $100)
5. Check transactions - should see:
   - Type: RECEIVED (with ↓ arrow and green color)
   - Amount: $100
   - Sender: alice_test
   - Description: Payment for lunch

STEP 7: BOB SENDS MONEY BACK TO ALICE
──────────────────────────────────────
1. Click "Send Money" button
2. Enter:
   - Recipient: alice_test
   - Amount: $50
   - Description: Returning half
3. Click "Send Money"
4. Check transactions - Bob should now have $5,050 balance

STEP 8: LOGIN AS ALICE TO CONFIRM
──────────────────────────────────
1. Logout (Bob)
2. Login as alice_test / password123
3. Check Alice's balance - should be $4,950
   - Started: $5,000
   - Sent: -$100 (now $4,900)
   - Received: +$50 (now $4,950)
4. Check transactions - should see BOTH:
   ✅ SENT to bob_test ($100)
   ✅ RECEIVED from bob_test ($50)


═══════════════════════════════════════════════════════════════════

✅ TEST CHECKLIST:

□ Can sign up multiple users
□ Each user gets $5,000 starting balance
□ Can search for recipients
□ Can send money successfully
□ Sender's balance decreases
□ Receiver's balance increases
□ Transaction appears in sender's history as SENT
□ Transaction appears in receiver's history as RECEIVED
□ Description is saved with transaction
□ Timestamps are correct
□ Can't send to non-existent user
□ Can't send more than balance
□ Can't send negative amount


═══════════════════════════════════════════════════════════════════

🎯 EXPECTED BEHAVIOR:

1. ALICE ($5,000):
   - Sends $100 to BOB → ALICE: $4,900
   
2. BOB ($5,000):
   - Receives $100 from ALICE → BOB: $5,100
   - Sends $50 to ALICE → BOB: $5,050
   
3. ALICE ($4,900):
   - Receives $50 from BOB → ALICE: $4,950

4. TRANSACTION HISTORY:
   - ALICE sees: SENT $100, RECEIVED $50
   - BOB sees: RECEIVED $100, SENT $50


═══════════════════════════════════════════════════════════════════

If something doesn't work:

❌ "Recipient username not found"
   → Make sure recipient has signed up first
   → Username is exact (case-sensitive)

❌ "Insufficient balance"
   → Try sending less money
   → Check your current balance

❌ Error message on click
   → Refresh page (Ctrl+R)
   → Clear browser cache (Ctrl+Shift+Delete)
   → Check browser console (F12) for errors

❌ Page won't load
   → Make sure Flask app is running
   → Check it says "Running on http://127.0.0.1:5000"
   → Try accessing http://localhost:5000 in browser


═══════════════════════════════════════════════════════════════════

Once this works locally, you can:

1. Deploy to Render (instructions in DEPLOYMENT.md)
2. Get a live URL
3. Share with friends to test with real users
4. Show your lecturer the working code


═══════════════════════════════════════════════════════════════════
""")

# Try to get system info
try:
    import platform
    print(f"\nSystem Info:")
    print(f"  OS: {platform.system()} {platform.release()}")
    print(f"  Python: {platform.python_version()}")
    print(f"\nApp ready to test at: http://localhost:5000")
except:
    pass
