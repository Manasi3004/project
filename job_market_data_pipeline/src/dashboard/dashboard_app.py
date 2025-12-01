import sqlite3
import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

# Connect to database
conn = sqlite3.connect('../../data/jobs.db')
df = pd.read_sql_query("SELECT * FROM jobs", conn)
conn.close()

# Aggregate data for visualization
company_counts = df['company'].value_counts().reset_index()
company_counts.columns = ['company', 'job_count']

location_counts = df['location'].value_counts().reset_index()
location_counts.columns = ['location', 'job_count']

# Initialize Dash app
app = Dash(__name__)

app.layout = html.Div(children=[
    html.H1("Job Market Dashboard", style={'textAlign': 'center'}),
    
    html.H2("Jobs by Company"),
    dcc.Graph(
        figure=px.bar(company_counts, x='company', y='job_count', title="Jobs by Company")
    ),
    
    html.H2("Jobs by Location"),
    dcc.Graph(
        figure=px.bar(location_counts, x='location', y='job_count', title="Jobs by Location")
    )
])

if __name__ == '__main__':
    app.run(debug=True)

