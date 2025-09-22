from rest_framework import serializers
from .django_models import Doctor, Patient, Prediction

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id', 'email', 'name', 'created_at']

class PatientSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    
    class Meta:
        model = Patient
        fields = ['id', 'email', 'name', 'dob', 'doctor', 'doctor_name', 'created_at']

class PredictionSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    patient_email = serializers.CharField(source='patient.email', read_only=True)
    
    class Meta:
        model = Prediction
        fields = ['id', 'patient', 'patient_name', 'patient_email', 'uploaded_image', 'result', 'doctor_feedback', 'created_at']