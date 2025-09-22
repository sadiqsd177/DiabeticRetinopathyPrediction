from mongoengine import connect, disconnect
import os
from dotenv import load_dotenv

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/dr_db")

# Disconnect any existing default connection
disconnect(alias='default')

# Connect to MongoDB
connect(host=MONGO_URI)
