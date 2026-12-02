# Exercice 1 · indices

1. Commencez par `texte = texte.strip()`. Puis traitez les trois formes l'une après l'autre : la première qui reconnaît le texte gagne.
2. `date.fromisoformat("2027-03-15")` lit la forme ISO. Attention : selon la version de Python, elle accepte aussi d'autres écritures ISO ; vérifiez d'abord la forme avec `re.fullmatch(r"\d{4}-\d{2}-\d{2}", texte)`. `date(2027, 2, 31)` lève `ValueError` : laissez-la remonter.
3. Pour la forme en lettres : `re.fullmatch(r"(\d{1,2})(?:er)? ([a-zéû]+) (\d{4})", texte)`, puis le dictionnaire `MOIS` pour le mois. Tout ce qui n'a été reconnu par aucune des deux formes : `raise ValueError(...)`.
