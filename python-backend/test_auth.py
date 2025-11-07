"""Test auth endpoints directly"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

print("Testing Auth Endpoints")
print("=" * 60)

# Test 1: Register a user
print("\n1. Testing REGISTER...")
register_data = {
    "username": "testuser123",
    "email": "testuser@example.com",
    "password": "TestPass123!",
    "confirm_password": "TestPass123!"
}

try:
    response = requests.post(f"{BASE_URL}/api/auth/register", json=register_data)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:200]}")
except Exception as e:
    print(f"   Error: {e}")

# Test 2: Login
print("\n2. Testing LOGIN...")
login_data = {
    "email": "testuser@example.com",
    "password": "TestPass123!"
}

try:
    response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   ✅ LOGIN SUCCESS!")
        data = response.json()
        print(f"   Access Token: {data.get('access_token', 'N/A')[:50]}...")
        print(f"   User: {data.get('user', {}).get('email')}")
    else:
        print(f"   Response: {response.text[:300]}")
except Exception as e:
    print(f"   Error: {e}")

# Test 3: Try existing user login (should work if user exists)
print("\n3. Testing LOGIN with potentially existing user...")
login_data2 = {
    "email": "test@test.com",
    "password": "test"
}

try:
    response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data2)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:200]}")
except Exception as e:
    print(f"   Error: {e}")

print("\n" + "=" * 60)
