#!/usr/bin/env python3
"""
VIBE FUNDS - Banking Application
Test script to verify the application is working correctly
"""

import os
import sys
import json
from app import app, load_data, save_data

def test_app():
    """Test basic app functionality"""
    print("🧪 Testing VIBE FUNDS Banking Application...")

    # Test data loading
    print("✅ Testing data loading...")
    data = load_data()
    assert 'users' in data, "Users data not found"
    assert 'transactions' in data, "Transactions data not found"
    print(f"   Found {len(data['users'])} users and {len(data['transactions'])} transactions")

    # Test user authentication
    print("✅ Testing user authentication...")
    with app.test_client() as client:
        # Test login page
        response = client.get('/')
        assert response.status_code == 200, "Home page not accessible"
        print("   Home page accessible")

        # Test login with mock user
        response = client.post('/login', data={
            'username': 'john_smith',
            'password': 'password123'
        }, follow_redirects=True)
        assert b'Welcome, John Smith' in response.data, "Login failed"
        print("   User login successful")

    print("🎉 All tests passed! Your banking application is ready for deployment.")

def create_deployment_package():
    """Create a deployment package"""
    print("📦 Creating deployment package...")

    # This would create a zip file, but for now we'll just list the files
    required_files = [
        'app.py',
        'requirements.txt',
        'render.yaml',
        'README.md',
        '.gitignore'
    ]

    required_dirs = [
        'templates',
        'static'
    ]

    print("Required files for deployment:")
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} - MISSING!")

    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"  ✅ {dir_name}/")
        else:
            print(f"  ❌ {dir_name}/ - MISSING!")

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'package':
        create_deployment_package()
    else:
        test_app()