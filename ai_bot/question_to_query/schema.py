SCHEMA = {
    "table": "clean_data",
    "description": (
        "Données de capteurs agricoles et prédictions "
        "du risque de stress hydrique."
    ),
    "columns": {
        "timestamp": {
            "type": "datetime",
            "description": "Date et heure de la mesure.",
            "concepts": [
                "date",
                "heure",
                "moment",
                "date et heure"
            ]
        },

        "secteur": {
            "type": "string",
            "description": (
                "Secteur ou zone agricole où la mesure "
                "a été effectuée."
            ),
            "concepts": [
                "secteur",
                "zone",
                "aire",
                "parcelle",
                "emplacement"
            ]
        },

        "température": {
            "type": "float",
            "description": (
                "Température enregistrée en degrés Celsius."
            ),
            "concepts": [
                "température",
                "chaleur",
                "degrés",
                "climat"
            ]
        },

        "humidité": {
            "type": "float",
            "description": (
                "Humidité ambiante enregistrée en pourcentage."
            ),
            "concepts": [
                "humidité",
                "humidité ambiante",
                "humidité de l'air"
            ]
        },

        "humidité_sol": {
            "type": "float",
            "description": (
                "Humidité du sol enregistrée en pourcentage."
            ),
            "concepts": [
                "humidité du sol",
                "humidité de la terre",
                "eau du sol",
                "sol"
            ]
        },

        "alerte_stress_hydrique": {
            "type": "integer",
            "description": (
                "Indicateur binaire de stress hydrique. "
                "1 signifie qu'une alerte est présente et "
                "0 signifie qu'il n'y en a pas."
            ),
            "concepts": [
                "alerte",
                "stress hydrique",
                "problème d'eau",
                "sécheresse"
            ]
        },

        "risque_prédit": {
            "type": "float",
            "description": (
                "Probabilité estimée par le modèle ML "
                "qu'un stress hydrique soit présent."
            ),
            "concepts": [
                "risque",
                "probabilité",
                "risque hydrique",
                "stress hydrique",
                "danger",
                "risque prédit"
            ]
        }
    }
}
