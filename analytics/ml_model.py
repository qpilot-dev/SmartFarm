import pandas as pd
from sklearn.linear_model import LogisticRegression

PROCESSED_PATH = "data/processed/clean_data.csv"


def entrainer_modele(df):
    X = df[
        [
            "température",
            "humidité_sol",
            "humidité"
        ]
    ]

    y = df["alerte_stress_hydrique"]

    modele = LogisticRegression()

    modele.fit(
        X,
        y
    )

    df["risque_prédit"] = (
        modele.predict_proba(X)[:, 1]
    )

    return df


if __name__ == "__main__":

    df = pd.read_csv(
        PROCESSED_PATH
    )

    df = entrainer_modele(
        df
    )

    df.to_csv(
        PROCESSED_PATH,
        index=False
    )

    print(
        "Modèle de ML appliqué et colonne risque_prédit ajoutée"
    )