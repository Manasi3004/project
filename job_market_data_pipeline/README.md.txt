# Job Market Data Pipeline & Dashboard

This project is an **end-to-end Python data pipeline** that scrapes job listings from a sample job site, cleans and processes the data, stores it in an SQLite database, and visualizes insights through an interactive dashboard using Dash and Plotly.

## Features
- **Web Scraping:** Collects job listings using BeautifulSoup.
- **Data Cleaning:** Cleans and processes raw data with Pandas (removes duplicates, handles missing values).
- **Database Storage:** Stores cleaned data in SQLite for efficient querying.
- **Interactive Dashboard:** Visualizes job counts by company and location with interactive bar charts.

## Project Structure
job_market_data_pipeline
│
├── data
│ ├── raw # Raw scraped CSV
│ └── processed # Cleaned CSV
├── src
│ ├── scraping # Scraper scripts
│ ├── cleaning # Data cleaning scripts
│ ├── database # SQLite scripts
│ └── dashboard # Dashboard scripts
└── README.md

## Technologies Used
Python | Pandas | SQLite | Dash | Plotly | BeautifulSoup

## Author
Manasi Patil
