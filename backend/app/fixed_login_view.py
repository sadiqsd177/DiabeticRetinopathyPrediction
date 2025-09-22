from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import check_password
from .django_models import Doctor, Patient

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
