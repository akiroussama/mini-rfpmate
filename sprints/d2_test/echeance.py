"""D2 · L'exercice : deux fonctions sur la date limite d'un avis.

Les tests :  uv run pytest sprints/d2_test
"""

from datetime import date


def jours_restants(date_limite: date, aujourd_hui: date) -> int:
    """Le nombre de jours d'ici la date limite. Négatif si elle est passée."""
    raise NotImplementedError("À écrire")


def delai_suffisant(date_limite: date, aujourd_hui: date, minimum: int = 15) -> bool:
    """Vrai s'il reste au moins `minimum` jours pour répondre."""
    # Cette fonction est déjà écrite et ses deux tests passent.
    # Elle contient pourtant un bogue : à vous d'écrire le test qui le montre.
    return jours_restants(date_limite, aujourd_hui) > minimum
