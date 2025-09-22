import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import lightgbm as lgb
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, roc_auc_score
import joblib

#  Configuration
CSV_PATH = os.environ.get('CSV_PATH', os.path.join(os.path.dirname(__file__), '..', 'Data', 'Fundus_Images_Features.csv'))
TARGET_COL = os.environ.get('TARGET_COL', 'severity')
MODEL_OUT = os.environ.get('MODEL_OUT', os.path.join(os.path.dirname(__file__), '..', 'backend', 'app', 'ml_model', 'dr_ensemble_classif.joblib'))
RANDOM_STATE = 42
TEST_SIZE = 0.2

def main():
    #  Load Data
    print(f"Loading data from: {CSV_PATH}")
    df = pd.read_csv(CSV_PATH)
    if TARGET_COL not in df.columns:
        raise ValueError(f" Target column '{TARGET_COL}' not found. Columns available: {df.columns.tolist()}")

    X = df.drop(columns=[TARGET_COL])
    y = df[TARGET_COL]

    #  Handle Missing Values
    X = X.fillna(X.median())

    #  Encode Target Labels
    le = LabelEncoder()
    y_enc = le.fit_transform(y)

    #  Split Data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_enc, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y_enc
    )

    #  Define Models
    rf = RandomForestClassifier(
        n_estimators=200,
        random_state=RANDOM_STATE,
        class_weight='balanced'
    )
    lgbm = lgb.LGBMClassifier(
        n_estimators=500,
        random_state=RANDOM_STATE,
        bagging_seed=RANDOM_STATE
    )
    log = LogisticRegression(
        max_iter=1000,
        solver='saga',
        multi_class='multinomial',
        class_weight='balanced'
    )

    #  Train Models
    print("Training RandomForest...")
    rf.fit(X_train, y_train)

    print("Training LightGBM...")
    lgbm.fit(X_train, y_train)

    print("Training LogisticRegression...")
    log.fit(X_train, y_train)

    #  Predict Probabilities and Average
    probs_rf = rf.predict_proba(X_test)
    probs_lgb = lgbm.predict_proba(X_test)
    probs_log = log.predict_proba(X_test)
    avg_probs = (probs_rf + probs_lgb + probs_log) / 3.0
    preds = avg_probs.argmax(axis=1)

    # 8️⃣ Evaluation
    print("\n Classification Report:")
    print(classification_report(y_test, preds, target_names=le.classes_))

    try:
        auc = roc_auc_score(pd.get_dummies(y_test), avg_probs, average='macro', multi_class='ovr')
        print(f"Macro AUC (ovr): {auc:.4f}")
    except Exception as e:
        print(f" Could not compute AUC: {e}")

    # Feature Importance (RandomForest)
    print("\n Feature Importances (RandomForest):")
    for feat, imp in sorted(zip(X.columns, rf.feature_importances_), key=lambda x: -x[1]):
        print(f"{feat}: {imp:.3f}")

    # 9️⃣ Save Models & Encoder
    joblib.dump({'rf': rf, 'lgbm': lgbm, 'log': log, 'label_encoder': le}, MODEL_OUT)
    print(f"\n Saved ensemble models and encoder to: {MODEL_OUT}")

    # Also save encoder separately (optional)
    joblib.dump(le, 'label_encoder.joblib')

if __name__ == "__main__":
    main()
