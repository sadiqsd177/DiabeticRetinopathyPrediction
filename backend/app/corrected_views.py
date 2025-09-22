from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import check_password, make_password
from django.conf import settings
from .django_models import Doctor, Patient, Prediction
from django.shortcuts import get_object_or_404
from .serializers import DoctorSerializer, PatientSerializer, PredictionSerializer

from mongoengine import DoesNotExist

import joblib
import numpy as np
from PIL import Image
import os

# ------------------------
# Load trained DR model safely
# ------------------------
MODEL_PATH = os.path.join(settings.BASE_DIR, "app", "ml_model", "dr_model.joblib")
dr_model = None
if os.path.exists(MODEL_PATH) and os.path.getsize(MODEL_PATH) > 0:
    try:
        model_data = joblib.load(MODEL_PATH)
        if isinstance(model_data, dict) and 'rf' in model_data:
            # Ensemble model
            dr_model = model_data
        else:
            # Single model
            dr_model = model_data
        print("Model loaded successfully")
    except Exception as e:
        print(f"Error loading model: {e}")
        dr_model = None
else:
    print("Warning: Model file not found or empty. Train and save the model first.")


# ------------------------
# Doctor Signup API
# ------------------------
class DoctorSignupView(APIView):
    def post(self, request):
        data = request.data
        email = data.get('email')
        password = data.get('password')
        name = data.get('name')

        if not email or not password or not name:
            return Response({'error': 'All fields are required.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            Doctor.objects.get(email=email)
            return Response({'error': 'Email already registered.'}, status=400)
        except Doctor.DoesNotExist:
            pass

        doctor = Doctor(
            email=email,
            password=make_password(password),
            name=name
        )
        doctor.save()
        return Response({'message': 'Doctor registered successfully.'}, status=status.HTTP_201_CREATED)


# ------------------------
# Patient Signup API
# ------------------------
class PatientSignupView(APIView):
    def post(self, request):
        data = request.data
        email = data.get('email')
        password = data.get('password')
        name = data.get('name')
        dob = data.get('dob', '')
        doctor_id = data.get('doctor')

        if not email or not password or not name:
            return Response({'error': 'All fields are required.'}, status=status.HTTP_400_BAD_REQUEST)

        # FIXED: Proper unique email check
        try:
            Patient.objects.get(email=email)
            return Response({'error': 'Email already registered.'}, status=status.HTTP_400_BAD_REQUEST)
        except Patient.DoesNotExist:
            pass

        # Optional doctor
        doctor = None
        if doctor_id:
            try:
                doctor = Doctor.objects.get(id=doctor_id)
            except DoesNotExist:
                return Response({'error': 'Doctor not found.'}, status=500)
        patient = Patient(
            email=email,
            password=make_password(password),  # store hashed password
            name=name,
            dob=dob,
            doctor=doctor
        )
        patient.save()

        return Response({'message': 'Patient registered successfully.'}, status=status.HTTP_201_CREATED)


# ------------------------
# Prediction Upload + ML inference
# ------------------------
class PredictionView(APIView):
    permission_classes = []
    parser_classes = [MultiPartParser, FormParser]  # Handle file uploads

    def preprocess_image(self, uploaded_file):
        """Preprocess uploaded image for model prediction"""
        img = Image.open(uploaded_file).convert("RGB")
        img = img.resize((224, 224))  # adjust to your model input size
        img_array = np.array(img) / 255.0  # normalize

        # For feature-based models, we need to extract features
        # This is a simplified feature extraction - replace with actual feature extraction
        features = self.extract_features_from_image(img_array)
        return features.reshape(1, -1)

    def extract_features_from_image(self, img_array):
        """Extract features from image (simplified version)"""
        # This is a placeholder - in real implementation, you would extract
        # actual medical features like exudates, hemorrhages, etc.
        # For now, we'll use statistical features
        features = []

        # Basic statistical features
        features.extend([
            np.mean(img_array),
            np.std(img_array),
            np.min(img_array),
            np.max(img_array),
            np.median(img_array)
        ])

        # Add more features to match expected input size
        # This should be replaced with actual medical feature extraction
        while len(features) < 20:  # Assuming 20 features minimum
            features.append(np.random.random())  # Placeholder

        return np.array(features[:20])  # Limit to expected size

    def post(self, request):
        if dr_model is None:
            return Response({"error": "ML model not loaded. Train and save it first."}, status=500)

        patient_id = request.data.get('patient')
        uploaded_file = request.FILES.get('uploaded_image')
        doctor_feedback = request.data.get('doctor_feedback', '')

        # Validate patient
        try:
            patient = Patient.objects.get(id=patient_id)
        except DoesNotExist:
            return Response({"error": "Patient not found"}, status=404)

        if not uploaded_file:
            return Response({"error": "No image uploaded"}, status=400)

        # Preprocess image
        img_array = self.preprocess_image(uploaded_file)

        # Run ML model
        try:
            if isinstance(dr_model, dict) and 'rf' in dr_model:
                # Ensemble prediction
                # Scale features for logistic regression
                img_array_scaled = dr_model['scaler'].transform(img_array)

                rf_pred = dr_model['rf'].predict_proba(img_array)
                lgbm_pred = dr_model['lgbm'].predict_proba(img_array)
                log_pred = dr_model['log'].predict_proba(img_array_scaled)

                # Average probabilities
                avg_probs = (rf_pred + lgbm_pred + log_pred) / 3.0
                result = avg_probs.argmax(axis=1)[0]
                confidence = float(avg_probs.max())
            else:
                # Single model prediction
                result = dr_model.predict(img_array)[0]
                confidence = 0.8  # Default confidence
        except Exception as e:
            return Response({"error": f"Model prediction failed: {str(e)}"}, status=500)

        # Save uploaded file locally
        relative_path = os.path.join("uploads", uploaded_file.name)
        upload_dir = os.path.join(settings.MEDIA_ROOT, "uploads")
        os.makedirs(upload_dir, exist_ok=True)
        file_path = os.path.join(settings.MEDIA_ROOT, relative_path)
        with open(file_path, 'wb+') as f:
            for chunk in uploaded_file.chunks():
                f.write(chunk)

        # Save prediction in DB
        prediction = Prediction(
            patient=patient,
            uploaded_image=relative_path,
            result=float(result),
            doctor_feedback=doctor_feedback
        )
        prediction.save()

        return Response({
            "message": "Prediction saved successfully",
            "result": float(result),
            "confidence": confidence if 'confidence' in locals() else 0.8,
            "severity": self.get_severity_text(result)
        })

    def get_severity_text(self, result):
        """Convert numeric result to severity text"""
        severity_map = {
            0: "No DR",
            1: "Mild",
            2: "Moderate",
            3: "Severe",
            4: "Proliferative DR"
        }
        return severity_map.get(int(result), "Unknown")

    def get(self, request, patient_id=None):
        if patient_id:
            predictions = Prediction.objects.filter(patient_id=patient_id)
        else:
            predictions = Prediction.objects.all()
        serializer = PredictionSerializer(predictions, many=True)
        return Response(serializer.data)


# ------------------------
# Patient List and Create API
# ------------------------
class PatientListView(APIView):
    def get(self, request):
        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            patient = Patient(
                email=serializer.validated_data['email'],
                password=make_password('defaultpassword'),  # or handle properly
                name=serializer.validated_data['name'],
                dob=serializer.validated_data.get('dob'),
                doctor=serializer.validated_data.get('doctor')
            )
            patient.save()
            serializer = PatientSerializer(patient)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ------------------------
# Training script (run separately, not inside Django)
# ------------------------
def train_model():
    """
    Train and save a simple model.
    Replace this with your actual diabetic retinopathy training pipeline.
    """
    from sklearn.datasets import load_iris
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split

    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    save_path = os.path.join(settings.BASE_DIR, "app", "ml_model", "dr_model.joblib")
    joblib.dump(model, save_path)
    print(f"✅ Model trained and saved at {save_path}")

# ------------------------
# JWT Login API
# ------------------------
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

@method_decorator(csrf_exempt, name='dispatch')
class LoginView(APIView):
    """
    JWT-based login endpoint for doctors and patients.
    """
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response({"error": "Email and password are required."},
                            status=status.HTTP_400_BAD_REQUEST)

        # Check Doctor
        try:
            doctor = Doctor.objects.get(email=email)
            if doctor and check_password(password, doctor.password):
                refresh = RefreshToken.for_user(doctor)
                return Response({
                    "message": "Doctor login successful",
                    "user_type": "doctor",
                    "token": str(refresh.access_token),
                    "refresh_token": str(refresh)
                }, status=status.HTTP_200_OK)
        except Doctor.DoesNotExist:
            pass

        # Check Patient
        try:
            patient = Patient.objects.get(email=email)
            if patient and check_password(password, patient.password):
                refresh = RefreshToken.for_user(patient)
                return Response({
                    "message": "Patient login successful",
                    "user_type": "patient",
                    "token": str(refresh.access_token),
                    "refresh_token": str(refresh)
                }, status=status.HTTP_200_OK)
        except Patient.DoesNotExist:
            pass

        return Response({"error": "Invalid email or password."},
                        status=status.HTTP_401_UNAUTHORIZED)
