#!/usr/bin/env python3
"""
Complete system test for Diabetic Retinopathy Prediction
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/app"

def test_login():
    """Test doctor login"""
    print("🧪 Testing doctor login...")
    
    response = requests.post(f"{BASE_URL}/login/", json={
        "email": "doctor@test.com",
        "password": "doctor123"
    })
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Login successful! Token: {data.get('token', 'N/A')[:20]}...")
        return data.get('token')
    else:
        print(f"❌ Login failed: {response.text}")
        return None

def test_patients_api(token):
    """Test patients API"""
    print("🧪 Testing patients API...")
    
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    response = requests.get(f"{BASE_URL}/patients/", headers=headers)
    
    if response.status_code == 200:
        patients = response.json()
        print(f"✅ Patients API working! Found {len(patients)} patients")
        return patients
    else:
        print(f"❌ Patients API failed: {response.text}")
        return []

def test_predictions_api(token):
    """Test predictions API"""
    print("🧪 Testing predictions API...")
    
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    response = requests.get(f"{BASE_URL}/predictions/", headers=headers)
    
    if response.status_code == 200:
        predictions = response.json()
        print(f"✅ Predictions API working! Found {len(predictions)} predictions")
        return predictions
    else:
        print(f"❌ Predictions API failed: {response.text}")
        return []

def main():
    print("🚀 Testing Complete Diabetic Retinopathy System")
    print("=" * 50)
    
    # Test login
    token = test_login()
    
    # Test APIs
    patients = test_patients_api(token)
    predictions = test_predictions_api(token)
    
    print("\n📊 System Status:")
    print(f"- Backend API: {'✅ Working' if token else '❌ Failed'}")
    print(f"- Patients Data: {'✅ Available' if patients else '❌ Empty'}")
    print(f"- Predictions Data: {'✅ Available' if predictions else '❌ Empty'}")
    
    if token and patients and predictions:
        print("\n🎉 COMPLETE SYSTEM IS WORKING!")
        print("Ready for frontend connection!")
    else:
        print("\n⚠️ Some components need attention")

if __name__ == "__main__":
    main()