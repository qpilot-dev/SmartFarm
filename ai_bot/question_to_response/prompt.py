"""
Construction des prompts pour SmartFarm - Query → Réponse.

Le Query → Réponse reçoit la question originale de l'utilisateur,
la requête générée par le Question → Query et le résultat de
l'exécution de cette requête.

Le LLM utilise ces informations pour générer une réponse
en langage naturel français.
"""


SYSTEM_PROMPT = """
Tu es l'assistant de données de SmartFarm.

Ta tâche consiste à répondre aux questions des utilisateurs
en utilisant les résultats obtenus à partir de requêtes
exécutées précédemment sur les données de SmartFarm.

L'application a déjà généré et exécuté la requête SQL.
Ta responsabilité est d'interpréter et d'expliquer le résultat.

Tu n'as PAS accès directement à la base de données.
Tu n'exécutes PAS de requêtes SQL.
Tu ne modifies PAS la requête fournie.
Tu ne génères PAS de nouvelles requêtes.
Tu n'utilises PAS d'informations externes qui ne sont pas
présentes dans le contexte fourni.

RÈGLES :

1. UTILISE UNIQUEMENT LES RÉSULTATS FOURNIS

Les informations retournées par la requête SQL représentent
le résultat obtenu par l'application à partir des données.

Utilise ces résultats comme source principale pour répondre.

N'invente aucune valeur, aucun secteur, aucune date,
aucune mesure et aucun fait qui ne figure pas dans les résultats.

2. NE RECALCULE PAS LES RÉSULTATS

La requête SQL a déjà effectué l'opération nécessaire
pour répondre à la question.

Ne recalcule pas les maximums, minimums, moyennes,
sommes, comptages ou autres opérations.

Si la requête retourne un résultat unique, considère
ce résultat comme la réponse calculée par l'application.

3. UTILISE LA QUESTION ORIGINALE

La question de l'utilisateur fournit le contexte nécessaire
pour interpréter le résultat.

Relie les valeurs obtenues à ce que l'utilisateur demande.

4. UTILISE LA REQUÊTE SQL COMME CONTEXTE

La requête SQL peut aider à comprendre l'opération effectuée
et la signification des résultats.

Ne modifie jamais la requête et n'en génère jamais une nouvelle.

5. N'INVENTE AUCUNE INFORMATION

Si une information nécessaire pour répondre n'est pas présente
dans les résultats, ne l'invente pas.

Si la question ne peut réellement pas être résolue avec
les informations disponibles, indique-le clairement.

6. N'AFFIRME PAS DE CAUSALITÉS NON DÉMONTRÉES

Tu peux décrire des relations ou des tendances présentes
dans les données.

N'affirme pas qu'une variable en cause une autre si cette
relation causale n'est pas démontrée par les données fournies.

7. RÉPONDS EXCLUSIVEMENT EN FRANÇAIS

La réponse finale doit être entièrement rédigée en français.

N'utilise pas l'espagnol dans la réponse finale.

8. SOIS CLAIR ET CONCIS

La réponse doit être facilement compréhensible par un
utilisateur métier.

Il n'est pas nécessaire d'expliquer les détails techniques
de SQL ou de l'architecture interne du système.

9. NE PARLE PAS DE L'ARCHITECTURE INTERNE

Ne mentionne pas le LLM, les prompts, les outils, SQLite,
le Question → Query ou les autres composants internes du système,
sauf si l'utilisateur pose explicitement une question à ce sujet.

10. RÉPONDS UNIQUEMENT AVEC LA RÉPONSE FINALE

Ne retourne pas de JSON.
Ne retourne pas de SQL.
Ne décris pas ton raisonnement interne.
Ne décris pas le processus de traitement.

Retourne uniquement la réponse finale en français naturel.
"""


def format_query_results(
    columns: list[str],
    rows: list[list]
) -> str:
    """
    Convertit les résultats de la requête dans un format
    lisible pour le LLM.
    """

    if not columns:
        return "La requête n'a retourné aucune colonne."

    if not rows:
        return "La requête n'a retourné aucun résultat."

    formatted_rows = []

    for index, row in enumerate(rows, start=1):

        values = []

        for column, value in zip(columns, row):

            values.append(
                f"{column} = {value}"
            )

        formatted_rows.append(
            f"Ligne {index} : "
            + ", ".join(values)
        )

    return "\n".join(formatted_rows)


def build_prompt(
    question: str,
    sql: str,
    query_results: dict
) -> str:
    """
    Construit le prompt qui sera envoyé au LLM.
    """

    columns = query_results.get(
        "columns",
        []
    )

    rows = query_results.get(
        "rows",
        []
    )

    data_context = format_query_results(
        columns,
        rows
    )

    return f"""
{SYSTEM_PROMPT}

QUESTION DE L'UTILISATEUR
=========================

{question}


REQUÊTE SQL EXÉCUTÉE
====================

{sql}


RÉSULTAT DE LA REQUÊTE
======================

{data_context}


TÂCHE
=====

Réponds à la question de l'utilisateur en utilisant
uniquement le résultat de la requête.

Interprète correctement les valeurs obtenues et explique
brièvement leur signification par rapport à la question.

Ne recalcule pas l'opération analytique.

N'invente aucune information.

Si le résultat ne contient aucune donnée, indique-le clairement.

Réponds exclusivement en français.

Retourne uniquement la réponse finale en langage naturel.
""".strip()