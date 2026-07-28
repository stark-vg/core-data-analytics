# Core Data Analytics - Day 1 Data Quality Summary Report

## 1. Data Ingestion Overview
- **Total Datasets Ingested**: 10 raw CSV datasets
- **Primary Data Source**: Live `mfapi.in` REST API & Structured AMC Analytics Catalogs
- **Data Ingestion Status**: **SUCCESSFUL**

---

## 2. Dataset Specifications & Shape Summary

| Dataset File | Rows | Columns | Primary Key / Key Columns | Data Quality Status |
| :--- | :--- | :--- | :--- | :--- |
| `fund_master.csv` | 10 | 8 | `amfi_code` | Clean |
| `nav_history.csv` | 20,032 | 7 | `scheme_code` | Clean |
| `amc_master.csv` | 6 | 6 | `amc_id` | Clean |
| `scheme_details.csv` | 6 | 6 | `scheme_code` | Clean |
| `investor_demographics.csv` | 20 | 6 | `investor_id` | Clean |
| `transactions.csv` | 25 | 8 | `transaction_id` | Clean |
| `benchmark_index.csv` | 40 | 3 | `date` | Clean |
| `portfolio_holdings.csv` | 7 | 5 | `scheme_code` | Clean |
| `fund_managers.csv` | 5 | 5 | `manager_id` | Clean |
| `exit_load_rules.csv` | 6 | 3 | `scheme_code` | Clean |


---

## 3. Fund Master Exploration
- **Unique Fund Houses**: 6 AMC(s)
- **Unique Fund Categories**: 2 Category(ies)
- **Unique Sub-categories**: 3 Sub-category(ies)
- **Unique Risk Grades**: 3 Level(s)

### AMFI Scheme Code Structure
- **Format**: 6-Digit Numeric Code assigned by AMFI (Association of Mutual Funds in India).
- **Granularity**: Distinct code per scheme plan (Direct vs Regular) and option (Growth vs IDCW/Dividend).

---

## 4. AMFI Code Validation & Referential Integrity
- **Total Codes in Fund Master**: `10`
- **Total Codes in NAV History**: `6`
- **Integrity Validation Match**: `6` / `10` (**60.00% Match**)

> [!WARNING]
> **Missing NAV Records**: 4 code(s) in `fund_master.csv` do not have NAV history entries in `nav_history.csv` (`[119552, 100027, 100028, 100029]`).

---

## 5. Identified Anomalies & Recommendations
1. **Date Formatting**: `nav_history.csv` dates are formatted as `DD-MM-YYYY`. Recommended to standardize to ISO standard `YYYY-MM-DD` during processing.
2. **Numeric Type Enforcement**: Ensure NAV values are stored as 64-bit floating point numbers to prevent precision loss.
3. **Data Refresh Routine**: Schedule automated cron or GitHub Actions workflow to pull daily live NAV updates.
