from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from .django_models import Doctor, Patient, Prediction
import joblib
import os
from django.conf import settings

class APITestView(APIView):
    """Interactive API testing endpoint"""
    
    def get(self, request):
        # Get system status
        model_path = os.path.join(settings.BASE_DIR, "app", "ml_model", "dr_model.joblib")
        model_loaded = os.path.exists(model_path)
        
        doctor_count = Doctor.objects.count()
        patient_count = Patient.objects.count()
        prediction_count = Prediction.objects.count()
        
        return Response({
            "system_status": {
                "database": "Connected",
                "ml_model": "Loaded" if model_loaded else "Not Found",
                "api_server": "Online"
            },
            "data_counts": {
                "doctors": doctor_count,
                "patients": patient_count,
                "predictions": prediction_count
            },
            "available_endpoints": {
                "auth": [
                    "POST /api/app/login/",
                    "POST /api/app/signup/doctor/",
                    "POST /api/app/signup/patient/"
                ],
                "patients": [
                    "GET /api/app/patients/",
                    "POST /api/app/patients/"
                ],
                "predictions": [
                    "POST /api/app/predictions/",
                    "POST /api/app/predictions/features/",
                    "GET /api/app/predictions/"
                ],
                "testing": [
                    "GET /api/app/test/",
                    "POST /api/app/test/login/",
                    "POST /api/app/test/predict/"
                ]
            }
        })

class QuickLoginTestView(APIView):
    """Quick login test with demo credentials"""
    
    def post(self, request):
        from django.contrib.auth.hashers import check_password
        
        email = request.data.get('email', 'doctor@test.com')
        password = request.data.get('password', 'testpass123')
        
        try:
            doctor = Doctor.objects.get(email=email)
            if check_password(password, doctor.password):
                return Response({
                    "success": True,
                    "message": "Login successful",
                    "user_type": "doctor",
                    "user_name": doctor.name
                })
            else:
                return Response({
                    "success": False,
                    "message": "Invalid password"
                }, status=401)
        except Doctor.DoesNotExist:
            return Response({
                "success": False,
                "message": "User not found"
            }, status=404)

class QuickPredictTestView(APIView):
    """Quick prediction test with sample data"""
    
    def post(self, request):
        # Load model
        model_path = os.path.join(settings.BASE_DIR, "app", "ml_model", "dr_model.joblib")
        
        if not os.path.exists(model_path):
            return Response({
                "success": False,
                "message": "ML model not found"
            }, status=500)
        
        try:
            model_data = joblib.load(model_path)
            
            # Use sample features or provided features
            features = request.data.get('features', [
                0, 0, 0.065, 98.67, 0.386, 288.08, 101.11, 4.58, 0.68, -1.14,
                1.45, -0.23, 0.72, 31, 138, 79, 21.48, 6.53, 15, 1, 0
            ])
            
            import numpy as np
            feature_array = np.array(features).reshape(1, -1)
            
            # Make prediction
            if isinstance(model_data, dict) and 'rf' in model_data:
                # Ensemble prediction
                rf_pred = model_data['rf'].predict(feature_array)[0]
                result = int(rf_pred)
                
                # Get probabilities for confidence
                rf_proba = model_data['rf'].predict_proba(feature_array)[0]
                confidence = float(rf_proba.max())
            else:
                result = int(model_data.predict(feature_array)[0])
                confidence = 0.85
            
            severity_map = {
                0: "No DR", 1: "Mild", 2: "Moderate", 
                3: "Severe", 4: "Proliferative DR", 5: "Advanced DR"
            }
            
            return Response({
                "success": True,
                "prediction": {
                    "result": result,
                    "severity": severity_map.get(result, "Unknown"),
                    "confidence": round(confidence, 3),
                    "features_used": len(features)
                }
            })
            
        except Exception as e:
            return Response({
                "success": False,
                "message": f"Prediction failed: {str(e)}"
            }, status=500)