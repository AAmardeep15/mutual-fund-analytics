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
    


