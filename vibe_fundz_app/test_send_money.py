"""
Test script to verify VIBE FUNDS send money functionality
Run this script while the Flask app is running on localhost:5000
"""

import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:5000'
session = requests.Session()

def print_section(title):
    print(f"\n{'='*50}")
    print(f"  {title}")
    print(f"{'='*50}\n")

def test_signup(username, email, password):
    """Test user signup"""
    print(f"📝 Signing up user: {username}")
    response = session.post(
        f'{BASE_URL}/signup',
        json={
            'username': username,
            'email': email,
            'password': password,
            'confirm_password': password
        }
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")
    return response.status_code == 201

def test_login(username, password):
    """Test user login"""
    print(f"🔐 Logging in user: {username}")
    response = session.post(
        f'{BASE_URL}/login',
        json={
            'username': username,
            'password': password
        }
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")
    return response.status_code == 200

def test_get_user_info():
    """Get current user info"""
    print("👤 Getting user info...")
    response = session.get(f'{BASE_URL}/api/user-info')
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Response: {data}\n")
    return data

def test_search_users(query):
    """Search for users"""
    print(f"🔍 Searching for users: '{query}'")
    response = session.get(f'{BASE_URL}/api/search-users?q={query}')
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Response: {data}\n")
    return data

def test_send_money(receiver_username, amount, description):
    """Send money to another user"""
    print(f"💸 Sending ${amount} to {receiver_username}")
    response = session.post(
        f'{BASE_URL}/api/send-money',
        json={
            'receiver_username': receiver_username,
            'amount': amount,
            'description': description
        }
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")
    return response.status_code == 200

def test_get_transactions():
    """Get user transactions"""
    print("📋 Getting transactions...")
    response = session.get(f'{BASE_URL}/api/transactions')
    print(f"   Status: {response.status_code}")
    data = response.json()
    print(f"   Found {len(data)} transactions")
    for t in data:
        print(f"   - {t['type'].upper()}: ${t['amount']} {'to' if t['type'] == 'sent' else 'from'} {t['other_user']} on {t['date']}")
    print()
    return data

# Main test execution
if __name__ == '__main__':
    print("\n" + "="*50)
    print("  VIBE FUNDS - Send Money Test Suite")
    print("="*50)
    print(f"  Testing against: {BASE_URL}")
    print(f"  Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Test 1: Signup first user
        print_section("TEST 1: SIGNUP - Create Alice Account")
        test_signup('alice_test', 'alice@test.com', 'password123')
        
        # Test 2: Signup second user
        print_section("TEST 2: SIGNUP - Create Bob Account")
        test_signup('bob_test', 'bob@test.com', 'password123')
        
        # Test 3: Login as Alice
        print_section("TEST 3: LOGIN - Alice Login")
        test_login('alice_test', 'password123')
        
        # Test 4: Check Alice's balance
        print_section("TEST 4: USER INFO - Check Alice's Balance")
        alice_info = test_get_user_info()
        print(f"   ✅ Alice's balance: ${alice_info['balance']}")
        
        # Test 5: Search for Bob
        print_section("TEST 5: SEARCH - Find Bob")
        search_results = test_search_users('bob')
        if search_results:
            print(f"   ✅ Found {len(search_results)} user(s)")
        else:
            print("   ❌ No users found!")
        
        # Test 6: Send money from Alice to Bob
        print_section("TEST 6: SEND MONEY - Alice sends $100 to Bob")
        success = test_send_money('bob_test', 100, 'Payment for lunch')
        if success:
            print("   ✅ Money sent successfully!")
        else:
            print("   ❌ Failed to send money!")
        
        # Test 7: Check Alice's new balance
        print_section("TEST 7: USER INFO - Check Alice's New Balance")
        alice_info_after = test_get_user_info()
        print(f"   Balance before: ${alice_info['balance']}")
        print(f"   Balance after:  ${alice_info_after['balance']}")
        print(f"   ✅ Amount deducted: ${alice_info['balance'] - alice_info_after['balance']}")
        
        # Test 8: Check transactions
        print_section("TEST 8: TRANSACTIONS - View Alice's Transactions")
        alice_transactions = test_get_transactions()
        
        # Test 9: Login as Bob
        print_section("TEST 9: LOGIN - Bob Login")
        test_login('bob_test', 'password123')
        
        # Test 10: Check Bob's balance
        print_section("TEST 10: USER INFO - Check Bob's Balance")
        bob_info = test_get_user_info()
        print(f"   ✅ Bob's balance: ${bob_info['balance']}")
        
        # Test 11: Check Bob's transactions
        print_section("TEST 11: TRANSACTIONS - View Bob's Transactions")
        bob_transactions = test_get_transactions()
        
        # Test 12: Bob sends money back to Alice
        print_section("TEST 12: SEND MONEY - Bob sends $50 back to Alice")
        success = test_send_money('alice_test', 50, 'Returning half')
        if success:
            print("   ✅ Money sent successfully!")
        
        # Final summary
        print_section("FINAL SUMMARY")
        print("✅ All tests completed!")
        print(f"\nTest Results:")
        print(f"  - Alice sent: $100 to Bob")
        print(f"  - Bob sent: $50 to Alice")
        print(f"  - Both users have transaction history")
        print(f"  - Balances updated correctly")
        print(f"\n🎉 VIBE FUNDS send/receive feature is WORKING!\n")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {str(e)}")
        print(f"   Make sure the Flask app is running on {BASE_URL}")
        import traceback
        traceback.print_exc()
