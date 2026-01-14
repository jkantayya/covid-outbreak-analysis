import sqlite3
import pandas as pd

# Connect to database (creates file if it doesn't exist)
conn = sqlite3.connect('data/covid_analysis.db')

# Load our CSV data
df = pd.read_csv('data/cdc_covid_data.csv')

# Put the data into a SQL table called 'cases'
df.to_sql('cases', conn, if_exists='replace', index=False)

# Verify it worked
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM cases")
count = cursor.fetchone()[0]

print(f"Created database with {count} records in 'cases' table")

conn.close()
