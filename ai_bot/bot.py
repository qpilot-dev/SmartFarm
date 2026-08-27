"""
Principal AI Bot de SmartFarm.

Flux :

Question de l'utilisateur
        ↓
Question → Query - Natural Language → SQL
        ↓
SQL
        ↓
Query → Réponse - SQL → Natural Language
        ↓
Réponse finale
"""

from ai_bot.question_to_query.main import run_pipeline as run_problem1
from ai_bot.question_to_response.response_generator import generate_response
from ai_bot.training_data import save_interaction

from security.logger import log_interaction
from security.rules import detect_question_anomaly


def handle_question(question: str) -> str:

    if not question or not question.strip():
        raise ValueError(
            "La question ne peut pas être vide."
        )

    # ==========================================
    # MODULE C — SÉCURITÉ
    # ==========================================

    anomaly = detect_question_anomaly(
        question
    )

    if anomaly:

        log_interaction(
            question,
            ""
        )

        raise ValueError(
            f"Requête bloquée : {anomaly}"
        )

    # ==========================================
    # QUESTION → SQL
    # ==========================================

    problem1_result = run_problem1(
        question
    )

    sql = problem1_result["sql"]

    # ==========================================
    # LOG SÉCURITÉ
    # ==========================================

    log_interaction(
        question,
        sql
    )

    # ==========================================
    # SQL → NATURAL LANGUAGE
    # ==========================================

    response = generate_response(
        question,
        sql
    )

    # ==========================================
    # ENREGISTRER L'INTERACTION
    # ==========================================

    save_interaction(
        question,
        sql,
        response
    )

    return response.strip()