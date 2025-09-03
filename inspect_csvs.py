import os
import pandas as pd

# Path to the raw dataset folder
dataset_path = r"C:\Users\yuvar_2grespo\supply-chain-gnn-forecasting\raw dataset"

# Walk through all files in raw dataset
for root, dirs, files in os.walk(dataset_path):
    for file in files:
        if file.endswith('.csv'):
            file_path = os.path.join(root, file)
            print(f"\n--- {file_path} ---")
            try:
                df = pd.read_csv(file_path, nrows=5)  # preview first 5 rows
                print(df.head())
                print("Columns:", df.columns.tolist())
            except Exception as e:
                print(f"Error reading {file_path}: {e}")
