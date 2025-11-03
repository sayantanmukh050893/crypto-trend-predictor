import pandas as pd
import joblib
import mlflow
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import yaml

with open("params.yaml") as f:
    params = yaml.safe_load(f)

mlflow.set_experiment("CryptoTrend")

def train():
    df = pd.read_csv("data/processed/data.csv")
    X = df.drop("target", axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=params["train"]["n_estimators"])
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    mlflow.log_params(params["train"])
    mlflow.log_metric("accuracy", acc)
    joblib.dump(model, "models/model.pkl")
    mlflow.log_artifact("models/model.pkl")

if __name__ == "__main__":
    train()