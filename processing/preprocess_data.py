import pandas as pd

def load_and_preprocess_data(csv_path):
    """
    Load dataset from CSV and perform preprocessing and feature engineering.
    """

    # Load data
    df = pd.read_csv(csv_path)

    # Convert date column
    df["date"] = pd.to_datetime(df["date"])

    # Feature engineering
    df["day_of_week"] = df["date"].dt.dayofweek
    df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)

    # Select features and target
    X = df[["price", "promotion", "day_of_week", "is_weekend"]]
    y = df["sales"]

    return X, y
