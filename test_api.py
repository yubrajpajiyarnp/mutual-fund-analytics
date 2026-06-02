import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

data = requests.get(url).json()

print("Meta Information:")
print(data["meta"])

print("\nFirst 5 NAV Records:")
print(data["data"][:5])

df = pd.DataFrame(data["data"])

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)