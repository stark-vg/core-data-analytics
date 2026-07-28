"""
live_nav_fetch.py
=================
Fetches live and historical Mutual Fund Net Asset Value (NAV) data from the mfapi.in API.
Target schemes:
  - 125497: HDFC Top 100 / SBI Small Cap Direct
  - 119551: SBI Bluechip Fund
  - 120503: ICICI Prudential Bluechip Fund
  - 118632: Nippon India Large Cap Fund
  - 119092: Axis Bluechip Fund
  - 120841: Kotak Bluechip Fund

Saves scheme-specific raw CSV files and a consolidated `nav_history.csv` dataset in `data/raw/`.
"""

import os
import sys
import json
import logging
import requests
import pandas as pd

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Base API endpoint for mfapi.in
BASE_API_URL = "https://api.mfapi.in/mf"

# Target mutual fund schemes dictionary (Scheme Code -> Descriptive Name)
SCHEMES = {
    125497: "HDFC Top 100 / Key Direct Scheme",
    119551: "SBI Bluechip Fund",
    120503: "ICICI Prudential Bluechip Fund",
    118632: "Nippon India Large Cap Fund",
    119092: "Axis Bluechip Fund",
    120841: "Kotak Bluechip Fund"
}

RAW_DATA_DIR = os.path.join(os.path.dirname(__file__), "data", "raw")

def fetch_scheme_nav(scheme_code: int) -> pd.DataFrame:
    """
    Fetches raw NAV JSON for a given AMFI scheme code from mfapi.in,
    parses metadata and date/NAV time series, and saves it as raw CSV.
    """
    url = f"{BASE_API_URL}/{scheme_code}"
    logger.info(f"Fetching NAV data for Scheme Code {scheme_code} from {url}...")
    
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        payload = response.json()
    except Exception as e:
        logger.error(f"Failed to fetch data for scheme {scheme_code}: {e}")
        return pd.DataFrame()
    
    meta = payload.get("meta", {})
    nav_data = payload.get("data", [])
    
    if not nav_data:
        logger.warning(f"No NAV records returned for scheme code {scheme_code}.")
        return pd.DataFrame()
    
    df = pd.DataFrame(nav_data)
    # Inject metadata columns
    df["scheme_code"] = meta.get("scheme_code", scheme_code)
    df["scheme_name"] = meta.get("scheme_name", "Unknown")
    df["fund_house"] = meta.get("fund_house", "Unknown")
    df["scheme_category"] = meta.get("scheme_category", "Unknown")
    df["scheme_type"] = meta.get("scheme_type", "Unknown")
    
    # Ensure correct column ordering and data types
    df = df[["scheme_code", "scheme_name", "fund_house", "scheme_category", "scheme_type", "date", "nav"]]
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    
    # Save individual scheme CSV file
    os.makedirs(RAW_DATA_DIR, exist_ok=True)
    scheme_file_path = os.path.join(RAW_DATA_DIR, f"nav_{scheme_code}.csv")
    df.to_csv(scheme_file_path, index=False)
    logger.info(f"Saved {len(df)} records to {scheme_file_path}")
    
    return df

def fetch_all_target_schemes() -> pd.DataFrame:
    """
    Fetches NAV data for all 6 target schemes and compiles a single consolidated dataset.
    """
    all_dfs = []
    for code, name in SCHEMES.items():
        print(f"\n---> Fetching: {name} (AMFI Code: {code})")
        df = fetch_scheme_nav(code)
        if not df.empty:
            all_dfs.append(df)
            
    if all_dfs:
        consolidated_df = pd.concat(all_dfs, ignore_index=True)
        consolidated_path = os.path.join(RAW_DATA_DIR, "nav_history.csv")
        consolidated_df.to_csv(consolidated_path, index=False)
        logger.info(f"Successfully compiled total {len(consolidated_df)} NAV records into {consolidated_path}")
        return consolidated_df
    else:
        logger.error("No NAV data fetched across any schemes.")
        return pd.DataFrame()

if __name__ == "__main__":
    print("==================================================")
    print("    MFAPI Live NAV Data Fetcher & CSV Exporter    ")
    print("==================================================")
    df_combined = fetch_all_target_schemes()
    print("\nFetch Summary:")
    print(f"Total Combined Records: {len(df_combined)}")
    if not df_combined.empty:
        print("\nSample Consolidated NAV Records (.head()):")
        print(df_combined.head())
