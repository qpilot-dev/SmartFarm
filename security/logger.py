import csv
import os
from datetime import datetime


LOG_PATH = "security/logs.csv"


def log_interaction(
    question: str,
    sql: str,
    ip: str = "127.0.0.1",
    user: str = "anonymous"
):
    os.makedirs(
        "security",
        exist_ok=True
    )

    file_exists = os.path.exists(
        LOG_PATH
    )

    with open(
        LOG_PATH,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "ip",
                "user",
                "question",
                "sql",
                "anomaly"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            ip,
            user,
            question,
            sql,
            ""
        ])