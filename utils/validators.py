import pandas as pd

REQUIRED_COLUMNS = {"price", "promotion"}

def validate_csv(df: pd.DataFrame):
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
