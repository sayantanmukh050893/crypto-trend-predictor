import pandas as pd
import glob
import os

def preprocess():
    files = sorted(glob.glob("data/raw/data_*.csv"))
    df = pd.concat([pd.read_csv(f) for f in files])
    df = df.dropna().reset_index(drop=True)

    # Feature engineering
    df["price_change"] = df["price"].pct_change()
    df["volume_change"] = df["volume"].pct_change()
    df["market_cap_change"] = df["market_cap"].pct_change()

    df["target"] = df["target"].shift(-1)  # Predict next day's movement
    df = df.dropna()

    features = df[["price_change", "volume_change", "market_cap_change"]]
    features["target"] = df["target"]

    os.makedirs("data/processed", exist_ok=True)
    features.to_csv("data/processed/data.csv", index=False)

if __name__ == "__main__":
    preprocess()