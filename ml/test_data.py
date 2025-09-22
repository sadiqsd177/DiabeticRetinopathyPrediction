from data_loader import DataLoader

# Test your CSV data
loader = DataLoader('../Data/Fundus_Images_Features.csv')

# Get basic info
print("=== Dataset Info ===")
info = loader.get_data_info()
print(f"Columns: {len(info['columns'])}")
print(f"Sample shape: {info['shape_sample']}")
print(f"Column names: {info['columns']}")

# Load small sample
print("\n=== Sample Data ===")
sample = loader.load_sample(10)
print(sample.head())
print(f"\nTarget column (last): {sample.columns[-1]}")
print(f"Target values: {sample.iloc[:, -1].unique()}")