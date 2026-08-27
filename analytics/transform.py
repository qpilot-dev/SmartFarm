import pandas as pd

RAW_PATH = "data/raw/sensors.csv"
PROCESSED_PATH = "data/processed/clean_data.csv"

def load_raw_data():
    return pd.read_csv(RAW_PATH)

def clean_data(df):
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.dropna()
    return df

def save_clean_data(df):
    df.to_csv(PROCESSED_PATH, index=False)

if __name__ == "__main__":
    df = load_raw_data()
    df_clean = clean_data(df)
    save_clean_data(df_clean)
    print("Données nettoyées enregistrées dans data/processed/clean_data.csv")