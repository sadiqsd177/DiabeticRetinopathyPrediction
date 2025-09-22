#!/usr/bin/env python3
"""
Test script to verify JWT login functionality
"""
import requests
import json

def test_jwt_login():
    print("🔧 Testing JWT Login for Diabetic Retinopathy Project")
    print("=" * 60)

    # Test credentials
    test_doctor = {
        "email": "testdoctor@example.com",
        "password": "testpass123"
    }

    test_patient = {
        "email": "testpatient@example.com",
        "password": "testpass123"
    }

    base_url = "http://127.0.0.1:8000/api/app"

    # Test Doctor Login
    print("🧪 Testing Doctor Login...")
    try:
        response = requests.post(f"{base_url}/login/", json=test_doctor)
        if response.status_code == 200:
            data = response.json()
            print("✅ Doctor login successful!")
            print(f"   Token: {data.get('token', 'N/A')[:50]}...")
            print(f"   User Type: {data.get('user_type')}")
            print(f"   Message: {data.get('message')}")
        else:
            print(f"❌ Doctor login failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Doctor login error: {e}")

    print()

    # Test Patient Login
    print("🧪 Testing Patient Login...")
    try:
        response = requests.post(f"{base_url}/login/", json=test_patient)
        if response.status_code == 200:
            data = response.json()
            print("✅ Patient login successful!")
            print(f"   Token: {data.get('token', 'N/A')[:50]}...")
            print(f"   User Type: {data.get('user_type')}")
            print(f"   Message: {data.get('message')}")
        else:
            print(f"❌ Patient login failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Patient login error: {e}")

    print()
    print("=" * 60)
    print("🎉 Login testing completed!")

if __name__ == "__main__":
    test_jwt_login()
