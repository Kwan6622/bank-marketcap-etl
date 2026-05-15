# Bank Market Cap ETL Pipeline

A Python-based ETL (Extract, Transform, Load) project that extracts global bank market capitalization data from the web, converts values into multiple currencies, and stores the processed data in CSV and SQLite database formats.

---

# Project Overview

This project demonstrates a complete ETL workflow commonly used in Data Engineering.

The pipeline:

1. Extracts bank market capitalization data from an online source
2. Cleans and transforms the dataset using Pandas
3. Converts USD market cap values into:
   - GBP
   - EUR
   - INR
4. Stores transformed data into:
   - CSV files
   - SQLite database
5. Logs ETL progress into a log file

---

# Technologies Used

- Python
- Pandas
- BeautifulSoup4
- Requests
- SQLite3

---

# Project Structure

```bash
bank-marketcap-etl/
│
├── banks_project.py
├── exchange_rate.csv
├── Largest_banks_data.csv
├── Banks.db
├── code_log.txt
├── README.md
└── requirements.txt
```

---

# Dataset Columns

| Column | Description |
|---|---|
| Name | Bank name |
| MC_USD_Billion | Market capitalization in USD |
| MC_GBP_Billion | Market capitalization in GBP |
| MC_EUR_Billion | Market capitalization in EUR |
| MC_INR_Billion | Market capitalization in INR |

---

# ETL Process

## 1. Extract
- Scrapes bank market capitalization data from a web source
- Parses HTML tables using BeautifulSoup

## 2. Transform
- Reads exchange rates from `exchange_rate.csv`
- Converts USD values into GBP, EUR, and INR
- Rounds converted values to 2 decimal places

## 3. Load
- Saves transformed data into:
  - CSV format
  - SQLite database

## 4. Logging
- Writes ETL progress timestamps into `code_log.txt`

---

# Installation

Install dependencies:

```bash
pip install -r requirements.txt
```


Clone the repository:

```bash
git clone https://github.com/yourusername/bank-marketcap-etl.git
cd bank-marketcap-etl
```


---

# Requirements

Create a `requirements.txt` file with:

```txt
pandas
beautifulsoup4
requests
lxml
```

---

# Running the Project

Run the ETL pipeline:

```bash
python banks_project.py
```

---

# Example Output

| Name | MC_USD_Billion | MC_GBP_Billion |
|---|---|---|
| JPMorgan Chase | 432.12 | 345.70 |
| Bank of America | 231.55 | 185.24 |

---

# Features

- Web scraping using BeautifulSoup
- Data cleaning and transformation with Pandas
- Currency conversion support
- CSV export
- SQLite database storage
- ETL logging system

---

# Learning Objectives

This project helps practice:

- Web scraping
- Data extraction
- Data transformation
- Currency conversion
- SQLite database operations
- Logging
- ETL pipeline architecture
- Pandas DataFrame operations

---

# Future Improvements

- Add automated scheduling
- Integrate live exchange rate APIs
- Add data visualization dashboards
- Deploy pipeline using Apache Airflow
- Store data in PostgreSQL

---

# Author

Nguyễn Quang

```