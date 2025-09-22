import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import lightgbm as lgb
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

def train_with_excel():
    """Train model using 18 features Excel file"""
    
    excel_path = os.path.join(os.path.dirname(__file__), '18 features..xlsx')
    model_path = os.path.join(os.path.dirname(__file__), '..', 'backend', 'app', 'ml_model', 'dr_model.joblib')
    
    # Read Excel file
    df = pd.read_excel(excel_path)
    print(f"Data shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Assume last column is target
    target_col = df.columns[-1]
    feature_cols = df.columns[:-1].tolist()
    
    X = df[feature_cols].fillna(0)
    y = df[target_col]
    
    print(f"Features: {len(feature_cols)}")
    print(f"Target distribution:\n{y.value_counts().sort_index()}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train models
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    lgbm = lgb.LGBMClassifier(n_estimators=100, random_state=42, verbose=-1)
    log_reg = LogisticRegression(random_state=42, max_iter=1000)
    
    rf.fit(X_train, y_train)
    lgbm.fit(X_train, y_train)
    log_reg.fit(X_train_scaled, y_train)
    
    # Evaluate
    rf_pred = rf.predict(X_test)
    print(f"RF Accuracy: {accuracy_score(y_test, rf_pred):.3f}")
    
    # Save model
    model_data = {
        'rf': rf,
        'lgbm': lgbm,
        'log': log_reg,
        'scaler': scaler,
        'feature_names': feature_cols,
        'classes': sorted(y.unique())
    }
    
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(model_data, model_path)
    print(f"Model saved to: {model_path}")
    
    return model_data

if __name__ == "__main__":
    train_with_excel()