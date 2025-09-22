#!/usr/bin/env python3
"""
Complete training pipeline for diabetic retinopathy prediction
Uses your CSV data to train an ensemble model
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'ml'))

from ml.preprocess_csv_data import preprocess_fundus_data
from ml.train_with_csv_data import train_ensemble_model

def main():
    """Run complete training pipeline"""
    print("=== Diabetic Retinopathy Model Training ===")
    
    try:
        # Step 1: Preprocess data
        print("\n1. Preprocessing CSV data...")
        preprocess_fundus_data()
        
        # Step 2: Train model
        print("\n2. Training ensemble model...")
        model = train_ensemble_model()
        
        print("\n✅ Training completed successfully!")
        print(f"Model saved with {len(model['feature_names'])} features")
        print(f"Classes: {model['classes']}")
        
    except Exception as e:
        print(f"\n❌ Training failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)