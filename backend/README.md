Backend (Django + DRF + mongoengine) quick start:

1. Create and activate virtualenv:
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate

2. Install requirements:
   pip install -r requirements.txt

3. Set environment variables (.env):
   DJANGO_SECRET_KEY, MONGO_URI, MODEL_PATH

4. Run server:
   python manage.py runserver
