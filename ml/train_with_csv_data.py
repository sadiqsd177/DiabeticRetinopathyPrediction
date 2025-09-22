import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import lightgbm as lgb
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import joblib
from data_loader import DataLoader

# Configuration
CSV_PATH = os.path.join(os.path.dirname(__file__), '..', 'Data', 'Fundus_Images_Features.csv')
MODEL_OUT = os.path.join(os.path.dirname(__file__), '..', 'backend', 'app', 'ml_model', 'dr_model.joblib')
RANDOM_STATE = 42

def load_and_prepare_data(use_sample=False, sample_size=5000):
    """Load CSV data and prepare features"""
    print(f"Loading data from: {CSV_PATH}")
    
    loader = DataLoader(CSV_PATH)
    
    if use_sample:
        print(f"Loading sample of {sample_size} rows...")
        df = loader.load_sample(sample_size)
    else:
        print("Loading full dataset...")
        df = pd.read_csv(CSV_PATH)
    
    # Use the last column as target (retinal_disorder)
    target_col = df.columns[-1]
    print(f"Target column: {target_col}")
    
    # Feature columns (exclude target and empty columns)
    feature_cols = [col for col in df.columns if col != target_col and not df[col].isna().all()]
    
    X = df[feature_cols].copy()
    y = df[target_col].copy()
    
    # Handle categorical and numerical columns separately
    categorical_cols = X.select_dtypes(include=['object']).columns
    numerical_cols = X.select_dtypes(exclude=['object']).columns
    
    # Fill missing values
    if len(numerical_cols) > 0:
        X[numerical_cols] = X[numerical_cols].fillna(X[numerical_cols].median())
    if len(categorical_cols) > 0:
        X[categorical_cols] = X[categorical_cols].fillna(X[categorical_cols].mode().iloc[0])
    
    # Encode categorical variables
    from sklearn.preprocessing import LabelEncoder
    for col in categorical_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
    
    print(f"Features: {len(feature_cols)} ({len(numerical_cols)} numerical, {len(categorical_cols)} categorical)")
    print(f"Samples: {len(df)}")
    print(f"Target distribution:\n{y.value_counts().sort_index()}")
    if len(categorical_cols) > 0:
        print(f"Categorical columns: {list(categorical_cols)}")
    
    return X, y, feature_cols, categorical_cols, numerical_cols

def train_ensemble_model(use_sample=False):
    """Train ensemble model with your CSV data"""
    
    # Load data (use sample for testing with large files)
    X, y, feature_names, categorical_cols, numerical_cols = load_and_prepare_data(use_sample=use_sample)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y
    )
    
    # Scale features for logistic regression
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Initialize models
    rf = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=RANDOM_STATE,
        class_weight='balanced'
    )
    
    lgbm = lgb.LGBMClassifier(
        n_estimators=300,
        max_depth=8,
        random_state=RANDOM_STATE,
        verbose=-1
    )
    
    log_reg = LogisticRegression(
        max_iter=1000,
        random_state=RANDOM_STATE,
        class_weight='balanced'
    )
    
    # Train models
    print("Training Random Forest...")
    rf.fit(X_train, y_train)
    
    print("Training LightGBM...")
    lgbm.fit(X_train, y_train)
    
    print("Training Logistic Regression...")
    log_reg.fit(X_train_scaled, y_train)
    
    # Make predictions
    rf_pred = rf.predict(X_test)
    lgbm_pred = lgbm.predict(X_test)
    log_pred = log_reg.predict(X_test_scaled)
    
    # Ensemble prediction (majority vote)
    ensemble_pred = []
    for i in range(len(X_test)):
        votes = [rf_pred[i], lgbm_pred[i], log_pred[i]]
        ensemble_pred.append(max(set(votes), key=votes.count))
    
    # Evaluate models
    print("\n=== Model Performance ===")
    print(f"Random Forest Accuracy: {accuracy_score(y_test, rf_pred):.4f}")
    print(f"LightGBM Accuracy: {accuracy_score(y_test, lgbm_pred):.4f}")
    print(f"Logistic Regression Accuracy: {accuracy_score(y_test, log_pred):.4f}")
    print(f"Ensemble Accuracy: {accuracy_score(y_test, ensemble_pred):.4f}")
    
    print("\n=== Ensemble Classification Report ===")
    print(classification_report(y_test, ensemble_pred))
    
    # Feature importance from Random Forest
    print("\n=== Top 10 Feature Importances ===")
    feature_importance = list(zip(feature_names, rf.feature_importances_))
    feature_importance.sort(key=lambda x: x[1], reverse=True)
    for feat, imp in feature_importance[:10]:
        print(f"{feat}: {imp:.4f}")
    
    # Save model with encoders
    model_data = {
        'rf': rf,
        'lgbm': lgbm,
        'log': log_reg,
        'scaler': scaler,
        'feature_names': feature_names,
        'classes': sorted(y.unique()),
        'categorical_cols': list(categorical_cols),
        'numerical_cols': list(numerical_cols)
    }
    
    os.makedirs(os.path.dirname(MODEL_OUT), exist_ok=True)
    joblib.dump(model_data, MODEL_OUT)
    print(f"\nModel saved to: {MODEL_OUT}")
    
    return model_data

if __name__ == "__main__":
    # Use sample=True for testing with large files
    train_ensemble_model(use_sample=False)  # Change to False for full training