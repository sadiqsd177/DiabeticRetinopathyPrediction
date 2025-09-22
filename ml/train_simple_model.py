#!/usr/bin/env python3
"""
Simple model training script for Diabetic Retinopathy prediction.
This creates a basic model for testing purposes.
"""

import os
import sys
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import make_classification

def create_simple_model():
    """Create a simple model for testing purposes"""
    print("Creating a simple model for testing...")
    
    # Generate synthetic data (replace with actual retinal image features)
    X, y = make_classification(
        n_samples=1000,
        n_features=224*224*3,  # Flattened image size
        n_classes=5,  # 0-4 DR severity levels
        n_informative=100,
        random_state=42
    )
    
    # Train a simple Random Forest
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X, y)
    
    # Create model directory
    backend_dir = os.path.join(os.path.dirname(__file__), '..', 'backend')
    model_dir = os.path.join(backend_dir, 'app', 'ml_model')
    os.makedirs(model_dir, exist_ok=True)
    
    # Save model
    model_path = os.path.join(model_dir, 'dr_model.joblib')
    joblib.dump(model, model_path)
    
    print(f"✅ Simple model saved to: {model_path}")
    print("Note: This is a basic model for testing. Replace with actual DR model.")
    
    return model_path

if __name__ == "__main__":
    create_simple_model()