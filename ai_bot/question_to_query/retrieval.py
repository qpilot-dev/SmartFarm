import json
from pathlib import Path

import numpy as np

from ai_bot.question_to_query.embeddings import create_embedding
from ai_bot.question_to_query.schema import SCHEMA


# ==================================================
# CACHE DES EMBEDDINGS
# ==================================================

_SCHEMA_EMBEDDINGS = None

PROJECT_ROOT = Path(__file__).resolve().parents[2]

EMBEDDINGS_CACHE_PATH = (
    PROJECT_ROOT
    / "data"
    / "schema_embeddings.json"
)


# ==================================================
# COSINE SIMILARITY
# ==================================================

def cosine_similarity(
    a: list[float],
    b: list[float]
) -> float:

    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )


# ==================================================
# BUILD / LOAD SCHEMA EMBEDDINGS
# ==================================================

def build_schema_embeddings():

    global _SCHEMA_EMBEDDINGS

    # --------------------------------------------------
    # 1. CACHE EN MÉMOIRE
    # --------------------------------------------------

    if _SCHEMA_EMBEDDINGS is not None:

        return _SCHEMA_EMBEDDINGS

    # --------------------------------------------------
    # 2. CACHE SUR DISQUE
    # --------------------------------------------------

    if EMBEDDINGS_CACHE_PATH.exists():

        with open(
            EMBEDDINGS_CACHE_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            _SCHEMA_EMBEDDINGS = json.load(file)

        return _SCHEMA_EMBEDDINGS

    # --------------------------------------------------
    # 3. GÉNÉRER LES EMBEDDINGS
    # --------------------------------------------------

    embeddings = {}

    for column, metadata in SCHEMA["columns"].items():

        concepts = metadata.get(
            "concepts",
            []
        )

        # Inclure également le nom de la colonne
        concepts = [
            column
        ] + concepts

        embeddings[column] = []

        for concept in concepts:

            text = (
                f"Colonne : {column}. "
                f"Concept : {concept}. "
                f"Description : {metadata['description']}"
            )

            embedding = create_embedding(
                text
            )

            embeddings[column].append({

                "concept": concept,

                "embedding": embedding

            })

    # --------------------------------------------------
    # 4. CRÉER LE RÉPERTOIRE S'IL N'EXISTE PAS
    # --------------------------------------------------

    EMBEDDINGS_CACHE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # --------------------------------------------------
    # 5. SAUVEGARDER SUR DISQUE
    # --------------------------------------------------

    with open(
        EMBEDDINGS_CACHE_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            embeddings,
            file
        )

    # --------------------------------------------------
    # 6. CACHE EN MÉMOIRE
    # --------------------------------------------------

    _SCHEMA_EMBEDDINGS = embeddings

    return _SCHEMA_EMBEDDINGS


# ==================================================
# RETRIEVAL
# ==================================================

def retrieve_candidates(
    question: str,
    schema_embeddings: dict,
    top_k: int = 5
):
    """
    Récupère les colonnes sémantiquement les plus pertinentes
    pour la question.
    """

    # --------------------------------------------------
    # 1. EMBEDDING DE LA QUESTION
    # --------------------------------------------------

    question_embedding = create_embedding(
        question
    )

    scores = []

    # --------------------------------------------------
    # 2. COMPARAISON AVEC LE SCHEMA
    # --------------------------------------------------

    for column, concepts in schema_embeddings.items():

        concept_scores = []

        for concept_data in concepts:

            score = cosine_similarity(
                question_embedding,
                concept_data["embedding"]
            )

            concept_scores.append({

                "concept": concept_data["concept"],

                "score": score

            })

        best_match = max(
            concept_scores,
            key=lambda x: x["score"]
        )

        scores.append({

            "column": column,

            "score": best_match["score"],

            "matched_concept": best_match["concept"],

            "description": SCHEMA[
                "columns"
            ][column]["description"]

        })

    return sorted(
        scores,
        key=lambda x: x["score"],
        reverse=True
    )[:top_k]