import pandas as pd

def load_data(path="data/energy.csv"):
    df = pd.read_csv(path, parse_dates=["timestamp"])
    return df.sort_values(["device_id", "timestamp"])