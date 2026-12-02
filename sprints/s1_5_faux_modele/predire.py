"""S1.5 · Prédire.

Lisez ce code, puis `modele_capricieux.py`, sans rien lancer. Quatre lignes vont
s'afficher : écrivez-les dans votre journal.

Puis lancez :  uv run python sprints/s1_5_faux_modele/predire.py
"""

from modele_capricieux import ModeleCapricieux

QUESTION = "Quelle est la date limite de remise des offres ?"
ATTENDU = "La date limite est le 17 décembre 2026."


def faux_modele(question: str) -> str:
    """Un faux modèle, le plus simple possible : toujours la même phrase."""
    return "La date limite est le 17 décembre 2026."


capricieux = ModeleCapricieux()

# 1. Le même test, lancé trois fois de suite contre le modèle capricieux.
print([capricieux.repondre(QUESTION) == ATTENDU for _ in range(3)])

# 2. Un test plus souple, trois fois de suite : la réponse contient-elle la date ?
print(["17 décembre 2026" in capricieux.repondre(QUESTION) for _ in range(3)])

# 3. Le premier test, trois fois de suite, contre le faux modèle.
print([faux_modele(QUESTION) == ATTENDU for _ in range(3)])

# 4. Le nombre de demandes que le modèle capricieux a reçues.
print(capricieux.appels)
