#!/usr/bin/env python3
"""
Test MongoDB connection and fix issues
"""
import os
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / 'backend'
sys.path.insert(0, str(backend_path))

try:
    from mongoengine import connect, disconnect
    import pymongo

    # Test MongoDB connection
    MONGO_URI = "mongodb+srv://ss9234034_db_user:UtJQs2IF5XGkTcm7@cluster0.okiw3b9.mongodb.net/dr_db"

    print("Testing MongoDB connection...")

    # Try to connect using pymongo first
    client = pymongo.MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)

    try:
        # Test the connection
        client.admin.command('ping')
        print("✅ MongoDB connection successful!")

        # Test database access
        db = client.dr_db
        print("✅ Database 'dr_db' accessible")

        # List collections
        collections = db.list_collection_names()
        print(f"✅ Available collections: {collections}")

    except pymongo.errors.ServerSelectionTimeoutError:
        print("❌ MongoDB connection failed - ServerSelectionTimeoutError")
        print("Possible solutions:")
        print("1. Check your internet connection")
        print("2. Verify MongoDB Atlas cluster is running")
        print("3. Check if your IP address is whitelisted in MongoDB Atlas")
        print("4. Verify the username and password in the connection string")

    except pymongo.errors.ConfigurationError as e:
        print(f"❌ MongoDB configuration error: {e}")
        print("Check your connection string format")

    except Exception as e:
        print(f"❌ MongoDB error: {e}")

    finally:
        client.close()

except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure mongoengine and pymongo are installed")
    print("Run: pip install mongoengine pymongo")

except Exception as e:
    print(f"❌ Unexpected error: {e}")
