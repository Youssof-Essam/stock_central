from airflow.decorators import dag, task
from airflow.utils.dates import days_ago
from datetime import timedelta
import requests
import pandas as pd
import time

# --- Configuration ---
STOCKS = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "TSLA"]
API_KEY = "IV15G80Q4DQYOHDA"
REQUEST_DELAY = 12  # seconds between requests to avoid rate limit
API_URL = "http://ingest:8000/stocks/ingest"

# --- DAG Definition ---
@dag(
    dag_id="daily_stock_feature_ingestion_alpha",
    schedule_interval="@daily",
    start_date=days_ago(30),
    catchup=True,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(seconds=30),
    },
    tags=["stocks", "features", "alpha_vantage"],
)
def daily_stock_feature_ingestion_alpha():

    @task
    def fetch_and_calculate_all():
        results = []

        for symbol in STOCKS:
            for attempt in range(3):
                try:
                    # Fetch data from Alpha Vantage
                    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}&outputsize=compact"
                    response = requests.get(url, timeout=10)
                    data = response.json()

                    if "Time Series (Daily)" not in data:
                        print(f"No data returned for {symbol}, attempt {attempt + 1}")
                        time.sleep(REQUEST_DELAY)
                        continue

                    ts = data["Time Series (Daily)"]
                    df = pd.DataFrame.from_dict(ts, orient="index").sort_index()
                    df.index = pd.to_datetime(df.index)
                    df["symbol"] = symbol

                    # --- FIX: correct volume column for TIME_SERIES_DAILY ---
                    df = df.rename(columns={
                        "1. open": "Open",
                        "2. high": "High",
                        "3. low": "Low",
                        "4. close": "Close",
                        "5. volume": "Volume"  # <-- changed from 6. volume
                    })

                    # Calculate 20-day rolling average and Bollinger Bands
                    df["rolling_avg_20"] = df["Close"].rolling(window=20, min_periods=1).mean()
                    df["std_20"] = df["Close"].rolling(window=20, min_periods=1).std()
                    df["bb_upper"] = df["rolling_avg_20"] + 2 * df["std_20"]
                    df["bb_lower"] = df["rolling_avg_20"] - 2 * df["std_20"]

                    last_row = df.iloc[-1]

                    stock_data = {
                        "symbol": last_row["symbol"],
                        "date": last_row.name.strftime("%Y-%m-%d"),
                        "open": float(last_row["Open"]),
                        "high": float(last_row["High"]),
                        "low": float(last_row["Low"]),
                        "close": float(last_row["Close"]),
                        "volume": int(last_row["Volume"]),
                        "rolling_avg_20": float(last_row["rolling_avg_20"]),
                        "bb_upper": float(last_row["bb_upper"]),
                        "bb_lower": float(last_row["bb_lower"]),
                    }

                    results.append(stock_data)
                    break  # success, no need for further attempts

                except Exception as e:
                    print(f"Error fetching {symbol}, attempt {attempt + 1}: {e}")
                    time.sleep(REQUEST_DELAY)
                    continue
            else:
                print(f"Failed to fetch data for {symbol} after 3 attempts")
                results.append({})

        return results

    @task
    def push_to_api(features_list: list):
        for stock_data in features_list:
            if stock_data:
                try:
                    response = requests.post(API_URL, json=stock_data)
                    response.raise_for_status()
                    print(f"Pushed {stock_data['symbol']}: {response.status_code}")
                except Exception as e:
                    print(f"Failed to push {stock_data['symbol']}: {e}")

    # --- DAG Flow ---
    features_data = fetch_and_calculate_all()
    push_to_api(features_data)


# Instantiate DAG
dag = daily_stock_feature_ingestion_alpha()
