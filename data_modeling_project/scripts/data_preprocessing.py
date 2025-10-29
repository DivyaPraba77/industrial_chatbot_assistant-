# Data Preprocessing Script

import pandas as pd

def clean_data(file_path):
    # Load data
    data = pd.read_csv(file_path)
    
    # Perform data cleaning
    data.dropna(inplace=True)
    data = data[data['value'] > 0]
    
    # Save cleaned data
    cleaned_file_path = file_path.replace('.csv', '_cleaned.csv')
    data.to_csv(cleaned_file_path, index=False)
    print(f"Cleaned data saved to {cleaned_file_path}")

if __name__ == "__main__":
    # Example usage
    clean_data('data/sample_data.csv')