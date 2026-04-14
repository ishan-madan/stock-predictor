import requests
import pandas as pd
import datetime
import time
import os


def scrape_yahoo_data(ticker, years=2):

    end = int(time.time())
    start = end - years * 365 * 24 * 60 * 60

    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?period1={start}&period2={end}&interval=1d"

    headers = {"User-Agent": "Mozilla/5.0"}

    r = requests.get(url, headers=headers)

    if r.status_code != 200:
        print(f"Failed for {ticker}")
        return None

    data = r.json()["chart"]["result"][0]

    timestamps = data["timestamp"]
    quote = data["indicators"]["quote"][0]

    dates = [
        datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
        for ts in timestamps
    ]

    df = pd.DataFrame({
        "Date": dates,
        "Open": quote["open"],
        "High": quote["high"],
        "Low": quote["low"],
        "Close": quote["close"],
        "Volume": quote["volume"]
    })

    df["Ticker"] = ticker

    return df


# -------- TICKERS --------
tickers = [
    "AAPL",
    "MSFT",
    "NVDA",
    "TSLA",
    "AMZN",
    "GOOG",
    "META",
    "INTC",
    "AMD",
    "NFLX",
    "PYPL",
    "ADBE",
    "CRM",
    "ORCL",
    "IBM",
    "CSCO",
    "QCOM",
    "AVGO",
    "TXN",
    "ADP",
    "FIS"
]


# -------- CREATE DATA FOLDER --------
os.makedirs("data", exist_ok=True)

combined_data = []

for ticker in tickers:

    print(f"Downloading {ticker}...")

    df = scrape_yahoo_data(ticker, years=2)

    if df is None:
        continue

    # Save individual stock file
    df.to_csv(f"data/{ticker}.csv", index=False)

    combined_data.append(df)

    time.sleep(1)  # avoid rate limiting


# -------- COMBINE DATASETS --------
combined_df = pd.concat(combined_data, ignore_index=True)

combined_df.to_csv("combined_data.csv", index=False)

print("Saved combined_data.csv")