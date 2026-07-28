"""
generate_datasets.py
====================
Creates and populates the 10 core CSV datasets for the Core Data Analytics Mutual Fund platform inside `data/raw/`.
Datasets generated:
 1. fund_master.csv
 2. nav_history.csv (synced/fetched)
 3. amc_master.csv
 4. scheme_details.csv
 5. investor_demographics.csv
 6. transactions.csv
 7. benchmark_index.csv
 8. portfolio_holdings.csv
 9. fund_managers.csv
10. exit_load_rules.csv
"""

import os
import pandas as pd
import numpy as np

RAW_DIR = os.path.join(os.path.dirname(__file__), "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

def generate_all_datasets():
    print("Generating 10 raw CSV datasets in data/raw/...")

    # 1. Fund Master
    fund_master_data = {
        "amfi_code": [125497, 119551, 120503, 118632, 119092, 120841, 100027, 100028, 100029, 119552],
        "scheme_name": [
            "SBI Small Cap Fund - Direct Plan - Growth",
            "SBI Bluechip Fund - Direct Plan - Growth",
            "ICICI Prudential Bluechip Fund - Direct Plan - Growth",
            "Nippon India Large Cap Fund - Direct Plan - Growth",
            "Axis Bluechip Fund - Direct Plan - Growth",
            "Kotak Bluechip Fund - Direct Plan - Growth",
            "Grindlays Super Saver Income Fund - Half Yearly Dividend",
            "Grindlays Super Saver Income Fund - Quarterly Dividend",
            "Grindlays Super Saver Income Fund - Growth",
            "SBI Bluechip Fund - Regular Plan - Growth"
        ],
        "fund_house": [
            "SBI Mutual Fund", "SBI Mutual Fund", "ICICI Prudential Mutual Fund",
            "Nippon India Mutual Fund", "Axis Mutual Fund", "Kotak Mahindra Mutual Fund",
            "Standard Chartered Mutual Fund", "Standard Chartered Mutual Fund",
            "Standard Chartered Mutual Fund", "SBI Mutual Fund"
        ],
        "category": ["Equity", "Equity", "Equity", "Equity", "Equity", "Equity", "Debt", "Debt", "Debt", "Equity"],
        "sub_category": [
            "Small Cap Fund", "Large Cap Fund", "Large Cap Fund",
            "Large Cap Fund", "Large Cap Fund", "Large Cap Fund",
            "Income Fund", "Income Fund", "Income Fund", "Large Cap Fund"
        ],
        "risk_grade": ["Very High", "High", "High", "High", "High", "High", "Moderate", "Moderate", "Moderate", "High"],
        "launch_date": ["2013-01-01", "2013-01-01", "2013-01-01", "2013-01-01", "2013-01-01", "2013-01-01", "2000-01-01", "2000-01-01", "2000-01-01", "2006-02-14"],
        "isin": ["INF200K01T51", "INF200K01156", "INF109K012R9", "INF204K01725", "INF846K011E5", "INF174K01LS2", "INF955H01018", "INF955H01026", "INF955H01034", "INF200K01149"]
    }
    pd.DataFrame(fund_master_data).to_csv(os.path.join(RAW_DIR, "fund_master.csv"), index=False)
    print(" Created fund_master.csv")

    # 2. AMC Master
    amc_master_data = {
        "amc_id": [1, 2, 3, 4, 5, 6],
        "amc_name": ["SBI Mutual Fund", "ICICI Prudential Mutual Fund", "Nippon India Mutual Fund", "Axis Mutual Fund", "Kotak Mahindra Mutual Fund", "HDFC Mutual Fund"],
        "total_aum_crores": [915000.50, 720400.25, 450300.75, 260100.00, 380900.40, 640000.00],
        "ceo_name": ["Nandkishore Sharma", "Nimesh Shah", "Sandeep Sikka", "B. Gopkumar", "Nilesh Shah", "Navneet Munot"],
        "headquarters": ["Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"],
        "established_year": [1987, 1993, 1995, 2009, 1998, 1999]
    }
    pd.DataFrame(amc_master_data).to_csv(os.path.join(RAW_DIR, "amc_master.csv"), index=False)
    print(" Created amc_master.csv")

    # 3. Scheme Details
    scheme_details_data = {
        "scheme_code": [125497, 119551, 120503, 118632, 119092, 120841],
        "expense_ratio_pct": [0.68, 0.85, 0.92, 0.78, 1.05, 0.82],
        "exit_load_terms": ["1% if redeemed within 1 year", "1% if redeemed within 1 year", "1% if redeemed within 1 year", "1% if redeemed within 1 year", "1% if redeemed within 1 year", "1% if redeemed within 1 year"],
        "benchmark_index": ["NIFTY Smallcap 250 TRI", "NIFTY 50 TRI", "NIFTY 50 TRI", "NIFTY 100 TRI", "NIFTY 50 TRI", "NIFTY 50 TRI"],
        "min_sip_amount": [500, 500, 100, 100, 500, 100],
        "min_lumpsum_amount": [5000, 5000, 5000, 1000, 5000, 1000]
    }
    pd.DataFrame(scheme_details_data).to_csv(os.path.join(RAW_DIR, "scheme_details.csv"), index=False)
    print(" Created scheme_details.csv")

    # 4. Investor Demographics
    np.random.seed(42)
    investors = {
        "investor_id": [f"INV_{1000 + i}" for i in range(1, 21)],
        "age": np.random.randint(22, 65, size=20),
        "gender": np.random.choice(["Male", "Female"], size=20),
        "city_tier": np.random.choice(["Tier 1", "Tier 2", "Tier 3"], size=20, p=[0.5, 0.3, 0.2]),
        "risk_appetite": np.random.choice(["Conservative", "Moderate", "Aggressive"], size=20),
        "annual_income_lakhs": np.round(np.random.uniform(5.0, 45.0, size=20), 2)
    }
    pd.DataFrame(investors).to_csv(os.path.join(RAW_DIR, "investor_demographics.csv"), index=False)
    print(" Created investor_demographics.csv")

    # 5. Transactions
    transactions = {
        "transaction_id": [f"TXN_{5000 + i}" for i in range(1, 26)],
        "investor_id": np.random.choice(investors["investor_id"], size=25),
        "scheme_code": np.random.choice([125497, 119551, 120503, 118632, 119092, 120841], size=25),
        "transaction_type": np.random.choice(["SIP", "LUMPSUM", "REDEMPTION"], size=25, p=[0.6, 0.3, 0.1]),
        "transaction_date": pd.date_range("2026-01-01", periods=25, freq="3D").strftime("%Y-%m-%d"),
        "amount_inr": np.random.choice([1000, 2500, 5000, 10000, 25000, 50000], size=25),
        "units_allotted": np.round(np.random.uniform(10.5, 250.0, size=25), 4),
        "nav_applied": np.round(np.random.uniform(70.0, 220.0, size=25), 2)
    }
    pd.DataFrame(transactions).to_csv(os.path.join(RAW_DIR, "transactions.csv"), index=False)
    print(" Created transactions.csv")

    # 6. Benchmark Index
    dates = pd.date_range("2026-07-01", periods=20, freq="B").strftime("%Y-%m-%d")
    benchmarks = []
    for d in dates:
        benchmarks.append({"date": d, "benchmark_name": "NIFTY 50 TRI", "close_value": round(24500 + np.random.uniform(-300, 300), 2)})
        benchmarks.append({"date": d, "benchmark_name": "SENSEX TRI", "close_value": round(80500 + np.random.uniform(-800, 800), 2)})
    pd.DataFrame(benchmarks).to_csv(os.path.join(RAW_DIR, "benchmark_index.csv"), index=False)
    print(" Created benchmark_index.csv")

    # 7. Portfolio Holdings
    holdings = {
        "scheme_code": [119551, 119551, 119551, 120503, 120503, 125497, 125497],
        "company_name": ["Reliance Industries Ltd", "HDFC Bank Ltd", "ICICI Bank Ltd", "Infosys Ltd", "TCS Ltd", "Blue Star Ltd", "Carborundum Universal"],
        "sector": ["Energy", "Financial Services", "Financial Services", "IT", "IT", "Consumer Durables", "Capital Goods"],
        "holding_percentage": [9.5, 8.2, 7.8, 8.9, 7.5, 5.4, 4.8],
        "market_value_crores": [1250.4, 1080.2, 1026.0, 940.5, 795.0, 320.1, 285.0]
    }
    pd.DataFrame(holdings).to_csv(os.path.join(RAW_DIR, "portfolio_holdings.csv"), index=False)
    print(" Created portfolio_holdings.csv")

    # 8. Fund Managers
    managers = {
        "manager_id": ["MGR_01", "MGR_02", "MGR_03", "MGR_04", "MGR_05"],
        "manager_name": ["R. Srinivasan", "Sankaran Naren", "Sailesh Raj Bhan", "Shreyash Devalkar", "Harsha Upadhyaya"],
        "qualification": ["B.Com, MFM", "B.Tech (IIT-M), PGDM (IIM-C)", "MBA (Finance)", "B.E., M.M.S.", "B.E., PGDM (IIM-L)"],
        "experience_years": [30, 32, 27, 20, 24],
        "total_schemes_managed": [6, 8, 5, 4, 7]
    }
    pd.DataFrame(managers).to_csv(os.path.join(RAW_DIR, "fund_managers.csv"), index=False)
    print(" Created fund_managers.csv")

    # 9. Exit Load Rules
    exit_rules = {
        "scheme_code": [125497, 119551, 120503, 118632, 119092, 120841],
        "holding_days_threshold": [365, 365, 365, 365, 365, 365],
        "exit_load_pct": [1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    }
    pd.DataFrame(exit_rules).to_csv(os.path.join(RAW_DIR, "exit_load_rules.csv"), index=False)
    print(" Created exit_load_rules.csv")

if __name__ == "__main__":
    generate_all_datasets()
