"""Exercice 1 · Lire une date écrite de deux façons.

Les tests :  uv run pytest sprints/p0_python/test_dates.py
"""

from datetime import date

MOIS = {
    "janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6,
    "juillet": 7, "août": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12,
}


def lire_date(texte: str) -> date:
    """Rend la date écrite dans `texte`, sous l'une de ces deux formes :

    - « 2027-03-15 » (ISO, le contrat de tout le projet) ;
    - « 17 décembre 2026 », ou « 1er mars 2027 » (comme l'écrit un avis).

    Les espaces autour sont ignorés. Toute autre forme lève ValueError, y compris
    « 15/03/2027 » : sans contexte, 03/04 peut être le 3 avril ou le 4 mars, alors
    on refuse plutôt que deviner. Une date impossible, comme le 31 février, aussi.
    """
    raise NotImplementedError("À écrire")
