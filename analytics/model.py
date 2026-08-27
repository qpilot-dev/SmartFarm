import pandas as pd

PROCESSED_PATH = "data/processed/clean_data.csv"


def calculer_stress_hydrique(df):
    df["alerte_stress_hydrique"] = (
        (df["humidité_sol"] < 40) &
        (df["température"] > 32)
    ).astype(int)

    return df


if __name__ == "__main__":
    df = pd.read_csv(PROCESSED_PATH)

    df = calculer_stress_hydrique(df)

    df.to_csv(
        PROCESSED_PATH,
        index=False
    )