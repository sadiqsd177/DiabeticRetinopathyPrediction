from django.db import models
import datetime

class Doctor(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return self.name

class Patient(models.Model):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    dob = models.CharField(max_length=50, blank=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return self.name

class Prediction(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    uploaded_image = models.CharField(max_length=500)
    result = models.FloatField()
    doctor_feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return f"Prediction for {self.patient.name} - {self.result}"