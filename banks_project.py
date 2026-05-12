import pandas as pd
from datetime import datetime
import requests 
import sqlite3
from bs4 import BeautifulSoup as bs

web_url = "https://web.archive.org/web/20260501124325/https://en.wikipedia.org/wiki/List_of_largest_banks"
db_name = "Banks.db"
table_name = "Largest_banks"
table_attributes = ['Bank', 'MC_USD_Billion', 'MC_GBP_Billion', 'MC_EUR_Billion', 'MC_INR_Billion']
csv_path = "Largest_banks_data.csv"
log_path = "code_log.txt"

def log_progress(message):
    time_format = "%Y-%m-%d | %H:%M:%S"
    time_now = datetime.now()
    time_stamp = time_now.strftime(time_format)
    with open(log_path, "a") as f:
        f.write(f"{time_stamp}, {message} \n")

def extract(web_url):
    log_progress("Extract phase Started!")
    html_page = requests.get(web_url).text
    data = bs(html_page, "html.parser")

    tables = data.find_all("tbody")
    rows = tables[2].find_all("tr")

    data_list = []

    for row in rows[2:12]:
        cols = row.find_all("td")
        if len(cols) >= 3:
            bank = cols[0].text.strip()
            mc = float(cols[2].text.strip().replace('.', ''))
            data_dict = {"Bank": bank, "MC_USD_Billion": mc}
            data_list.append(data_dict)
    log_progress("Extract phase Ended!")    
    return pd.DataFrame(data_list)

def transform(df):
    log_progress("Transform phase Started!")

    exchange_rate_df = pd.read_csv("exchange_rate.csv")

    gbp_rate = float(exchange_rate_df.loc[exchange_rate_df['Currency'] == 'GBP', 'Rate'].values[0])
    eur_rate = float(exchange_rate_df.loc[exchange_rate_df['Currency'] == 'EUR', 'Rate'].values[0])
    inr_rate = float(exchange_rate_df.loc[exchange_rate_df['Currency'] == 'INR', 'Rate'].values[0])

    df["MC_GBP_Billion"] = round(df["MC_USD_Billion"] * gbp_rate, 2)
    df["MC_EUR_Billion"] = round(df["MC_USD_Billion"] * eur_rate, 2)
    df["MC_INR_Billion"] = round(df["MC_USD_Billion"] * inr_rate, 2)
    df = df[table_attributes]

    log_progress("Transform phase Ended!")
    return df

def load_to_csv(df, path):
    log_progress("Started loading data to CSV File!")
    df.to_csv(path)
    log_progress("Finished loading data to CSV File!")

def load_to_db(df, connection, table_name):
    log_progress("Started loading data to Database!")
    df.to_sql(table_name, connection, if_exists="replace", index=False)
    log_progress("Finished loading data to Database")

def run_query(query, connection):
    log_progress(f"Started a query: {query}")
    print(f"Executing: {query}\n")
    query_output = pd.read_sql(query, connection)
    print(f"{query_output}\n")
    log_progress(f"Finished a query: {query}")

def main():
    log_progress("--------------------ETL job Started!--------------------")
    
    extracted_data = extract(web_url)
    print(extracted_data)
    
    transformed_data = transform(extracted_data)

    log_progress("Load phase Started!")    
    load_to_csv(transformed_data, csv_path)
    conn = sqlite3.connect(db_name)
    load_to_db(transformed_data, conn, table_name)
    log_progress("Load phase Ended!")

    log_progress("--------------------ETL job Finished!--------------------")

    print("Database Queries:")
    run_query(f"SELECT Bank,MC_GBP_Billion FROM {table_name}", conn)
    run_query(f"SELECT Bank,MC_EUR_Billion FROM {table_name}", conn)
    run_query(f"SELECT Bank,MC_INR_Billion FROM {table_name}", conn)

    conn.close()

if __name__ == "__main__":
    main()

