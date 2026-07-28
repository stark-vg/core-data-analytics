"""
view_data.py
============
Interactive command-line tool to view and inspect raw CSV datasets in data/raw/.
Usage:
  python view_data.py                 # Interactive dataset selector
  python view_data.py fund_master     # Quick print of fund_master.csv
  python view_data.py nav_history 10  # Quick print first 10 rows of nav_history.csv
"""

import os
import sys
import glob
import pandas as pd

# UTF-8 stdout encoding for Windows PowerShell compatibility
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

RAW_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "raw")

def list_datasets():
    csv_files = sorted(glob.glob(os.path.join(RAW_DIR, "*.csv")))
    return csv_files

def display_dataset(filepath, n_rows=5):
    filename = os.path.basename(filepath)
    df = pd.read_csv(filepath)
    print("\n" + "="*70)
    print(f" DATASET: {filename} ({len(df)} rows, {len(df.columns)} columns)")
    print("="*70)
    print("\n[DATA TYPES]:")
    print(df.dtypes)
    print(f"\n[TOP {min(n_rows, len(df))} ROWS]:")
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 1000)
    print(df.head(n_rows))
    print("="*70 + "\n")

def main():
    files = list_datasets()
    if not files:
        print("No CSV files found in data/raw/")
        return

    # Check CLI arguments
    if len(sys.argv) > 1:
        target = sys.argv[1].lower()
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
        matched = [f for f in files if target in os.path.basename(f).lower()]
        if matched:
            display_dataset(matched[0], n)
        else:
            print(f"Dataset '{target}' not found. Available datasets:")
            for f in files:
                print(f" - {os.path.basename(f)}")
        return

    # Interactive Menu
    print("\n==============================================")
    print("      MUTUAL FUND DATASET TERMINAL VIEWER     ")
    print("==============================================")
    for idx, f in enumerate(files, 1):
        df_temp = pd.read_csv(f)
        print(f" [{idx}] {os.path.basename(f):<25} ({len(df_temp)} rows, {len(df_temp.columns)} cols)")
    
    print(" [A] View ALL Datasets Summary")
    print(" [Q] Quit")
    
    choice = input("\nSelect an option (1-10, A, Q): ").strip().upper()
    if choice == "Q":
        return
    elif choice == "A":
        for f in files:
            display_dataset(f, 3)
    elif choice.isdigit() and 1 <= int(choice) <= len(files):
        display_dataset(files[int(choice) - 1], 10)
    else:
        print("Invalid selection.")

if __name__ == "__main__":
    main()
