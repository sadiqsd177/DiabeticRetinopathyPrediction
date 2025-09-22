from django.urls import path
from .views import DoctorSignupView, PatientSignupView, PredictionView, LoginView, PatientListView
from .feature_prediction import FeaturePredictionView
from .system_status import SystemStatusView
from .api_test_views import APITestView, QuickLoginTestView, QuickPredictTestView

urlpatterns = [
    path('signup/doctor/', DoctorSignupView.as_view()),
    path('signup/patient/', PatientSignupView.as_view()),
    path('login/', LoginView.as_view()),
    path('predictions/', PredictionView.as_view()),
    path('predictions/features/', FeaturePredictionView.as_view()),
    path('patients/', PatientListView.as_view()),
    path('status/', SystemStatusView.as_view()),
    # Working test endpoints
    path('test/', APITestView.as_view()),
    path('test/login/', QuickLoginTestView.as_view()),
    path('test/predict/', QuickPredictTestView.as_view()),
]
