"""
Client LLM pour SmartFarm - Query → Réponse.

Ce module encapsule la communication avec le modèle de langage.
La logique de construction des prompts et de génération des réponses
appartient à d'autres modules.

Ollama est actuellement utilisé comme runtime local.
"""

import subprocess


MODEL = "qwen2.5:3b"


def call_llm(prompt: str) -> str:
    """
    Envoie un prompt au modèle de langage et retourne la réponse.

    Parameters
    ----------
    prompt:
        Prompt complet qui sera envoyé au modèle.

    Returns
    -------
    str
        Réponse générée par le modèle.

    Raises
    ------
    RuntimeError
        Si Ollama renvoie une erreur lors de l'exécution.
    """

    if not prompt or not prompt.strip():
        raise ValueError(
            "Le prompt ne peut pas être vide."
        )

    result = subprocess.run(
        ["ollama", "run", MODEL],
        input=prompt,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True
    )

    if result.returncode != 0:

        error_message = result.stderr.strip()

        if not error_message:
            error_message = (
                "Ollama s'est terminé avec un code d'erreur "
                f"{result.returncode}."
            )

        raise RuntimeError(
            f"Erreur lors de l'exécution du modèle '{MODEL}' : "
            f"{error_message}"
        )

    response = result.stdout.strip()

    if not response:
        raise RuntimeError(
            f"Le modèle '{MODEL}' n'a renvoyé aucune réponse."
        )

    return response