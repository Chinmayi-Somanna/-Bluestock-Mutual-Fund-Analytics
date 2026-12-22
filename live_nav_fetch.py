import requests
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent / "data" / "raw"
folder.mkdir(parents=True, exist_ok=True)

schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

for name, code in schemes.items():
    try:
        url = f"https://api.mfapi.in/mf/{code}"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()
        df = pd.DataFrame(result["data"])

        df["amfi_code"] = code
        df["scheme_name"] = result["meta"]["scheme_name"]

        df.to_csv(folder / f"live_nav_{code}.csv", index=False)

        print(f"SUCCESS: {name} - {len(df)} records")
        print("Actual scheme:", result["meta"]["scheme_name"])

    except Exception as e:
        print(f"FAILED: {name} - {e}")

print("API fetching finished.")