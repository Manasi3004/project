import pandas as pd
import os

# Ensure the processed folder exists
os.makedirs('../../data/processed', exist_ok=True)

# Load raw data
raw_path = '../../data/raw/jobs.csv'
df = pd.read_csv(raw_path)

# Cleaning steps
df.dropna(inplace=True)  # Remove empty rows
df['title'] = df['title'].str.strip()  # Remove extra spaces
df['company'] = df['company'].str.strip()
df['location'] = df['location'].str.strip()

# Optional: Remove duplicates
df.drop_duplicates(inplace=True)

# Save cleaned data
processed_path = '../../data/processed/jobs_cleaned.csv'
df.to_csv(processed_path, index=False)

print(f"Cleaned data saved to {processed_path}")
