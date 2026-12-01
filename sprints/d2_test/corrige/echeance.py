"""D2 · Le corrigé de `echeance.py`. À ouvrir après dix minutes seul et les trois indices."""

from datetime import date


def jours_restants(date_limite: date, aujourd_hui: date) -> int:
    """Le nombre de jours d'ici la date limite. Négatif si elle est passée."""
    # Soustraire deux dates donne une durée, qui compte ses jours.
    return (date_limite - aujourd_hui).days


def delai_suffisant(date_limite: date, aujourd_hui: date, minimum: int = 15) -> bool:
    """Vrai s'il reste au moins `minimum` jours pour répondre."""
    # « Au moins » inclut la borne : >= et non >.
    return jours_restants(date_limite, aujourd_hui) >= minimum
