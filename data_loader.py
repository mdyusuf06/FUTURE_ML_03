import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    print("Dataset loaded successfully")
    print(df.head())
    return df
