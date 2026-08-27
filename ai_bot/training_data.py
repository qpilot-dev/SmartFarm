import json
from datetime import datetime
from pathlib import Path


# ==================================================
# DATASET PATH
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "training"
    / "examples.json"
)


# ==================================================
# SAVE INTERACTION
# ==================================================

def save_interaction(
    question: str,
    sql: str,
    generated_answer: str
):
    """
    Enregistre une interaction générée par SmartFarm.

    La réponse générée pourra être vérifiée ultérieurement
    depuis le mode programmeur.
    """

    DATA_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if DATA_PATH.exists():

        with open(
            DATA_PATH,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

    else:

        data = []

    next_id = (
        max(
            [item["id"] for item in data],
            default=0
        ) + 1
    )

    interaction = {
        "id": next_id,
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "sql": sql,
        "generated_answer": generated_answer,
        "correct_answer": "",
        "validated": False
    }

    data.append(interaction)

    with open(
        DATA_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=4
        )


