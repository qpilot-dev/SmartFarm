import json
import requests


MODEL = "qwen2.5:3b"

OLLAMA_URL = "http://localhost:11434/api/chat"


# ==================================================
# LLM
# ==================================================

def call_llm(prompt: str) -> str:

    if not prompt or not prompt.strip():
        raise ValueError(
            "The prompt cannot be empty."
        )

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "format": "json",
            "keep_alive": "2m"
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    content = result["message"]["content"].strip()

    if not content:
        raise RuntimeError(
            f"The model '{MODEL}' returned an empty response."
        )

    return content


# ==================================================
# PROMPT
# ==================================================

def build_prompt(
    question: str,
    candidates: list[dict]
) -> str:

    candidates_text = "\n".join(
        f"- {c['column']}: {c.get('description', '')}"
        for c in candidates
    )

    return f"""
You are a Query Planner.

Your task is to convert the user's natural-language question
into exactly one structured QueryPlan.

Do NOT generate SQL.

--------------------------------------------------
AVAILABLE COLUMNS
--------------------------------------------------

You may ONLY use these exact column names:

{candidates_text}

Never invent, translate, rename, normalize or modify a column name.

--------------------------------------------------
QUERY PLAN
--------------------------------------------------

Return exactly this JSON structure:

{{
    "dimensions": [],
    "metrics": [],
    "operation": null,
    "filters": [],
    "order_by": null,
    "limit": null
}}

Types:

dimensions: array of column names
metrics: array of column names
operation: one of
    AVG
    SUM
    MIN
    MAX
    COUNT
    DISTINCT
    COUNT_DISTINCT
    null

filters: array of:

{{
    "column": "exact column name",
    "operation": "=",
    "value": value
}}

Allowed filter operations:

=
!=
>
>=
<
<=

order_by: one exact column name or null

limit: integer or null

IMPORTANT:

"metrics" contains ONLY column names.

CORRECT:
"metrics": ["température"]

INCORRECT:
"metrics": [{{"column": "température", "operation": "AVG"}}]

--------------------------------------------------
PLANNING PROCEDURE
--------------------------------------------------

Before producing the JSON, internally perform these steps.

STEP 1 — IDENTIFY THE USER'S INTENT

Determine whether the user wants:

- an aggregate value
- an aggregate grouped by a dimension
- the highest or lowest entity
- the highest or lowest value
- a time at which an extreme occurred
- distinct values
- a count of distinct values
- records satisfying a condition

STEP 2 — IDENTIFY THE TARGET

Determine which available column represents the value
the user is asking about.

Use the column description when selecting the column.

STEP 3 — IDENTIFY THE DIMENSION

If the user asks "for each", "by", "per", or asks which
entity/category has the highest or lowest result,
identify the corresponding grouping column as a dimension.

Otherwise dimensions should normally be [].

STEP 4 — IDENTIFY THE OPERATION

Use:

average / mean              -> AVG
sum / total                 -> SUM
maximum / highest           -> MAX
minimum / lowest            -> MIN
count / how many            -> COUNT
unique values / which ...   -> DISTINCT
number of unique values     -> COUNT_DISTINCT

If no analytical operation is requested:

operation = null

STEP 5 — IDENTIFY FILTERS

Create a filter only when the user explicitly gives
a condition on the data.

Examples:

"temperature supérieure à 30"
-> temperature > 30

"humidité inférieure à 50"
-> humidité < 50

"secteur Norte"
-> secteur = "Norte"

The filter value must come directly from the question.

Never invent a filter value.

STEP 6 — IDENTIFY ORDERING AND LIMIT

If the user asks for the entity with the highest or
lowest result:

- include the entity as a dimension
- include the target numeric column as a metric
- use the requested aggregation
- order by the metric
- limit = 1

Highest -> descending order
Lowest -> ascending order

The QueryPlan does not contain a direction field.
Therefore order_by contains only the column name.

STEP 7 — BUILD THE FINAL PLAN

Construct the JSON using the results of the previous steps.

Every selected column MUST exist in AVAILABLE COLUMNS.

--------------------------------------------------
IMPORTANT SEMANTIC RULES
--------------------------------------------------

If an operation is applied to a numeric column,
that column belongs in metrics.

Example:

Question:
"Quelle est la température moyenne ?"

Plan:

{{
    "dimensions": [],
    "metrics": ["température"],
    "operation": "AVG",
    "filters": [],
    "order_by": null,
    "limit": null
}}

If an aggregation is requested for each entity:

Question:
"Quelle est l'humidité moyenne pour chaque secteur ?"

Plan:

{{
    "dimensions": ["secteur"],
    "metrics": ["humidité"],
    "operation": "AVG",
    "filters": [],
    "order_by": null,
    "limit": null
}}

If the user asks which entity has the highest average:

Question:
"Quel secteur présente le risque prédit moyen le plus élevé ?"

Plan:

{{
    "dimensions": ["secteur"],
    "metrics": ["risque_prédit"],
    "operation": "AVG",
    "filters": [],
    "order_by": "risque_prédit",
    "limit": 1
}}

If the user asks for records satisfying a condition:

Question:
"Quelles mesures ont une température supérieure à 30 degrés ?"

Plan:

{{
    "dimensions": [],
    "metrics": ["température"],
    "operation": null,
    "filters": [
        {{
            "column": "température",
            "operation": ">",
            "value": 30
        }}
    ],
    "order_by": null,
    "limit": null
}}

If the user asks which unique values exist:

Question:
"Quels secteurs apparaissent dans les données ?"

Plan:

{{
    "dimensions": ["secteur"],
    "metrics": [],
    "operation": "DISTINCT",
    "filters": [],
    "order_by": null,
    "limit": null
}}

If the user asks how many unique values exist:

Question:
"Combien de secteurs différents apparaissent dans les données ?"

Plan:

{{
    "dimensions": [],
    "metrics": ["secteur"],
    "operation": "COUNT_DISTINCT",
    "filters": [],
    "order_by": null,
    "limit": null
}}

If a binary indicator represents whether an event occurred,
and the user asks how many events occurred, use SUM on
that indicator rather than COUNT.

Example:

"Combien d'alertes de stress hydrique ont été enregistrées ?"

-> metrics = ["alerte_stress_hydrique"]
-> operation = "SUM"

--------------------------------------------------
FINAL VALIDATION
--------------------------------------------------

Before returning the answer, verify internally:

1. Every dimension is an exact available column name.
2. Every metric is an exact available column name.
3. Every filter column is an exact available column name.
4. Every metric is a STRING column name, never an object.
5. operation is valid or null.
6. order_by is an exact available column name or null.
7. limit is an integer or null.
8. Filter values come from the user question.
9. No SQL is generated.
10. The result contains exactly the six QueryPlan fields.

Return JSON only.

--------------------------------------------------
USER QUESTION
--------------------------------------------------

{question}

--------------------------------------------------
OUTPUT
--------------------------------------------------

Return exactly one QueryPlan object.
""".strip()


# ==================================================
# PARSE PLAN
# ==================================================

def parse_plan(
    response: str
) -> dict:

    start = response.find("{")
    end = response.rfind("}")

    if start == -1 or end == -1:

        raise ValueError(
            f"The model did not return valid JSON:\n{response}"
        )

    json_text = response[
        start:end + 1
    ]

    plan = json.loads(
        json_text
    )

    required_fields = [
        "dimensions",
        "metrics",
        "operation",
        "filters",
        "order_by",
        "limit"
    ]

    for field in required_fields:

        if field not in plan:

            plan[field] = (
                None
                if field in [
                    "operation",
                    "order_by",
                    "limit"
                ]
                else []
            )

    return plan


# ==================================================
# CREATE QUERY PLAN
# ==================================================

def create_query_plan(
    question: str,
    candidates: list[dict]
) -> dict:

    prompt = build_prompt(
        question,
        candidates
    )

    response = call_llm(
        prompt
    )

    plan = parse_plan(
        response
    )

    return plan