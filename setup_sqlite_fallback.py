#!/usr/bin/env python3
"""
Automatic SQLite fallback setup for Diabetic Retinopathy Prediction project
"""
import os
import sys
from pathlib import Path

def main():
    print("🔧 Setting up SQLite fallback for development...")

    # 1. Comment out MongoDB connection in settings.py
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
        print("✅ Commented out MongoDB connection")

    # 2. Create Django models fallback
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
    print("✅ Created Django models fallback")

    # 3. Update views.py to use Django models
    views_path = Path("backend/app/views.py")
    if views_path.exists():
        with open(views_path, 'r') as f:
            content = f.read()

        # Replace MongoDB imports with Django imports
        new_content = content.replace(
            'from .models import Doctor, Patient, Prediction',
            'from .django_models import Doctor, Patient, Prediction\nfrom django.shortcuts import get_object_or_404'
        )

        with open(views_path, 'w') as f:
            f.write(new_content)
        print("✅ Updated views.py for Django models")

    print("\n✅ SQLite fallback setup complete!")
    print("\nNext steps:")
    print("1. cd backend")
    print("2. python manage.py makemigrations")
    print("3. python manage.py migrate")
    print("4. python manage.py runserver")

if __name__ == "__main__":
    main()
