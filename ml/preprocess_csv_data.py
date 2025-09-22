import pandas as pd
import numpy as np
import os

def preprocess_fundus_data():
    """Preprocess the fundus images features CSV data"""
    
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'Data', 'Fundus_Images_Features.csv')
    df = pd.read_csv(csv_path)
    
    print(f"Original data shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Remove duplicate columns and empty columns
    df = df.loc[:, ~df.columns.duplicated()]
    df = df.dropna(axis=1, how='all')
    
    # Handle categorical variables
    if 'history_hypertension' in df.columns:
        df['history_hypertension'] = df['history_hypertension'].map({'Yes': 1, 'No': 0})
    
    if 'smoking_status' in df.columns:
        smoking_map = {'Never': 0, 'Former': 1, 'Current': 2}
        df['smoking_status'] = df['smoking_status'].map(smoking_map)
    
    # Fill missing values
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
    
    # Remove any remaining non-numeric columns except target
    target_col = 'retinal_disorder'
    feature_cols = [col for col in df.columns if col != target_col and df[col].dtype in ['int64', 'float64']]
    
    # Create final dataset
    final_df = df[feature_cols + [target_col]].copy()
    
    print(f"Processed data shape: {final_df.shape}")
    print(f"Feature columns: {len(feature_cols)}")
    print(f"Target distribution:\n{final_df[target_col].value_counts().sort_index()}")
    
    # Save processed data
    output_path = os.path.join(os.path.dirname(__file__), '..', 'Data', 'processed_fundus_features.csv')
    final_df.to_csv(output_path, index=False)
    print(f"Processed data saved to: {output_path}")
    
    return final_df, feature_cols

if __name__ == "__main__":
    preprocess_fundus_data()