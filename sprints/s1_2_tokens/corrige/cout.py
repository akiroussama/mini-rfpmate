"""S1.2 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

import math

# Une règle de pouce, pour estimer avant l'appel. Le compte juste est dans `usage`, après l'appel.
CARACTERES_PAR_TOKEN = 4


def estimer_tokens(texte: str) -> int:
    """Une estimation avant l'appel : un token pour quatre caractères, arrondi au-dessus."""
    return math.ceil(len(texte) / CARACTERES_PAR_TOKEN)


def cout_appel(usage: dict, prix_entree: float, prix_sortie: float) -> float:
    """Le coût d'un appel.

    `usage` est le champ du même nom dans la réponse du fournisseur : il compte
    `prompt_tokens` en entrée et `completion_tokens` en sortie.
    Les deux prix sont donnés par million de tokens.
    """
    entree = usage["prompt_tokens"] * prix_entree / 1_000_000
    sortie = usage["completion_tokens"] * prix_sortie / 1_000_000
    return entree + sortie


def tokens_factures(consigne: int, tours: list[tuple[int, int]]) -> tuple[int, int]:
    """Ce qu'une conversation fait facturer en tout : (tokens d'entrée, tokens de sortie).

    `consigne` est la taille de la consigne, en tokens. `tours` donne, pour chaque
    tour, la taille de la question et celle de la réponse.
    Chaque appel renvoie la consigne, tous les tours passés, puis la question du jour.
    """
    entree = sortie = 0
    passe = 0  # ce que la conversation contient déjà : les questions et les réponses des tours finis
    for question, reponse in tours:
        entree += consigne + passe + question
        sortie += reponse
        passe += question + reponse
    return entree, sortie


def tient_dans_la_fenetre(tokens_entree: int, reserve_sortie: int, fenetre: int) -> bool:
    """Vrai si l'entrée, plus la place gardée pour la réponse, tient dans la fenêtre de contexte."""
    return tokens_entree + reserve_sortie <= fenetre
