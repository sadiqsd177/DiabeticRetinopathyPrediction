#!/usr/bin/env python3
import os
import sys
import django
from django.conf import settings

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dr_backend.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

def create_simple_users():
    print("Creating simple Django users...")
    
    # Create doctor user
    try:
        doctor, created = User.objects.get_or_create(
            username='doctor@test.com',
            defaults={
                'email': 'doctor@test.com',
                'password': make_password('doctor123'),
                'first_name': 'Dr. John',
                'last_name': 'Smith',
                'is_staff': True
            }
        )
        if created:
            print("Created doctor: doctor@test.com / doctor123")
        else:
            print("Doctor already exists: doctor@test.com")
    except Exception as e:
        print(f"Error creating doctor: {e}")
    
    # Create patient users
    patients = [
        {'username': 'patient1@test.com', 'email': 'patient1@test.com', 'first_name': 'Alice', 'last_name': 'Johnson'},
        {'username': 'patient2@test.com', 'email': 'patient2@test.com', 'first_name': 'Bob', 'last_name': 'Wilson'},
        {'username': 'patient3@test.com', 'email': 'patient3@test.com', 'first_name': 'Carol', 'last_name': 'Davis'}
    ]
    
    for patient_data in patients:
        try:
            patient, created = User.objects.get_or_create(
                username=patient_data['username'],
                defaults={
                    'email': patient_data['email'],
                    'password': make_password('patient123'),
                    'first_name': patient_data['first_name'],
                    'last_name': patient_data['last_name']
                }
            )
            if created:
                print(f"Created patient: {patient_data['email']} / patient123")
            else:
                print(f"Patient already exists: {patient_data['email']}")
        except Exception as e:
            print(f"Error creating patient {patient_data['email']}: {e}")
    
    print("\nUsers created successfully!")
    print("\n📋 LOGIN CREDENTIALS:")
    print("=" * 50)
    print("DOCTOR LOGIN:")
    print("Email: doctor@test.com")
    print("Password: doctor123")
    print("\nPATIENT LOGINS:")
    print("Email: patient1@test.com | Password: patient123")
    print("Email: patient2@test.com | Password: patient123")
    print("Email: patient3@test.com | Password: patient123")
    print("=" * 50)

if __name__ == "__main__":
    create_simple_users()