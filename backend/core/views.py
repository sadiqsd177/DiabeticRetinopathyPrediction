# core/views.py
from django.http import JsonResponse

def health_check(request):
    return JsonResponse({
        "status": "ok",
        "message": "Backend running on port 8000"
    })
