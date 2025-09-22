#!/usr/bin/env python3
"""
Create sample users for testing the application
"""
import os
import sys
import django
from django.conf import settings

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dr_backend.settings')
django.setup()

from app.models import Doctor, Patient
from django.contrib.auth.hashers import make_password

def create_sample_users():
    print("Creating sample users...")
    
    # Create sample doctor
    try:
        doctor = Doctor.objects(email="doctor@test.com").first()
        if not doctor:
            doctor = Doctor(
                email="doctor@test.com",
                password=make_password("doctor123"),
                name="Dr. John Smith"
            )
            doctor.save()
            print("✅ Created doctor: doctor@test.com / doctor123")
        else:
            print("✅ Doctor already exists: doctor@test.com")
    except Exception as e:
        print(f"❌ Error creating doctor: {e}")
    
    # Create sample patients
    patients_data = [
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
    
    for patient_data in patients_data:
        try:
            patient = Patient.objects(email=patient_data["email"]).first()
            if not patient:
                patient = Patient(
                    email=patient_data["email"],
                    password=make_password(patient_data["password"]),
                    name=patient_data["name"],
                    dob=patient_data["dob"],
                    doctor=doctor  # Assign to the sample doctor
                )
                patient.save()
                print(f"✅ Created patient: {patient_data['email']} / {patient_data['password']}")
            else:
                print(f"✅ Patient already exists: {patient_data['email']}")
        except Exception as e:
            print(f"❌ Error creating patient {patient_data['email']}: {e}")
    
    print("\n🎉 Sample users created successfully!")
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

if __name__ == "__main__":
    create_sample_users()