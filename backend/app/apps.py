from django.apps import AppConfig
from mongoengine import connect, disconnect
import os
from dotenv import load_dotenv

class AppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app'

    def ready(self):
        load_dotenv()
        MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:8000")
        disconnect(alias='default')  
        connect(host=MONGO_URI)
