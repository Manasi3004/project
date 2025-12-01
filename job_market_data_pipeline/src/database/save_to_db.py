import pandas as pd
import sqlite3
import os

# Ensure database folder exists (optional if you want a separate folder)
# os.makedirs('../../data/database', exist_ok=True)

# Load cleaned data
processed_path = '../../data/processed/jobs_cleaned.csv'
df = pd.read_csv(processed_path)

# Connect to SQLite database (creates file if not exists)
conn = sqlite3.connect('../../data/jobs.db')  # Database file
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    company TEXT,
    location TEXT
)
''')

# Insert data into table
for _, row in df.iterrows():
    cursor.execute('''
    INSERT INTO jobs (title, company, location) VALUES (?, ?, ?)
    ''', (row['title'], row['company'], row['location']))

# Commit changes and close connection
conn.commit()
conn.close()

print("Cleaned data saved to SQLite database at data/jobs.db")
