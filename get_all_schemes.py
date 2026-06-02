import requests
import pandas as pd

url = "https://api.mfapi.in/mf"

response = requests.get(url)

print("Status:", response.status_code)

data = response.json()

print("Total Schemes:", len(data))

print("First Record:")
print(data[0])

df = pd.DataFrame(data)

df.to_csv(
    "data/raw/fund_master.csv",
    index=False
)

print("fund_master.csv saved")