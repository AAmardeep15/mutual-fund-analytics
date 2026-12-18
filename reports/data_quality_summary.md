# Day 1 Data Quality Summary

## Datasets
- Loaded all 10 CSVs from data/raw using Pandas (shape, dtypes and head printed for each).
- fund_master: 40 funds, 15 columns, no missing values, no duplicate rows, 40 unique AMFI codes.
- nav_history: columns are amfi_code, date, nav. [add row count from your output]
- benchmark_indices: 8,050 rows, 3 columns, no missing values, no duplicates.

## Anomalies found
- Date columns (date, portfolio_date, launch_date) are stored as text, not datetime. To be converted during cleaning.
- [Add any missing values, duplicates, or zero/negative values from your anomaly output for the other files, or write "none found".]

## AMFI code validation
- 40 codes in fund_master, 40 in nav_history.
- 0 codes in master but missing from NAV history. 0 in NAV but missing from master.
- All 6 codes named in the task exist in both files.

## Live NAV (mfapi.in)
- Fetched NAV for 125497 and the 5 key schemes; saved in data/raw/live_nav/.
- Mismatch: the API returns different funds for several codes than the task and fund_master name
  (e.g. 120503 returns Axis ELSS Tax Saver, not ICICI Pru Bluechip; 125497 returns SBI Small Cap,
  not HDFC Top 100). Codes were used as given; to be confirmed with the Project Manager.