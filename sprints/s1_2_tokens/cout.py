"""S1.2 · L'exercice : compter ce qu'un appel consomme, et ce qu'il coûte.

Les tests :   uv run pytest sprints/s1_2_tokens
"""

# Une règle de pouce, pour estimer avant l'appel. Le compte juste est dans `usage`, après l'appel.
CARACTERES_PAR_TOKEN = 4


def estimer_tokens(texte: str) -> int:
    """Une estimation avant l'appel : un token pour quatre caractères, arrondi au-dessus."""
    raise NotImplementedError("À écrire")


def cout_appel(usage: dict, prix_entree: float, prix_sortie: float) -> float:
    """Le coût d'un appel.

    `usage` est le champ du même nom dans la réponse du fournisseur : il compte
    `prompt_tokens` en entrée et `completion_tokens` en sortie.
    Les deux prix sont donnés par million de tokens.
    """
    raise NotImplementedError("À écrire")


def tokens_factures(consigne: int, tours: list[tuple[int, int]]) -> tuple[int, int]:
    """Ce qu'une conversation fait facturer en tout : (tokens d'entrée, tokens de sortie).

    `consigne` est la taille de la consigne, en tokens. `tours` donne, pour chaque
    tour, la taille de la question et celle de la réponse.
    Chaque appel renvoie la consigne, tous les tours passés, puis la question du jour.
    """
    raise NotImplementedError("À écrire")


def tient_dans_la_fenetre(tokens_entree: int, reserve_sortie: int, fenetre: int) -> bool:
    """Vrai si l'entrée, plus la place gardée pour la réponse, tient dans la fenêtre de contexte."""
    raise NotImplementedError("À écrire")
