#!/usr/bin/env python3
"""
Test the trained diabetic retinopathy model with sample data
"""

import joblib
import numpy as np
import os

def test_model():
    """Test the trained model with sample data from your CSV"""
    
    model_path = os.path.join('backend', 'app', 'ml_model', 'dr_model.joblib')
    
    if not os.path.exists(model_path):
        print("❌ Model not found. Please run training first: python train_model.py")
        return
    
    # Load model
    model = joblib.load(model_path)
    print("✅ Model loaded successfully")
    print(f"Features expected: {len(model['feature_names'])}")
    print(f"Classes: {model['classes']}")
    
    # Sample data from your CSV (first row)
    sample_features = [
        0, 0, 0, 0.065533986, 98.67687339, 0.386498721, 288.0863938, 101.1147776,
        4.583677634, 0.683361244, -1.139747783, 1.447919953, -0.229188208, 0.715254237,
        31, 138, 79, 21.48491445, 6.533898305, 15, 1, 0  # history_hypertension=Yes->1, smoking_status=Never->0
    ]
    
    print(f"\nTesting with sample features (length: {len(sample_features)})")
    
    try:
        # Prepare features
        X = np.array(sample_features).reshape(1, -1)
        X_scaled = model['scaler'].transform(X)
        
        # Make predictions
        rf_pred = model['rf'].predict(X)[0]
        lgbm_pred = model['lgbm'].predict(X)[0] 
        log_pred = model['log'].predict(X_scaled)[0]
        
        # Ensemble prediction
        votes = [rf_pred, lgbm_pred, log_pred]
        ensemble_pred = max(set(votes), key=votes.count)
        
        # Get probabilities
        rf_proba = model['rf'].predict_proba(X)[0]
        
        severity_map = {
            0: "No DR", 1: "Mild", 2: "Moderate", 
            3: "Severe", 4: "Proliferative DR", 5: "Advanced DR"
        }
        
        print(f"\n=== Prediction Results ===")
        print(f"Random Forest: {rf_pred} ({severity_map.get(rf_pred, 'Unknown')})")
        print(f"LightGBM: {lgbm_pred} ({severity_map.get(lgbm_pred, 'Unknown')})")
        print(f"Logistic Regression: {log_pred} ({severity_map.get(log_pred, 'Unknown')})")
        print(f"Ensemble: {ensemble_pred} ({severity_map.get(ensemble_pred, 'Unknown')})")
        print(f"Confidence: {rf_proba.max():.3f}")
        
        print(f"\n✅ Model test completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during prediction: {e}")

if __name__ == "__main__":
    test_model()