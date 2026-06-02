import requests
import pandas as pd
import time

master = pd.read_csv("data/raw/fund_master.csv")

sample_schemes = master.head(20)

all_nav = []

for _, row in sample_schemes.iterrows():

    code = row["schemeCode"]

    try:

        url = f"https://api.mfapi.in/mf/{code}"

        response = requests.get(url, timeout=20)

        if response.status_code == 200:

            data = response.json()

            if "data" in data:

                nav_df = pd.DataFrame(data["data"])

                nav_df["scheme_code"] = code

                all_nav.append(nav_df)

                print(f"Downloaded {code}")

        time.sleep(0.5)

    except Exception as e:
        print(f"Failed {code}: {e}")

if all_nav:

    final_df = pd.concat(all_nav)

    final_df.to_csv(
        "data/raw/nav_history.csv",
        index=False
    )

    print("\nSaved nav_history.csv")
    print(final_df.shape)