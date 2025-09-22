from rest_framework.views import APIView
from rest_framework.response import Response
from django.db import connection
from .django_models import Doctor, Patient, Prediction
import os
import joblib
from django.conf import settings

class SystemStatusView(APIView):
    """Professional system status endpoint"""
    
    def get(self, request):
        # Database stats
        try:
            doctor_count = Doctor.objects.count()
            patient_count = Patient.objects.count()
            prediction_count = Prediction.objects.count()
            db_status = "Connected"
        except Exception:
            doctor_count = patient_count = prediction_count = 0
            db_status = "Error"
        
        # ML Model status
        model_path = os.path.join(settings.BASE_DIR, "app", "ml_model", "dr_model.joblib")
        ml_status = "Loaded" if os.path.exists(model_path) else "Not Found"
        
        # System metrics
        status_data = {
            "system": {
                "status": "Online",
                "version": "1.0.0",
                "environment": "Development"
            },
            "database": {
                "status": db_status,
                "doctors": doctor_count,
                "patients": patient_count,
                "predictions": prediction_count
            },
            "ml_engine": {
                "status": ml_status,
                "model_type": "Ensemble (RF + LightGBM + LogReg)",
                "features_supported": 23
            },
            "api_endpoints": {
                "authentication": "/api/app/login/",
                "patients": "/api/app/patients/",
                "predictions": "/api/app/predictions/",
                "feature_prediction": "/api/app/predictions/features/"
            }
        }
        
        return Response(status_data)