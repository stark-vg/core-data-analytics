# Core Data Analytics - Mutual Fund Data Platform

An end-to-end Data Engineering & Mutual Fund Analytics Platform built to ingest, clean, transform, profile, analyze, and visualize mutual fund datasets in India.

---

## 📁 Repository Folder Structure

```text
core-data-analytics/
├── data/
│   ├── raw/                # Unprocessed CSV datasets & live NAV downloads
│   └── processed/          # Cleaned & transformed analytics ready data
├── notebooks/              # Exploratory Data Analysis (EDA) & Jupyter notebooks
├── sql/                    # SQL schema definitions & analytical queries
├── dashboard/              # Streamlit / Web dashboard components & assets
├── reports/                # Data Quality Summaries & analytical markdown reports
├── live_nav_fetch.py       # Live & historical NAV API fetcher (mfapi.in)
├── data_ingestion.py       # 10 CSV dataset loader, profiler & AMFI validator
├── generate_datasets.py    # Generator module for core AMC analytics datasets
├── requirements.txt        # Python package dependencies
├── .gitignore              # Git ignore configuration
└── README.md               # Project documentation
```

---

## 🛠️ Requirements & Installation

1. **Clone Repository & Navigate**:
   ```bash
   git clone https://github.com/<your-username>/core-data-analytics.git
   cd core-data-analytics
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 How to Run

### Step 1: Fetch Live NAV Data
Fetches historical and live NAV records for target schemes directly from the `mfapi.in` API:
```bash
python live_nav_fetch.py
```

### Step 2: Generate Core Analytics Datasets
Populates the 10 raw CSV datasets in `data/raw/`:
```bash
python generate_datasets.py
```

### Step 3: Run Ingestion, Profiling & Validation
Loads all 10 CSV datasets, inspects `.shape`, `.dtypes`, and `.head()`, explores Fund Master, validates AMFI referential integrity, and generates `reports/data_quality_summary.md`:
```bash
python data_ingestion.py
```

---

## 🌐 GitHub Integration

To push local commits to your GitHub account (`https://github.com/<your-username>/core-data-analytics`):

```bash
# Rename default branch to main
git branch -M main

# Link your remote GitHub repository
git remote add origin https://github.com/<your-username>/core-data-analytics.git

# Push Day 1 commit to GitHub
git push -u origin main
```

---

## 📋 Deliverables Included
- [x] `live_nav_fetch.py`
- [x] `data_ingestion.py`
- [x] `requirements.txt`
- [x] `reports/data_quality_summary.md`
- [x] Git Repo initialized with commit: `"Day 1: Data ingestion complete"`
