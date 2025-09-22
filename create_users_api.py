#!/usr/bin/env python3
"""
Create sample users via API calls
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/app"

def create_users():
    print("Creating sample users via API...")
    
    # Create doctor
    doctor_data = {
        "email": "doctor@test.com",
        "password": "doctor123", 
        "name": "Dr. John Smith"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/signup/doctor/", json=doctor_data)
        if response.status_code in [200, 201]:
            print("✅ Created doctor: doctor@test.com / doctor123")
        else:
            print(f"Doctor creation response: {response.text}")
    except Exception as e:
        print(f"Error creating doctor: {e}")
    
    # Create patients
    patients = [
        {
            "email": "patient1@test.com",
            "password": "patient123",
            "name": "Alice Johnson",
            "dob": "1985-03-15"
        },
        {
            "email": "patient2@test.com",
            "password": "patient123", 
            "name": "Bob Wilson",
            "dob": "1978-07-22"
        },
        {
            "email": "patient3@test.com",
            "password": "patient123",
            "name": "Carol Davis", 
            "dob": "1992-11-08"
        }
    ]
    
    for patient in patients:
        try:
            response = requests.post(f"{BASE_URL}/signup/patient/", json=patient)
            if response.status_code in [200, 201]:
                print(f"✅ Created patient: {patient['email']} / {patient['password']}")
            else:
                print(f"Patient creation response: {response.text}")
        except Exception as e:
            print(f"Error creating patient {patient['email']}: {e}")
    
    print("\n🎉 Sample users created!")
    print("\n📋 LOGIN CREDENTIALS:")
    print("=" * 50)
    print("DOCTOR LOGIN:")
    print("Email: doctor@test.com")
    print("Password: doctor123")
    print("\nPATIENT LOGINS:")
    print("Email: patient1@test.com | Password: patient123 | Name: Alice Johnson")
    print("Email: patient2@test.com | Password: patient123 | Name: Bob Wilson")
    print("Email: patient3@test.com | Password: patient123 | Name: Carol Davis")
    print("=" * 50)
    print("\n🔗 Access the application at: http://localhost:3000")

if __name__ == "__main__":
    create_users()