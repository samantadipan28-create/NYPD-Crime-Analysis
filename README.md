# NYPD-Crime-Analysis

# NYPD Crime Analysis 🗽

An end-to-end data analytics project analyzing New York City arrest data to uncover patterns in crime across boroughs, demographics, and crime types.

## Tools Used
- **Python & Pandas** — data cleaning and preprocessing
- **SQL (SQLite)** — querying and analysis
- **Excel** — summary tables
- **Power BI** — interactive dashboard

## Dataset
- **Source:** Kaggle — NYPD Arrests Dataset (2024)
- **Size:** ~128,000 rows, 13 columns
- **Columns:** Arrest date, crime type, borough, law category, perpetrator demographics (age, sex, race), location coordinates

## Analysis Questions
1. Which borough has the most arrests?
2. Which borough has the most felony arrests?
3. What is the most common crime type?
4. How do arrests break down by gender, race, and age group?
5. Which month has the highest arrest count?
6. What is the distribution of arrests by law category (Felony, Misdemeanor, Violation)?

## Key Findings
- **Brooklyn** has the highest number of arrests across all boroughs, including felony arrests
- **Assault** is the most common crime type, significantly ahead of other offenses
- **Males** account for ~82% of all arrests
- The **25–44 age group** commits the most crimes by a large margin
- **Misdemeanors** make up the majority of arrests (~57%), followed by Felonies (~42%)
- **May** recorded the highest number of arrests in 2024

## Project Structure
```
NYPD_Crime_Analysis/
├── data/
│   ├── raw/                  # Original downloaded dataset
│   └── cleaned/              # Cleaned dataset after preprocessing
├── notebooks/
│   └── nypd_analysis.py      # Main Python analysis script
├── sql/
│   └── queries.sql           # All SQL queries used for analysis
├── excel/
│   └── nypd_summary.xlsx     # Summary tables exported from SQL
└── NYPD_Crime_Analysis.pbix  # Power BI dashboard file
```

## Dashboard Preview
![Dashboard](dashboard.png)

## How to Run
1. Clone the repo
2. Install dependencies: `pip install pandas openpyxl`
3. Run `notebooks/nypd_analysis.py`
4. Open `NYPD_Crime_Analysis.pbix` in Power BI Desktop

## Author
Dipan Samanta — Aspiring Data Analyst
