import pandas as pd
import numpy as np

class DataLoader:
    def __init__(self, csv_path):
        self.csv_path = csv_path
    
    def load_chunks(self, chunk_size=1000):
        """Load data in chunks to handle large files"""
        for chunk in pd.read_csv(self.csv_path, chunksize=chunk_size):
            yield chunk
    
    def load_sample(self, n_rows=1000):
        """Load first n rows for testing"""
        return pd.read_csv(self.csv_path, nrows=n_rows)
    
    def get_data_info(self):
        """Get basic info without loading full dataset"""
        sample = pd.read_csv(self.csv_path, nrows=5)
        return {
            'columns': sample.columns.tolist(),
            'shape_sample': sample.shape,
            'dtypes': sample.dtypes.to_dict()
        }

# Usage example
if __name__ == "__main__":
    loader = DataLoader('../Data/Fundus_Images_Features.csv')
    
    # Get basic info
    info = loader.get_data_info()
    print("Dataset Info:", info)
    
    # Load sample for development
    sample_data = loader.load_sample(100)
    print(f"Sample shape: {sample_data.shape}")