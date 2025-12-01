import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Ensure the folder exists
os.makedirs('../../data/raw', exist_ok=True)

# Example: scraping from a sample site
url = 'https://realpython.github.io/fake-jobs/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

jobs = []
for card in soup.find_all('div', class_='card-content'):
    jobs.append({
        'title': card.find('h2', class_='title').text.strip(),
        'company': card.find('h3', class_='company').text.strip(),
        'location': card.find('p', class_='location').text.strip()
    })

# Save raw data
raw_path = '../../data/raw/jobs.csv'
pd.DataFrame(jobs).to_csv(raw_path, index=False)
print(f"Raw data saved to {raw_path}")
