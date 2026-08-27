from ai_bot.question_to_query.schema import SCHEMA


ALLOWED_OPERATIONS = {
    "AVG",
    "SUM",
    "MIN",
    "MAX",
    "COUNT",
    "DISTINCT",
    "COUNT_DISTINCT"
}

ALLOWED_FILTER_OPERATIONS = {
    "=",
    "!=",
    ">",
    ">=",
    "<",
    "<="
}


# ==================================================
# VALIDATION DES COLONNES
# ==================================================

def validate_column(column):

    if column not in SCHEMA["columns"]:

        raise ValueError(
            f"Colonne non autorisée : {column}"
        )


# ==================================================
# VALIDATION DU PLAN
# ==================================================

def validate_plan(plan):

    if not isinstance(plan, dict):
        raise ValueError(
            "Le QueryPlan doit être un objet."
        )

    dimensions = plan.get(
        "dimensions",
        []
    )

    metrics = plan.get(
        "metrics",
        []
    )

    operation = plan.get(
        "operation"
    )

    filters = plan.get(
        "filters",
        []
    )

    order_by = plan.get(
        "order_by"
    )

    limit = plan.get(
        "limit"
    )

    # ----------------------------------------------
    # STRUCTURE DES LISTES
    # ----------------------------------------------

    if not isinstance(dimensions, list):

        raise ValueError(
            "dimensions doit être une liste."
        )

    if not isinstance(metrics, list):

        raise ValueError(
            "metrics doit être une liste."
        )

    # ----------------------------------------------
    # DIMENSIONS
    # ----------------------------------------------

    for column in dimensions:

        validate_column(
            column
        )

    # ----------------------------------------------
    # MÉTRIQUES
    # ----------------------------------------------

    for column in metrics:

        validate_column(
            column
        )

    # ----------------------------------------------
    # OPÉRATION
    # ----------------------------------------------

    if operation is not None:

        if operation not in ALLOWED_OPERATIONS:

            raise ValueError(
                f"Opération non autorisée : "
                f"{operation}"
            )

    # ----------------------------------------------
    # COHÉRENCE DES OPÉRATIONS
    # ----------------------------------------------

    if operation in {
        "AVG",
        "SUM",
        "MIN",
        "MAX",
        "COUNT_DISTINCT"
    }:

        if not metrics:

            raise ValueError(
                f"L'opération {operation} "
                f"nécessite au moins une métrique."
            )

    if operation == "DISTINCT":

        if not dimensions:

            raise ValueError(
                "L'opération DISTINCT "
                "nécessite au moins une dimension."
            )

    # ----------------------------------------------
    # ORDER BY
    # ----------------------------------------------

    if order_by is not None:

        validate_column(
            order_by
        )

    # ----------------------------------------------
    # FILTRES
    # ----------------------------------------------

    if not isinstance(
        filters,
        list
    ):

        raise ValueError(
            "filters doit être une liste."
        )

    for filter_data in filters:

        if not isinstance(
            filter_data,
            dict
        ):

            raise ValueError(
                "Chaque filtre doit être un objet."
            )

        column = filter_data.get(
            "column"
        )

        filter_operation = filter_data.get(
            "operation"
        )

        if column is None:

            raise ValueError(
                "Le filtre ne contient pas de colonne."
            )

        validate_column(
            column
        )

        if filter_operation not in ALLOWED_FILTER_OPERATIONS:

            raise ValueError(
                f"Opération de filtre non autorisée : "
                f"{filter_operation}"
            )

        if "value" not in filter_data:

            raise ValueError(
                f"Le filtre de {column} "
                f"ne contient pas de value."
            )

    # ----------------------------------------------
    # LIMIT
    # ----------------------------------------------

    if limit is not None:

        if (
            not isinstance(
                limit,
                int
            )
            or isinstance(
                limit,
                bool
            )
        ):

            raise ValueError(
                "limit doit être un entier."
            )

        if limit <= 0:

            raise ValueError(
                "limit doit être supérieur à 0."
            )


# ==================================================
# CONVERTIR UNE VALEUR EN SQL
# ==================================================

def sql_value(value):

    # Booléens AVANT les nombres car bool
    # est une sous-classe de int en Python.

    if isinstance(
        value,
        bool
    ):

        return (
            "1"
            if value
            else "0"
        )

    # Nombres

    if isinstance(
        value,
        (int, float)
    ):

        return str(
            value
        )

    # Texte

    if isinstance(
        value,
        str
    ):

        escaped = value.replace(
            "'",
            "''"
        )

        return f"'{escaped}'"

    raise ValueError(
        f"Valeur de filtre non prise en charge : "
        f"{value}"
    )


# ==================================================
# GÉNÉRER SQL
# ==================================================

def generate_sql(plan):

    validate_plan(
        plan
    )

    table = SCHEMA[
        "table"
    ]

    dimensions = plan.get(
        "dimensions",
        []
    )

    metrics = plan.get(
        "metrics",
        []
    )

    operation = plan.get(
        "operation"
    )

    filters = plan.get(
        "filters",
        []
    )

    order_by = plan.get(
        "order_by"
    )

    limit = plan.get(
        "limit"
    )

    select_parts = []

    # ==================================================
    # 1. DISTINCT
    # ==================================================

    if operation == "DISTINCT":

        distinct_columns = []

        for column in dimensions:

            if column not in distinct_columns:

                distinct_columns.append(
                    column
                )

        if not distinct_columns:

            raise ValueError(
                "DISTINCT nécessite au moins "
                "une colonne."
            )

        select_parts.append(
            "DISTINCT "
            + ", ".join(
                distinct_columns
            )
        )

    # ==================================================
    # 2. DIMENSIONS
    # ==================================================

    else:

        for column in dimensions:

            if column not in select_parts:

                select_parts.append(
                    column
                )

        # ==================================================
        # 3. MÉTRIQUES
        # ==================================================

        if operation == "COUNT":

            select_parts.append(
                "COUNT(*) AS count"
            )

        elif operation == "COUNT_DISTINCT":

            for metric in metrics:

                select_parts.append(
                    f"COUNT(DISTINCT {metric}) "
                    f"AS {metric}"
                )

        elif operation in {
            "AVG",
            "SUM",
            "MIN",
            "MAX"
        }:

            for metric in metrics:

                select_parts.append(
                    f"{operation}({metric}) "
                    f"AS {metric}"
                )

        else:

            for metric in metrics:

                if metric not in select_parts:

                    select_parts.append(
                        metric
                    )

    # ==================================================
    # 4. VÉRIFIER LE SELECT
    # ==================================================

    if not select_parts:

        raise ValueError(
            "Le plan ne contient aucune "
            "colonne à retourner."
        )

    # ==================================================
    # 5. SELECT
    # ==================================================

    sql = (
        "SELECT "
        + ", ".join(
            select_parts
        )
    )

    # ==================================================
    # 6. FROM
    # ==================================================

    sql += (
        f" FROM {table}"
    )

    # ==================================================
    # 7. WHERE
    # ==================================================

    if filters:

        conditions = []

        for filter_data in filters:

            column = filter_data[
                "column"
            ]

            filter_operation = filter_data[
                "operation"
            ]

            value = filter_data[
                "value"
            ]

            conditions.append(
                f"{column} "
                f"{filter_operation} "
                f"{sql_value(value)}"
            )

        sql += (
            " WHERE "
            + " AND ".join(
                conditions
            )
        )

    # ==================================================
    # 8. GROUP BY
    # ==================================================

    if (
        operation in {
            "AVG",
            "SUM",
            "MIN",
            "MAX",
            "COUNT",
            "COUNT_DISTINCT"
        }
        and dimensions
    ):

        sql += (
            " GROUP BY "
            + ", ".join(
                dimensions
            )
        )

    # ==================================================
    # 9. ORDER BY
    # ==================================================

    if order_by:

        direction = "DESC"

        if operation == "MIN":

            direction = "ASC"

        sql += (
            f" ORDER BY "
            f"{order_by} "
            f"{direction}"
        )

    # ==================================================
    # 10. LIMIT
    # ==================================================

    if limit is not None:

        sql += (
            f" LIMIT {limit}"
        )

    return sql