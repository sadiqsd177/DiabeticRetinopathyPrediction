from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Patient, Prediction
from mongoengine import DoesNotExist
import joblib
import numpy as np
import os
from django.conf import settings

# Load the ensemble model
MODEL_PATH = os.path.join(settings.BASE_DIR, "app", "ml_model", "dr_model.joblib")
dr_model = None
if os.path.exists(MODEL_PATH):
    try:
        dr_model = joblib.load(MODEL_PATH)
        print("Ensemble model loaded for feature prediction")
        if isinstance(dr_model, dict):
            print(f"Features expected: {len(dr_model.get('feature_names', []))}")
    except Exception as e:
        print(f"Error loading model: {e}")

class FeaturePredictionView(APIView):
    """
    API endpoint for feature-based prediction using CSV data format
    """
    permission_classes = []

    def post(self, request):
        if dr_model is None:
            return Response({"error": "ML model not loaded"}, status=500)

        patient_id = request.data.get('patient')
        features = request.data.get('features')  # List of feature values
        doctor_feedback = request.data.get('doctor_feedback', '')

        # Validate patient
        try:
            patient = Patient.objects.get(id=patient_id)
        except DoesNotExist:
            return Response({"error": "Patient not found"}, status=404)

        if not features or not isinstance(features, list):
            return Response({"error": "Features array required"}, status=400)

        try:
            # Convert features to numpy array
            feature_array = np.array(features, dtype=float).reshape(1, -1)
            
            # Ensure we have the right number of features
            if isinstance(dr_model, dict) and 'feature_names' in dr_model:
                expected_features = len(dr_model['feature_names'])
                if feature_array.shape[1] != expected_features:
                    return Response({
                        "error": f"Expected {expected_features} features, got {feature_array.shape[1]}",
                        "expected_features": dr_model['feature_names']
                    }, status=400)

            # Make prediction with ensemble model
            if isinstance(dr_model, dict) and 'rf' in dr_model:
                # Scale features for logistic regression
                feature_array_scaled = dr_model['scaler'].transform(feature_array)
                
                # Get predictions from all models
                rf_pred = dr_model['rf'].predict(feature_array)[0]
                lgbm_pred = dr_model['lgbm'].predict(feature_array)[0]
                log_pred = dr_model['log'].predict(feature_array_scaled)[0]
                
                # Ensemble prediction (majority vote)
                votes = [rf_pred, lgbm_pred, log_pred]
                result = max(set(votes), key=votes.count)
                
                # Get confidence from probabilities
                rf_proba = dr_model['rf'].predict_proba(feature_array)[0]
                confidence = float(rf_proba.max())
            else:
                # Fallback to single model
                result = dr_model.predict(feature_array)[0]
                confidence = 0.8

            # Save prediction
            prediction = Prediction(
                patient=patient,
                uploaded_image="feature_based_prediction",
                result=float(result),
                doctor_feedback=doctor_feedback
            )
            prediction.save()

            severity_map = {
                0: "No DR", 1: "Mild", 2: "Moderate", 
                3: "Severe", 4: "Proliferative DR", 5: "Advanced DR"
            }
            
            return Response({
                "message": "Feature-based prediction completed",
                "result": float(result),
                "confidence": confidence,
                "severity": severity_map.get(int(result), "Unknown"),
                "prediction_id": str(prediction.id)
            })

        except Exception as e:
            return Response({"error": f"Prediction failed: {str(e)}"}, status=500)

    def get(self, request):
        """Get information about expected features"""
        if dr_model and isinstance(dr_model, dict):
            return Response({
                "feature_names": dr_model.get('feature_names', []),
                "expected_features": len(dr_model.get('feature_names', [])),
                "classes": dr_model.get('classes', [0, 1, 2, 3, 4, 5]),
                "sample_features": "Provide features in order: exudates_count, hemorrhages_count, microaneurysms_count, vessel_tortuosity, bifurcation_angle, faz_area, macular_thickness, rnfl_thickness, texture_glcm_contrast, texture_gabor_response, deep_feature_1, deep_feature_2, deep_feature_3, image_quality_score, age, systolic_bp, diastolic_bp, bmi, hba1c, diabetes_duration, history_hypertension, smoking_status"
            })
        else:
            return Response({
                "error": "Model not loaded or feature information not available"
            }, status=500)