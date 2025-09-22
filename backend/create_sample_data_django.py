#!/usr/bin/env python3
import os
import sys
import django
from django.conf import settings

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dr_backend.settings')
django.setup()

from app.django_models import Doctor, Patient, Prediction
from django.contrib.auth.hashers import make_password
import datetime

def create_sample_data():
    print("Creating sample data for Django models...")
    
    # Create doctor
    doctor, created = Doctor.objects.get_or_create(
        email="doctor@test.com",
        defaults={
            'password': make_password("doctor123"),
            'name': "Dr. John Smith"
        }
    )
    if created:
        print("Created doctor: doctor@test.com / doctor123")
    else:
        print("Doctor already exists: doctor@test.com")
    
    # Create patients with predictions
    patients_data = [
        {
            "email": "patient1@test.com",
            "password": "patient123",
            "name": "Alice Johnson",
            "dob": "1985-03-15",
            "predictions": [
                {"result": 0, "feedback": "No signs of DR detected"},
                {"result": 1, "feedback": "Mild DR - monitor closely"}
            ]
        },
        {
            "email": "patient2@test.com", 
            "password": "patient123",
            "name": "Bob Wilson",
            "dob": "1978-07-22",
            "predictions": [
                {"result": 2, "feedback": "Moderate DR - treatment recommended"},
                {"result": 3, "feedback": "Severe DR - urgent referral needed"}
            ]
        },
        {
            "email": "patient3@test.com",
            "password": "patient123", 
            "name": "Carol Davis",
            "dob": "1992-11-08",
            "predictions": [
                {"result": 0, "feedback": "Normal retina"},
                {"result": 1, "feedback": "Early signs detected"}
            ]
        }
    ]
    
    for patient_data in patients_data:
        patient, created = Patient.objects.get_or_create(
            email=patient_data["email"],
            defaults={
                'password': make_password(patient_data["password"]),
                'name': patient_data["name"],
                'dob': patient_data["dob"],
                'doctor': doctor
            }
        )
        
        if created:
            print(f"Created patient: {patient_data['name']}")
            
            # Add predictions
            for pred_data in patient_data["predictions"]:
                prediction = Prediction(
                    patient=patient,
                    uploaded_image="sample_image.jpg",
                    result=pred_data["result"],
                    doctor_feedback=pred_data["feedback"]
                )
                prediction.save()
            print(f"   Added {len(patient_data['predictions'])} predictions")
        else:
            print(f"Patient already exists: {patient_data['name']}")
    
    print("\nSample data created successfully!")
    print("\nLOGIN CREDENTIALS:")
    print("=" * 50)
    print("DOCTOR LOGIN:")
    print("Email: doctor@test.com")
    print("Password: doctor123")
    print("\nPATIENT LOGINS:")
    for p in patients_data:
        print(f"Email: {p['email']} | Password: {p['password']} | Name: {p['name']}")
    print("=" * 50)

if __name__ == "__main__":
    create_sample_data()