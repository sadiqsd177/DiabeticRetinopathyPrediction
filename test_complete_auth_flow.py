import requests
import json

def test_complete_auth_flow():
    """Test the complete authentication flow with JWT tokens"""
    base_url = "http://127.0.0.1:8000/api/app"

    print("🔧 Testing Complete Authentication Flow")
    print("=" * 50)

    # Test 1: Doctor Registration
    print("🧪 Testing Doctor Registration...")
    doctor_data = {
        "email": "testdoctor@example.com",
        "password": "testpass123",
        "name": "Test Doctor"
    }

    try:
        response = requests.post(f"{base_url}/signup/doctor/", json=doctor_data)
        if response.status_code == 201:
            print("✅ Doctor registration successful!")
        else:
            print(f"⚠️ Doctor registration returned: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Doctor registration failed: {e}")

    # Test 2: Patient Registration
    print("\n🧪 Testing Patient Registration...")
    patient_data = {
        "email": "testpatient@example.com",
        "password": "testpass123",
        "name": "Test Patient",
        "dob": "1990-01-01"
    }

    try:
        response = requests.post(f"{base_url}/signup/patient/", json=patient_data)
        if response.status_code == 201:
            print("✅ Patient registration successful!")
        else:
            print(f"⚠️ Patient registration returned: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Patient registration failed: {e}")

    # Test 3: Doctor Login
    print("\n🧪 Testing Doctor Login...")
    try:
        response = requests.post(f"{base_url}/login/", json={
            "email": "testdoctor@example.com",
            "password": "testpass123"
        })

        if response.status_code == 200:
            data = response.json()
            print("✅ Doctor login successful!")
            print(f"   Token: {data['token'][:50]}...")
            print(f"   User Type: {data['user_type']}")
            print(f"   Message: {data['message']}")

            # Store token for next test
            doctor_token = data['token']
        else:
            print(f"❌ Doctor login failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Doctor login failed: {e}")

    # Test 4: Patient Login
    print("\n🧪 Testing Patient Login...")
    try:
        response = requests.post(f"{base_url}/login/", json={
            "email": "testpatient@example.com",
            "password": "testpass123"
        })

        if response.status_code == 200:
            data = response.json()
            print("✅ Patient login successful!")
            print(f"   Token: {data['token'][:50]}...")
            print(f"   User Type: {data['user_type']}")
            print(f"   Message: {data['message']}")

            # Store token for next test
            patient_token = data['token']
        else:
            print(f"❌ Patient login failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Patient login failed: {e}")

    # Test 5: Test Protected Endpoint with Doctor Token
    print("\n🧪 Testing Protected Endpoint (Doctor)...")
    if 'doctor_token' in locals():
        try:
            headers = {"Authorization": f"Bearer {doctor_token}"}
            response = requests.get(f"{base_url}/patients/", headers=headers)

            if response.status_code == 200:
                print("✅ Protected endpoint access successful!")
                print(f"   Response: {response.json()}")
            else:
                print(f"❌ Protected endpoint access failed: {response.status_code}")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Protected endpoint test failed: {e}")

    # Test 6: Test Protected Endpoint with Patient Token
    print("\n🧪 Testing Protected Endpoint (Patient)...")
    if 'patient_token' in locals():
        try:
            headers = {"Authorization": f"Bearer {patient_token}"}
            response = requests.get(f"{base_url}/patients/", headers=headers)

            if response.status_code == 200:
                print("✅ Protected endpoint access successful!")
                print(f"   Response: {response.json()}")
            else:
                print(f"❌ Protected endpoint access failed: {response.status_code}")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Protected endpoint test failed: {e}")

    print("\n" + "=" * 50)
    print("🎉 Authentication flow testing completed!")

if __name__ == "__main__":
    test_complete_auth_flow()
