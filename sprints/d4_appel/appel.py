"""D4 · L'exercice : un appel à un modèle, écrit à la main.

Les tests :      uv run pytest sprints/d4_appel
L'appel réel :   uv run --env-file .env python sprints/d4_appel/parler.py
"""

import httpx


def construire_requete(question: str, modele: str) -> dict:
    """Le corps de la demande : le nom du modèle, et un seul message de rôle « user »."""
    raise NotImplementedError("À écrire")


def lire_reponse(corps: dict) -> str:
    """Le texte de la réponse. Lève ValueError si le modèle n'a rien rendu."""
    raise NotImplementedError("À écrire")


def demander(question: str, client: httpx.Client, *, url: str, modele: str, cle: str) -> str:
    """Envoie `question` au modèle et rend le texte de sa réponse.

    `url` est l'adresse de base du fournisseur, par exemple https://api.openai.com/v1.
    Une réponse en erreur (401, 429, 500...) lève httpx.HTTPStatusError.
    """
    raise NotImplementedError("À écrire")
