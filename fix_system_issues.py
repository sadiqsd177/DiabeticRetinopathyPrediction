#!/usr/bin/env python3
"""
Fix System Issues for Diabetic Retinopathy Prediction
"""
import os
import sys
import django
import sqlite3
from pathlib import Path

# Setup Django
sys.path.append('backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dr_backend.settings')
django.setup()

from app.django_models import Doctor, Patient
from django.contrib.auth.hashers import make_password

def create_test_users():
    """Create test users for login testing"""
    print("Creating test users...")
    
    # Create test doctor
    try:
        doctor = Doctor.objects.get(email="doctor@test.com")
        print("Test doctor already exists")
    except Doctor.DoesNotExist:
        doctor = Doctor(
            email="doctor@test.com",
            password=make_password("testpass123"),
            name="Test Doctor"
        )
        doctor.save()
        print("Test doctor created")
    
    # Create test patient  
    try:
        patient = Patient.objects.get(email="patient@test.com")
        print("Test patient already exists")
    except Patient.DoesNotExist:
        patient = Patient(
            email="patient@test.com",
            password=make_password("testpass123"),
            name="Test Patient",
            dob="1980-01-01"
        )
        patient.save()
        print("Test patient created")

def check_model_file():
    """Check if ML model file exists and is valid"""
    model_path = Path("backend/app/ml_model/dr_model.joblib")
    if model_path.exists():
        size = model_path.stat().st_size
        print(f"ML model file exists: {size} bytes")
        return True
    else:
        print("ML model file missing - need to train model")
        return False

def create_startup_script():
    """Create a startup script for easy system launch"""
    startup_script = """@echo off
echo Starting Diabetic Retinopathy Prediction System...

echo Starting Backend Server...
start "Backend" cmd /k "cd backend && python manage.py runserver"

timeout /t 3

echo Starting Frontend Server...
start "Frontend" cmd /k "cd frontend && npm start"

echo System started! 
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to run system health check...
pause
python system_health_check.py
"""
    
    with open("start_system.bat", "w") as f:
        f.write(startup_script)
    print("Created start_system.bat for easy startup")

def main():
    print("FIXING DIABETIC RETINOPATHY SYSTEM ISSUES")
    print("=" * 50)
    
    # Fix 1: Create test users for login
    create_test_users()
    
    # Fix 2: Check ML model
    model_ok = check_model_file()
    if not model_ok:
        print("Run: cd ml && python train_with_csv_data.py")
    
    # Fix 3: Create startup script
    create_startup_script()
    
    print("\n" + "=" * 50)
    print("FIXES APPLIED:")
    print("+ Test users created for login testing")
    print("+ ML model status checked")
    print("+ Startup script created")
    print("\nTo start the system:")
    print("1. Run: start_system.bat")
    print("2. Or manually:")
    print("   - Backend: cd backend && python manage.py runserver")
    print("   - Frontend: cd frontend && npm start")

if __name__ == "__main__":
    main()