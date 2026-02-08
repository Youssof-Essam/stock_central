from airflow.decorators import dag, task
from airflow.utils.dates import days_ago
from datetime import timedelta


# --- Configuration ---
STOCKS = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "TSLA"]
API_URL = "http://ingest:8000/stocks/ingest"

# --- DAG Definition ---
@dag(
    dag_id="daily_stock_feature_ingestion",
    schedule_interval="@daily",
    start_date=days_ago(30),
    catchup=True,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(seconds=30),
    },
    tags=["stocks", "features"],
)
def daily_stock_feature_ingestion():


    @task
    def fetch_stock_history(symbol: str) -> list:
        """
        Fetch the last 60 days of stock data using yfinance.
        Convert to JSON-serializable list of dicts.
        """
        import yfinance as yf

        df = yf.download(symbol, period="60d", interval="1d", progress=False)
        if df.empty:
            return []  # return empty list instead of DataFrame
        df = df.reset_index()  # ensure Date column exists
        df["symbol"] = symbol
        print(f"DataFrame: {df.head()}")
        return df.to_dict(orient="records")  # JSON-serializable list

    @task
    def calculate_features(input_list: list) -> dict:
        """
        Calculate 20-day rolling average and Bollinger Bands.
        Return the latest row as dict.

        """
        import pandas as pd

        if not input_list:
            return {}  # return empty dict if no data
        df = pd.DataFrame(input_list)
        df["rolling_avg_20"] = df["Close"].rolling(window=20, min_periods=1).mean()
        df["std_20"] = df["Close"].rolling(window=20, min_periods=1).std()
        df["bb_upper"] = df["rolling_avg_20"] + 2 * df["std_20"]
        df["bb_lower"] = df["rolling_avg_20"] - 2 * df["std_20"]

        last_row = df.iloc[-1]
        print(f"DataFrame: {df.head()}")
        return {
            "symbol": last_row["symbol"],
            "date": last_row["Date"].strftime("%Y-%m-%d"),
            "open": float(last_row["Open"]),
            "high": float(last_row["High"]),
            "low": float(last_row["Low"]),
            "close": float(last_row["Close"]),
            "volume": int(last_row["Volume"]),
            "rolling_avg_20": float(last_row["rolling_avg_20"]),
            "bb_upper": float(last_row["bb_upper"]),
            "bb_lower": float(last_row["bb_lower"]),
        }

    @task
    def push_to_api(features_list: list):
        """
        Push list of stock feature dicts to FastAPI endpoint.
        """
        import requests

        for stock_data in features_list:
            if stock_data:  # skip empty dicts
                try:
                    response = requests.post(API_URL, json=stock_data)
                    response.raise_for_status()
                    print(response.status_code)
                except Exception as e:
                    print(f"Failed to push {stock_data['symbol']}: {e}")

    # --- DAG Flow ---
    fetched_data = fetch_stock_history.expand(symbol=STOCKS)  # each item: list of dicts
    features_data = calculate_features.expand(input_list=fetched_data)  # each item: dict
    push_to_api(features_data)

# Instantiate DAG
dag = daily_stock_feature_ingestion()
