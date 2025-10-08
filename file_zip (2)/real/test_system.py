#!/usr/bin/env python3
"""
SR Store System Test
Quick test to verify everything is working correctly.
"""

import requests
import json
import time

def test_api_server():
    """Test if the API server is responding"""
    try:
        response = requests.get('http://127.0.0.1:5000/', timeout=5)
        if response.status_code == 200:
            print("✅ API Server is running")
            return True
        else:
            print(f"❌ API Server returned status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ API Server is not responding: {e}")
        return False

def test_file_server():
    """Test if the file server is responding"""
    try:
        response = requests.get('http://127.0.0.1:8000/', timeout=5)
        if response.status_code == 200:
            print("✅ File Server is running")
            return True
        else:
            print(f"❌ File Server returned status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ File Server is not responding: {e}")
        return False

def test_login():
    """Test login functionality"""
    try:
        # Test login
        login_data = {
            'username': 'test',
            'password': 'test123'
        }
        
        session = requests.Session()
        response = session.post('http://127.0.0.1:5000/login', 
                               json=login_data, 
                               timeout=5)
        
        if response.status_code == 200:
            print("✅ Login functionality works")
            
            # Test getting user profile
            profile_response = session.get('http://127.0.0.1:5000/me', timeout=5)
            if profile_response.status_code == 200:
                user_data = profile_response.json()
                print(f"✅ Profile data retrieved for user: {user_data['user']['username']}")
                return True
            else:
                print("❌ Could not retrieve profile data")
                return False
        else:
            print(f"❌ Login failed with status {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Login test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 SR Store System Test")
    print("="*40)
    
    all_passed = True
    
    # Test API server
    if not test_api_server():
        all_passed = False
        print("💡 Start the API server with: python app.py")
    
    # Test file server
    if not test_file_server():
        print("💡 Start the file server with: python serve_files.py")
        print("ℹ️  File server is optional but recommended for CORS compatibility")
    
    # Test login if API is working
    if test_api_server():
        if not test_login():
            all_passed = False
    
    print("\n" + "="*40)
    if all_passed:
        print("🎉 All tests passed! System is working correctly.")
        print("\n🌐 Access your application at:")
        print("   • http://localhost:8000 (Website)")
        print("   • http://localhost:5000 (API)")
    else:
        print("⚠️  Some tests failed. Check the messages above.")
        print("\n🔧 To fix issues:")
        print("   1. Run: python complete_setup.py")
        print("   2. Start servers with: start_complete.bat")
    
    print("\n🔑 Test login credentials:")
    print("   Username: test")
    print("   Password: test123")

if __name__ == '__main__':
    main()