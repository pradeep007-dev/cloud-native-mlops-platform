import joblib
import json
import os
from datetime import datetime
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

from processing.preprocess_data import load_and_preprocess_data


# Get project root directory safely
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")
VERSION_DIR = os.path.join(MODEL_DIR, "versions")


def train_and_evaluate_model():
    X, y = load_and_preprocess_data("data/sales_data.csv")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)

    # Ensure directories exist
    os.makedirs(VERSION_DIR, exist_ok=True)

    # Model versioning
    version = f"v{int(datetime.now().timestamp())}"
    model_path = os.path.join(VERSION_DIR, f"model_{version}.pkl")

    joblib.dump(model, model_path)

    # Metadata logging
    metadata = {
        "model_version": version,
        "trained_at": datetime.now().isoformat(),
        "mae": mae,
        "features": list(X.columns),
        "dataset": "sales_data.csv"
    }

    metadata_path = os.path.join(MODEL_DIR, "metadata.json")
    with open(metadata_path, "w") as f:
        json.dump(metadata, f, indent=4)

    return mae, model_path


if __name__ == "__main__":
    mae, path = train_and_evaluate_model()
    print("Model trained and saved successfully")
    print("Model path:", path)
    print("Mean Absolute Error (MAE):", mae)
