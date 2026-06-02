import pandas as pd

master = pd.read_csv("data/raw/fund_master.csv")
nav = pd.read_csv("data/raw/nav_history.csv")

master_codes = set(master["schemeCode"])
downloaded_codes = set(nav["scheme_code"])

print("Total schemes in fund_master:", len(master_codes))
print("Downloaded schemes:", len(downloaded_codes))

print("\nDownloaded scheme codes:")
print(sorted(downloaded_codes))