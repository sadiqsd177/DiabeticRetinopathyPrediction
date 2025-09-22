import requests
import json

# Test the model API
BASE_URL = "http://localhost:8000/api/app"

def test_model_info():
    """Test getting model information"""
    print("=== Testing Model Info ===")
    try:
        response = requests.get(f"{BASE_URL}/predictions/features/")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Model loaded successfully")
            print(f"Expected features: {data.get('expected_features')}")
            print(f"Classes: {data.get('classes')}")
            return True
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def test_prediction():
    """Test making a prediction with sample data"""
    print("\n=== Testing Prediction ===")
    
    # Sample features from your CSV (first row)
    sample_features = [
        0, 0, 0.065533986, 98.67687339, 0.386498721, 288.0863938, 
        101.1147776, 4.583677634, 0.683361244, -1.139747783, 
        1.447919953, -0.229188208, 0.715254237, 31, 138, 79, 
        21.48491445, 6.533898305, 15, 1, 0  # Yes=1, Never=0
    ]
    
    payload = {
        "patient": "test_patient_id",
        "features": sample_features
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predictions/features/",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Prediction successful!")
            print(f"Result: {data.get('result')}")
            print(f"Severity: {data.get('severity')}")
            print(f"Confidence: {data.get('confidence'):.2f}")
            return True
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            print(f"Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Diabetic Retinopathy Model API")
    print("=" * 50)
    
    # Test model info
    model_ok = test_model_info()
    
    if model_ok:
        # Test prediction
        test_prediction()
    else:
        print("\n❌ Make sure backend server is running:")
        print("cd backend && python manage.py runserver")