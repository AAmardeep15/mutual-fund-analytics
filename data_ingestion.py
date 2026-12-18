from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")

csv_files = sorted(RAW_DIR.glob("*.csv"))
print(f"Found {len(csv_files)} CSV files\n")

for file in csv_files:
    df = pd.read_csv(file)

    print("=" * 60)
    print(file.name)
    print("Shape:", df.shape)
    print("Dtypes:")
    print(df.dtypes)
    print(df.head())

    print("\n--- Anomaly checks ---")
     # 1. Missing values (only show columns that have some)
    missing = df.isnull().sum()
    missing = missing[missing > 0]
    if missing.empty:
        print("Missing values: none")
    else:
        print("Missing values:")
        print(missing)
# 2. Duplicate rows
    print("Duplicate rows:", df.duplicated().sum())

  # 3. Negative or zero values in numeric columns
    for col in df.select_dtypes(include="number").columns:
        negatives = (df[col] < 0).sum()
        zeros = (df[col] == 0).sum()
        if negatives > 0 or zeros > 0:
            print(f"{col}: {negatives} negative, {zeros} zero values")

 # 4. Date columns stored as text
    for col in df.columns:
        if "date" in col.lower() and not pd.api.types.is_datetime64_any_dtype(df[col]):
            print(f"{col}: stored as text, convert later with pd.to_datetime")

    print()
    


# ---------- Fund master exploration ----------
print("\n" + "#" * 60)
print("FUND MASTER EXPLORATION")
print("#" * 60)

fund_master = pd.read_csv(RAW_DIR / "01_fund_master.csv")

print("Fund houses  :", sorted(fund_master["fund_house"].unique()))
print("Categories   :", sorted(fund_master["category"].unique()))
print("Sub-categories:", sorted(fund_master["sub_category"].unique()))
print("Risk grades  :", sorted(fund_master["risk_category"].unique()))
print("AMFI codes   :", fund_master["amfi_code"].nunique(), "unique of", len(fund_master))



# ---------- AMFI code validation ----------
print("\n" + "#" * 60)
print("AMFI CODE VALIDATION")
print("#" * 60)

nav_history = pd.read_csv(RAW_DIR / "02_nav_history.csv")
print("nav_history columns:", list(nav_history.columns))

master_codes = set(fund_master["amfi_code"].astype(str))
nav_codes = set(nav_history["amfi_code"].astype(str))

missing_in_nav = master_codes - nav_codes
extra_in_nav = nav_codes - master_codes

print("Codes in fund_master        :", len(master_codes))
print("Codes in nav_history        :", len(nav_codes))
print("In master but NOT in NAV    :", len(missing_in_nav), sorted(missing_in_nav))
print("In NAV but NOT in master    :", len(extra_in_nav), sorted(extra_in_nav))

task_codes = ["125497", "119551", "120503", "118632", "119092", "120841"]
print("\nTask codes present in nav_history:")
for code in task_codes:
    print(" ", code, "->", code in nav_codes)