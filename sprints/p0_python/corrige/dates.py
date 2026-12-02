"""Corrigé de l'exercice 1. Une version possible, pas la seule."""

import re
from datetime import date

MOIS = {
    "janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6,
    "juillet": 7, "août": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12,
}

_LETTRES = re.compile(r"(\d{1,2})(?:er)? ([a-zéû]+) (\d{4})")


def lire_date(texte: str) -> date:
    texte = texte.strip()
    if (m := _LETTRES.fullmatch(texte)) and m.group(2) in MOIS:
        return date(int(m.group(3)), MOIS[m.group(2)], int(m.group(1)))  # lève ValueError le 31 février
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", texte):
        return date.fromisoformat(texte)
    raise ValueError(f"date illisible : {texte!r}")
