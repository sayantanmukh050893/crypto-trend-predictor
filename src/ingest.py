import requests
import pandas as pd
from datetime import datetime
import os

def fetch_data():
    url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
    params = {
        "vs_currency": "usd",
        "days": "30",
        "interval": "daily"
    }
    response = requests.get(url, params=params)
    data = response.json()

    df = pd.DataFrame({
        "timestamp": [datetime.fromtimestamp(x[0] / 1000) for x in data["prices"]],
        "price": [x[1] for x in data["prices"]],
        "market_cap": [x[1] for x in data["market_caps"]],
        "volume": [x[1] for x in data["total_volumes"]],
    })

    df["target"] = (df["price"].diff().shift(-1) > 0).astype(int)
    today = datetime.now().strftime("%Y-%m-%d")
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv(f"data/raw/data_{today}.csv", index=False)

if __name__ == "__main__":
    fetch_data()