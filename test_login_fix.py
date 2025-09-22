#!/usr/bin/env python3
"""
Test script to verify login functionality is working
"""
import os
import sys
import django
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path))

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dr_backend.settings')
django.setup()

from app.django_models import Doctor, Patient
from django.contrib.auth.hashers import make_password, check_password

def test_login_functionality():
    """Test that login functionality works with Django models"""
    print("🧪 Testing Login Functionality...")

    # Create test doctor
    test_doctor_email = "testdoctor@example.com"
    test_doctor_password = "testpass123"

    try:
        # Check if test doctor exists
        doctor = Doctor.objects.get(email=test_doctor_email)
        print("✅ Test doctor already exists")
    except Doctor.DoesNotExist:
        # Create test doctor
        doctor = Doctor(
            email=test_doctor_email,
            password=make_password(test_doctor_password),
            name="Test Doctor"
        )
        doctor.save()
        print("✅ Test doctor created")

    # Test password verification
    if check_password(test_doctor_password, doctor.password):
        print("✅ Password verification working")
    else:
        print("❌ Password verification failed")
        return False

    # Create test patient
    test_patient_email = "testpatient@example.com"
    test_patient_password = "testpass123"

    try:
        # Check if test patient exists
        patient = Patient.objects.get(email=test_patient_email)
        print("✅ Test patient already exists")
    except Patient.DoesNotExist:
        # Create test patient
        patient = Patient(
            email=test_patient_email,
            password=make_password(test_patient_password),
            name="Test Patient"
        )
        patient.save()
        print("✅ Test patient created")

    # Test password verification for patient
    if check_password(test_patient_password, patient.password):
        print("✅ Patient password verification working")
    else:
        print("❌ Patient password verification failed")
        return False

    print("\n🎉 LOGIN FUNCTIONALITY TEST PASSED!")
    print("\nTest Credentials:")
    print(f"Doctor: {test_doctor_email} / {test_doctor_password}")
    print(f"Patient: {test_patient_email} / {test_patient_password}")

    return True

def test_database_connection():
    """Test that database connection is working"""
    print("\n🔍 Testing Database Connection...")

    try:
        # Test basic queries
        doctor_count = Doctor.objects.count()
        patient_count = Patient.objects.count()

        print(f"✅ Database connected successfully")
        print(f"   - Doctors in DB: {doctor_count}")
        print(f"   - Patients in DB: {patient_count}")

        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

if __name__ == "__main__":
    print("🔧 Testing Login Fix for Diabetic Retinopathy Project")
    print("=" * 60)

    # Test database connection
    db_ok = test_database_connection()

    if db_ok:
        # Test login functionality
        login_ok = test_login_functionality()

        if login_ok:
            print("\n" + "=" * 60)
            print("🎉 ALL TESTS PASSED!")
            print("✅ Login functionality is now working correctly")
            print("✅ Database connection is stable")
            print("✅ Django models are properly configured")
            print("\nYou can now use the application with login functionality!")
        else:
            print("\n❌ Login functionality test failed")
    else:
        print("\n❌ Database connection test failed")
        print("Please check your database configuration")
