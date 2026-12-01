"""D3 · L'exercice : la fiche d'un avis, validée à l'entrée.

Les tests :  uv run pytest sprints/d3_pydantic
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Avis(BaseModel):
    """La fiche minimale d'un avis d'appel d'offres.

    À compléter. Les tests disent ce qu'on attend :
    - reference : un texte non vide, sans espaces autour ;
    - date_limite : une date ;
    - garantie_usd : un entier strictement positif, facultatif ;
    - bailleur : un texte, facultatif ;
    - aucun autre champ n'est accepté.
    """


def lire_avis(brut: dict) -> Avis:
    """Rend un Avis validé. Laisse passer la ValidationError si `brut` est refusé."""
    raise NotImplementedError("À écrire")


def motifs(brut: dict) -> list[str]:
    """Rend [] si `brut` est valide. Sinon, une ligne par erreur : « champ : message »."""
    raise NotImplementedError("À écrire")
