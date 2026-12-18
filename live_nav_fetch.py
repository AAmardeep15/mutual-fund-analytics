import requests
import pandas as pd
from pathlib import Path

BASE_URL = "https://api.mfapi.in/mf/"
OUT_DIR = Path("data/raw/live_nav")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Code listed in the task as HDFC Top 100 Direct
MAIN_SCHEME = 125497

# The 5 key schemes, with the names the task gives them
KEY_SCHEMES = {
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip",
}


def fetch_nav(scheme_code):
    response = requests.get(BASE_URL + str(scheme_code), timeout=30)
    response.raise_for_status()  # stops with an error if the request failed
    payload = response.json()

    meta = payload["meta"]
    df = pd.DataFrame(payload["data"])
    df["scheme_code"] = meta["scheme_code"]
    df["scheme_name"] = meta["scheme_name"]
    df["fund_house"] = meta["fund_house"]
    return df


def save_nav(scheme_code, expected_name):
    df = fetch_nav(scheme_code)
    actual_name = df["scheme_name"].iloc[0]

    print(f"Code {scheme_code}")
    print(f"  Task says : {expected_name}")
    print(f"  API says  : {actual_name}")
    print(f"  Rows      : {len(df)}")

    out_file = OUT_DIR / f"live_nav_{scheme_code}.csv"
    df.to_csv(out_file, index=False)
    print(f"  Saved to  : {out_file}\n")


if __name__ == "__main__":
    save_nav(MAIN_SCHEME, "HDFC Top 100 Direct")

    for code, name in KEY_SCHEMES.items():
        try:
            save_nav(code, name)
        except requests.RequestException as error:
            print(f"Code {code} failed: {error}\n")