from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class SimpleLoginView(APIView):
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response({"error": "Email and password are required."}, 
                          status=status.HTTP_400_BAD_REQUEST)

        try:
            # Find user by email
            user = User.objects.get(email=email)
            
            # Check password
            if user.check_password(password):
                # Determine user type based on email or staff status
                user_type = "doctor" if user.is_staff or "doctor" in email else "patient"
                
                return Response({
                    "message": f"{user_type.title()} login successful",
                    "user_type": user_type,
                    "token": str(user.id),
                    "user_id": user.id,
                    "name": f"{user.first_name} {user.last_name}".strip()
                }, status=status.HTTP_200_OK)
            else:
                return Response({"error": "Invalid email or password."}, 
                              status=status.HTTP_401_UNAUTHORIZED)
                
        except User.DoesNotExist:
            return Response({"error": "Invalid email or password."}, 
                          status=status.HTTP_401_UNAUTHORIZED)
        except Exception as e:
            return Response({"error": f"Login failed: {str(e)}"}, 
                          status=status.HTTP_500_INTERNAL_SERVER_ERROR)