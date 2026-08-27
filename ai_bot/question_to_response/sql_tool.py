"""
SQL Tool pour SmartFarm - Query → Réponse.

Ce module exécute de manière contrôlée les requêtes SQL
générées par Question → Query contre la base de données SQLite.

La tool retourne les résultats dans un format structuré
afin qu'ils puissent ensuite être utilisés par le LLM.
"""

import sqlite3
from pathlib import Path


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "smartfarm.db"
)


def validate_sql(sql: str) -> None:
    """
    Valide que la requête SQL est en lecture seule.

    Parameters
    ----------
    sql:
        Requête SQL à exécuter.

    Raises
    ------
    ValueError
        Si la requête est vide ou contient des opérations
        non autorisées.
    """

    if not sql or not sql.strip():
        raise ValueError(
            "La requête SQL ne peut pas être vide."
        )

    normalized_sql = sql.strip().upper()

    # -----------------------------------
    # Seules les requêtes SELECT sont autorisées
    # -----------------------------------

    if not normalized_sql.startswith("SELECT"):
        raise ValueError(
            "Seules les requêtes SELECT sont autorisées."
        )

    # -----------------------------------
    # Bloquer les opérations dangereuses
    # -----------------------------------

    forbidden_operations = [
        "INSERT",
        "UPDATE",
        "DELETE",
        "DROP",
        "ALTER",
        "CREATE",
        "REPLACE",
        "ATTACH",
        "DETACH",
        "PRAGMA"
    ]

    for operation in forbidden_operations:

        if operation in normalized_sql:

            raise ValueError(
                f"Opération SQL non autorisée : {operation}"
            )

    # -----------------------------------
    # Éviter les requêtes multiples
    # -----------------------------------

    sql_without_trailing_semicolon = (
        normalized_sql.rstrip(";").strip()
    )

    if ";" in sql_without_trailing_semicolon:

        raise ValueError(
            "Les requêtes SQL multiples ne sont pas autorisées."
        )


def execute_query(sql: str) -> dict:
    """
    Exécute une requête SQL en lecture seule contre SQLite.

    Parameters
    ----------
    sql:
        Requête SELECT préalablement générée.

    Returns
    -------
    dict
        Résultats structurés :

        {
            "columns": [...],
            "rows": [...]
        }
    """

    validate_sql(sql)

    connection = None

    try:

        connection = sqlite3.connect(
            DATABASE_PATH
        )

        cursor = connection.cursor()

        cursor.execute(sql)

        rows = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        return {
            "columns": columns,
            "rows": rows
        }

    except sqlite3.Error as e:

        raise RuntimeError(
            f"Erreur lors de l'exécution de la requête SQL : {e}"
        )

    finally:

        if connection is not None:
            connection.close()


def print_query_results(
    query_results: dict
) -> None:
    """
    Affiche les résultats d'une requête de manière lisible.
    """

    columns = query_results.get(
        "columns",
        []
    )

    rows = query_results.get(
        "rows",
        []
    )

    if not columns:

        print("Aucune colonne n'a été retournée.")
        return

    print(
        "\nColonnes :"
    )

    print(
        " | ".join(columns)
    )

    print(
        "\nRésultats :"
    )

    if not rows:

        print(
            "La requête n'a retourné aucun résultat."
        )

        return

    for row in rows:

        print(
            " | ".join(
                str(value)
                for value in row
            )
        )