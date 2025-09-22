#!/usr/bin/env python3
"""
Comprehensive MongoDB connection fix for Diabetic Retinopathy Prediction project
"""
import os
import sys
from pathlib import Path

def create_local_mongodb_setup():
    """Create a local MongoDB setup for development"""
    print("Setting up local MongoDB configuration...")

    # Update settings.py to use local MongoDB
    settings_path = Path("backend/dr_backend/settings.py")

    if settings_path.exists():
        with open(settings_path, 'r') as f:
            content = f.read()

        # Replace MongoDB connection with local setup
        new_content = content.replace(
            'MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://ss9234034_db_user:UtJQs2IF5XGkTcm7@cluster0.okiw3b9.mongodb.net/dr_db")',
            'MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/dr_db")'
        )

        with open(settings_path, 'w') as f:
            f.write(new_content)

        print("✅ Updated settings.py to use local MongoDB")
    else:
        print("❌ settings.py not found")

def create_sqlite_fallback():
    """Create SQLite fallback for development"""
    print("Setting up SQLite fallback configuration...")

    settings_path = Path("backend/dr_backend/settings.py")

    if settings_path.exists():
        with open(settings_path, 'r') as f:
            content = f.read()

        # Comment out MongoDB connection
        new_content = content.replace(
            'from mongoengine import connect\nMONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://ss9234034_db_user:UtJQs2IF5XGkTcm7@cluster0.okiw3b9.mongodb.net/dr_db")\nconnect(host=MONGO_URI, alias=\'default\')',
            '# MongoDB connection commented out for SQLite fallback\n# MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://ss9234034_db_user:UtJQs2IF5XGkTcm7@cluster0.okiw3b9.mongodb.net/dr_db")\n# connect(host=MONGO_URI, alias=\'default\')'
        )

        with open(settings_path, 'w') as f:
            f.write(new_content)

        print("✅ Commented out MongoDB connection for SQLite fallback")
    else:
        print("❌ settings.py not found")

def create_mongodb_models_fallback():
    """Create Django models as fallback to MongoDB models"""
    models_content = '''
from django.db import models
import datetime

class Doctor(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)  # hashed password
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return self.name

class Patient(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)  # hashed password
    name = models.CharField(max_length=255)
    dob = models.CharField(max_length=50, blank=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return self.name

class Prediction(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    uploaded_image = models.CharField(max_length=500)  # path to uploaded image
    result = models.FloatField()  # model prediction (0-4 for DR severity)
    doctor_feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return f"Prediction for {self.patient.name} - {self.result}"
'''

    models_path = Path("backend/app/django_models.py")
    with open(models_path, 'w') as f:
        f.write(models_content)

    print("✅ Created Django models fallback in backend/app/django_models.py")

def update_views_for_sqlite():
    """Update views to work with SQLite instead of MongoDB"""
    views_path = Path("backend/app/views.py")

    if views_path.exists():
        with open(views_path, 'r') as f:
            content = f.read()

        # Replace MongoDB imports with Django imports
        new_content = content.replace(
            'from .models import Doctor, Patient, Prediction',
            'from .django_models import Doctor, Patient, Prediction\nfrom django.shortcuts import get_object_or_404'
        )

        # Add basic error handling for database operations
        new_content = new_content.replace(
            'def get(self, request):',
            '''def get(self, request):
        try:'''
        )

        # Add exception handling
        new_content = new_content.replace(
            'return Response({"patients": patients_data})',
            '''        except Exception as e:
            return Response({"error": str(e)}, status=500)

        return Response({"patients": patients_data})'''
        )

        with open(views_path, 'w') as f:
            f.write(new_content)

        print("✅ Updated views.py for SQLite compatibility")
    else:
        print("❌ views.py not found")

def main():
    print("🔧 MongoDB Connection Fix for Diabetic Retinopathy Prediction")
    print("=" * 60)

    print("\nChoose your preferred solution:")
    print("1. Use local MongoDB (requires MongoDB installed locally)")
    print("2. Use SQLite fallback (recommended for development)")
    print("3. Fix MongoDB Atlas connection (requires Atlas account)")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":
        create_local_mongodb_setup()
        print("\n✅ Local MongoDB setup complete!")
        print("Next steps:")
        print("1. Install MongoDB locally: https://docs.mongodb.com/manual/installation/")
        print("2. Start MongoDB service")
        print("3. Run: python manage.py runserver")

    elif choice == "2":
        create_sqlite_fallback()
        create_mongodb_models_fallback()
        update_views_for_sqlite()
        print("\n✅ SQLite fallback setup complete!")
        print("Next steps:")
        print("1. Run: python manage.py makemigrations")
        print("2. Run: python manage.py migrate")
        print("3. Run: python manage.py runserver")

    elif choice == "3":
        print("\n🔧 MongoDB Atlas Setup Instructions:")
        print("1. Go to https://cloud.mongodb.com/")
        print("2. Sign in to your MongoDB Atlas account")
        print("3. Navigate to Network Access and add your IP address")
        print("4. Go to Database Access and verify your user credentials")
        print("5. Make sure the database 'dr_db' exists")
        print("6. Update the MONGO_URI in .env file if needed")
        print("7. Restart your Django server")

    else:
        print("❌ Invalid choice. Please run the script again.")

if __name__ == "__main__":
    main()
