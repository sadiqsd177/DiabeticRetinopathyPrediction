from mongoengine import Document, StringField, EmailField, DateTimeField, ReferenceField, FloatField
import datetime

# ------------------------
# Doctor model
# ------------------------
class Doctor(Document):
    email = EmailField(required=True, unique=True)
    password = StringField(required=True)  # hashed password
    name = StringField(required=True)
    created_at = DateTimeField(default=datetime.datetime.utcnow)

# ------------------------
# Patient model
# ------------------------
class Patient(Document):
    email = EmailField(required=True, unique=True)
    password = StringField(required=True)  # hashed password
    name = StringField(required=True)
    dob = StringField()
    doctor = ReferenceField(Doctor)
    created_at = DateTimeField(default=datetime.datetime.utcnow)

# ------------------------
# Prediction model
# ------------------------
class Prediction(Document):
    patient = ReferenceField(Patient, required=True)
    uploaded_image = StringField(required=True)  # path to uploaded image
    result = FloatField()  # model prediction (0-4 for DR severity)
    doctor_feedback = StringField()
    created_at = DateTimeField(default=datetime.datetime.utcnow)
