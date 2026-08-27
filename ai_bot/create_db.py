import sqlite3
import pandas as pd

DB_PATH = "data/processed/smartfarm.db"
CSV_PATH = "data/processed/clean_data.csv"


def creer_base_de_donnees():
    df = pd.read_csv(
        CSV_PATH
    )

    conn = sqlite3.connect(
        DB_PATH
    )

    cur = conn.cursor()

    # Créer la table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS clean_data (
            timestamp TEXT,
            secteur TEXT,
            température REAL,
            humidité REAL,
            humidité_sol REAL,
            alerte_stress_hydrique INTEGER,
            risque_prédit REAL
        );
    """)

    # Vider la table si elle existe déjà
    cur.execute(
        "DELETE FROM clean_data;"
    )

    # Insérer les données ligne par ligne
    for _, row in df.iterrows():

        cur.execute("""
            INSERT INTO clean_data VALUES (?, ?, ?, ?, ?, ?, ?)
        """, tuple(row))

    conn.commit()
    conn.close()

    print(
        "✔ Base de données créée dans "
        "data/processed/smartfarm.db"
    )


if __name__ == "__main__":
    creer_base_de_donnees()