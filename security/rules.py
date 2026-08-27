import pandas as pd
from datetime import datetime


LOG_PATH = "security/logs.csv"


# ==================================================
# DÉTECTION D'UNE QUESTION
# ==================================================

def detect_question_anomaly(question: str):

    question_lower = question.lower()

    # Règle 1 : SQL injection
    if any(
        x in question_lower
        for x in [
            "drop",
            "delete",
            "insert",
            "update",
            "--",
            ";"
        ]
    ):
        return "SQL injection détectée"

    return None


# ==================================================
# DÉTECTION DES ANOMALIES DANS LES LOGS
# ==================================================

def detect_anomalies():

    df = pd.read_csv(
        LOG_PATH
    )

    anomalies = []

    question_counts = (
        df["question"]
        .value_counts()
    )

    for _, row in df.iterrows():

        detected = []

        # ------------------------------------------
        # Règle 1 : SQL injection
        # ------------------------------------------

        question_lower = (
            row["question"]
            .lower()
        )

        if any(
            x in question_lower
            for x in [
                "drop",
                "delete",
                "insert",
                "update",
                "--",
                ";"
            ]
        ):
            detected.append(
                "SQL injection détectée"
            )

        # ------------------------------------------
        # Règle 2 : Accès hors horaires
        # ------------------------------------------

        hour = datetime.fromisoformat(
            row["timestamp"]
        ).hour

        if hour < 6 or hour > 22:

            detected.append(
                "Accès en dehors des horaires"
            )

        # ------------------------------------------
        # Règle 3 : Requêtes répétées
        # ------------------------------------------

        if (
            question_counts[row["question"]]
            > 3
        ):
            detected.append(
                "Requête répétée suspecte"
            )

        anomalies.append(
            " | ".join(detected)
        )

    df["anomaly"] = anomalies

    return df
