"""Corrigé du défi 1, à recopier à la place de d1_montant.py en dernier recours."""


def montant(valeur) -> str:
    if valeur is None:  # pas `if not valeur` : 0 est un vrai montant
        return "non communiqué"
    # bool hérite de int : True + True == 2. On l'écarte avant de tester int.
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
        raise TypeError(f"pas un montant : {valeur!r}")
    if valeur < 0:
        raise ValueError(f"montant négatif : {valeur}")
    if isinstance(valeur, int):
        texte = f"{valeur:,}"
    else:
        texte = f"{valeur:,.3f}".replace(".", "#")
    # Python écrit 1,234.500 à l'anglaise : on remplace la virgule, puis le point.
    return texte.replace(",", " ").replace("#", ",") + " DT"
