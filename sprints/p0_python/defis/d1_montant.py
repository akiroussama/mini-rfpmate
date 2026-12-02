"""Défi 1 · Écrire un montant en dinars (après le cycle 1). 8 minutes.

Les tests :  uv run pytest sprints/p0_python/defis/verifier_d1.py
"""


def montant(valeur) -> str:
    """Rend un montant lisible, en dinars tunisiens.

    montant(450_000)   -> "450 000 DT"
    montant(1234.5)    -> "1 234,500 DT"      (le dinar a trois décimales, les millimes)
    montant(0)         -> "0 DT"
    montant(None)      -> "non communiqué"
    montant(-5)        -> ValueError          (un budget n'est jamais négatif)
    montant(True)      -> TypeError           (un booléen n'est pas un montant)
    montant("450000")  -> TypeError           (un texte non plus)

    Le séparateur des milliers est une espace insécable fine : "\\u202f".
    """
    raise NotImplementedError
