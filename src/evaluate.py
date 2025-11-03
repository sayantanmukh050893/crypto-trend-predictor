import pandas as pd
import joblib
from sklearn.metrics import accuracy_score
import mlflow
import yaml

with open("params.yaml") as f:
    params = yaml.safe_load(f)

def evaluate():
    df = pd.read_csv("data/processed/data.csv")
    X = df.drop("target", axis=1)
    y = df["target"]
    model = joblib.load("models/model.pkl")
    preds = model.predict(X)
    acc = accuracy_score(y, preds)
    mlflow.log_metric("full_accuracy", acc)

    if acc < params["evaluate"]["threshold"]:
        print("Performance dropped. Retraining needed.")
        return False
    print("Performance acceptable.")
    return True

if __name__ == "__main__":
    evaluate()