"""
Générateur de réponses pour SmartFarm - Query → Réponse.

Coordonne le flux complet :

Question + SQL
      ↓
SQL Tool
      ↓
Résultats
      ↓
Prompt
      ↓
LLM
      ↓
Réponse en français
"""

import re

from ai_bot.question_to_response.sql_tool import execute_query
from ai_bot.question_to_response.prompt import build_prompt
from ai_bot.question_to_response.llm import call_llm


def generate_response(
    question: str,
    sql: str
) -> str:
    """
    Exécute la requête et génère une réponse en français.
    """

    if not question or not question.strip():
        raise ValueError(
            "La question ne peut pas être vide."
        )

    if not sql or not sql.strip():
        raise ValueError(
            "La requête SQL ne peut pas être vide."
        )

    # ==================================================
    # EXÉCUTER SQL
    # ==================================================

    query_results = execute_query(
        sql
    )

    # ==================================================
    # CONSTRUIRE LE PROMPT
    # ==================================================

    prompt = build_prompt(
        question,
        sql,
        query_results
    )

    # ==================================================
    # APPELER LE LLM
    # ==================================================

    response = call_llm(
        prompt
    )

    # ==================================================
    # NETTOYER LA RÉPONSE
    # ==================================================

    response = re.sub(
        r'\x1b\[[0-9;]*[A-Za-z]',
        '',
        response
    )

    response = re.sub(
        r'\s+',
        ' ',
        response
    ).strip()

    return response
