import requests
import pandas as pd

# CDC COVID-19 Case Surveillance API
url = "https://data.cdc.gov/resource/n8mc-b4w4.json"

# Make the API request
response = requests.get(url)

# Print status
print(f"Status code: {response.status_code}")

# Get the data
data = response.json()
print(f"Got {len(data)} records from API")
print(f"First record: {data[0]}")

# Convert to DataFrame and save
df = pd.DataFrame(data)
df.to_csv('data/cdc_covid_data.csv', index=False)

print(f"\nSaved {len(df)} records to data/cdc_covid_data.csv")
print(f"Columns: {list(df.columns)}")
