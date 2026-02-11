import pandas as pd

def load_raw_data():
    """
    Loads the raw sales dataset from CSV.
    """
    data = pd.read_csv("data/sales_data.csv")
    return data


if __name__ == "__main__":
    data = load_raw_data()

    print("First 5 rows of the dataset:")
    print(data.head())

    print("\nDataset structure:")
    print(data.info())

    print("\nSummary statistics:")
    print(data.describe())
