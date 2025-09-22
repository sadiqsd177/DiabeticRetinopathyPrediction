#!/usr/bin/env python3
"""
Create test accounts for the Diabetic Retinopathy Prediction project
"""
import requests
import json

def create_test_accounts():
    """Create test doctor and patient accounts"""
    base_url = "http://127.0.0.1:8000/api/app"

    print("🔧 Creating Test Accounts for Diabetic Retinopathy Project")
    print("=" * 60)

    # Test Doctor Account
    doctor_data = {
        "email": "doctor@demo.com",
        "password": "demo123",
        "name": "Dr. Demo Doctor"
    }

    print("🧪 Creating Doctor Account...")
    try:
        response = requests.post(f"{base_url}/signup/doctor/", json=doctor_data)
        if response.status_code == 201:
            print("✅ Doctor account created successfully!")
            print(f"   Email: {doctor_data['email']}")
            print(f"   Password: {doctor_data['password']}")
            print(f"   Name: {doctor_data['name']}")
        elif response.status_code == 400 and "already registered" in response.text:
            print("✅ Doctor account already exists!")
            print(f"   Email: {doctor_data['email']}")
            print(f"   Password: {doctor_data['password']}")
            print(f"   Name: {doctor_data['name']}")
        else:
            print(f"❌ Doctor account creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Doctor account creation error: {e}")

    print()

    # Test Patient Account
    patient_data = {
        "email": "patient@demo.com",
        "password": "demo123",
        "name": "Demo Patient",
        "dob": "1990-01-01"
    }

    print("🧪 Creating Patient Account...")
    try:
        response = requests.post(f"{base_url}/signup/patient/", json=patient_data)
        if response.status_code == 201:
            print("✅ Patient account created successfully!")
            print(f"   Email: {patient_data['email']}")
            print(f"   Password: {patient_data['password']}")
            print(f"   Name: {patient_data['name']}")
            print(f"   Date of Birth: {patient_data['dob']}")
        elif response.status_code == 400 and "already registered" in response.text:
            print("✅ Patient account already exists!")
            print(f"   Email: {patient_data['email']}")
            print(f"   Password: {patient_data['password']}")
            print(f"   Name: {patient_data['name']}")
            print(f"   Date of Birth: {patient_data['dob']}")
        else:
            print(f"❌ Patient account creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Patient account creation error: {e}")

    print()
    print("=" * 60)
    print("🎉 Test account creation completed!")

    print("\n📋 **Available Login Credentials:**")
    print("-" * 40)
    print("👨‍⚕️ **DOCTOR ACCOUNTS:**")
    print("   Email: doctor@demo.com")
    print("   Password: demo123")
    print("   Role: Can view all patients and predictions")
    print()
    print("👥 **PATIENT ACCOUNTS:**")
    print("   Email: patient@demo.com")
    print("   Password: demo123")
    print("   Role: Can upload images and view own results")
    print()
    print("📝 **EXISTING TEST ACCOUNTS:**")
    print("   Email: testdoctor@example.com")
    print("   Password: testpass123")
    print("   Email: testpatient@example.com")
    print("   Password: testpass123")

    print("\n🚀 **How to Login:**")
    print("1. Start the backend: python backend/manage.py runserver")
    print("2. Start the frontend: cd frontend && npm start")
    print("3. Go to http://localhost:3000")
    print("4. Use any of the credentials above to login")

if __name__ == "__main__":
    create_test_accounts()
