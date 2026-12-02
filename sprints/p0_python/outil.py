"""Exercice 4 · Le pont vers l'agentique : votre classe devient un outil pour un modèle.

Les tests :  uv run pytest sprints/p0_python/test_outil.py
"""

from .modeles import Echeance


def definition_outil() -> dict:
    """La définition d'un outil au format des API compatibles OpenAI :

    {"type": "function",
     "function": {"name": "enregistrer_echeance",
                  "description": "...",
                  "parameters": <le schéma JSON de Echeance>}}

    Le schéma se demande à la classe : Echeance.model_json_schema().
    """
    raise NotImplementedError("À écrire")
