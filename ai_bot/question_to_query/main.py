from ai_bot.question_to_query.retrieval import (
    build_schema_embeddings,
    retrieve_candidates
)

from ai_bot.question_to_query.query_planner import create_query_plan
from ai_bot.question_to_query.sql_generator import generate_sql
from ai_bot.training_data_query_planner import save_query_plan


def run_pipeline(question: str):

    # --------------------------------------------------
    # 1. RETRIEVAL
    # --------------------------------------------------

    schema_embeddings = build_schema_embeddings()

    candidates = retrieve_candidates(
        question,
        schema_embeddings,
        top_k=5
    )

    # --------------------------------------------------
    # 2. QUERY PLANNER
    # --------------------------------------------------

    plan = create_query_plan(
        question,
        candidates
    )

    save_query_plan(
        question,
        plan
    )

    # --------------------------------------------------
    # 3. SQL GENERATION
    # --------------------------------------------------

    sql = generate_sql(
        plan
    )

    return {
        "question": question,
        "candidates": candidates,
        "plan": plan,
        "sql": sql
    }
