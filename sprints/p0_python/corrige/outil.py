"""Corrigé de l'exercice 4."""

from .modeles import Echeance


def definition_outil() -> dict:
    return {
        "type": "function",
        "function": {
            "name": "enregistrer_echeance",
            "description": "Enregistre l'échéance relevée dans un avis d'appel d'offres.",
            "parameters": Echeance.model_json_schema(),
        },
    }
