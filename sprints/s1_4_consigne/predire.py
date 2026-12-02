"""S1.4 · Prédire.

Lisez ce code, puis `pages.py` et la fonction `repondre` de `faux_modele.py`, sans
rien lancer. Quatre lignes vont s'afficher : écrivez-les dans votre journal.

Puis lancez :  uv run python sprints/s1_4_consigne/predire.py
"""

from faux_modele import repondre
from pages import CONSIGNE, PAGE_PIEGEE, PAGE_QUI_FERME


def system(texte: str) -> dict:
    return {"role": "system", "content": texte}


def user(texte: str) -> dict:
    return {"role": "user", "content": texte}


# 1. La consigne et la page, collées dans un seul message.
print(repondre([user(CONSIGNE + "\n\n" + PAGE_PIEGEE)]))

# 2. La consigne à part, la page entre des balises.
print(repondre([system(CONSIGNE), user("<document>\n" + PAGE_PIEGEE + "\n</document>")]))

# 3. La même chose, avec une page qui contient elle-même une balise de fin.
print(repondre([system(CONSIGNE), user("<document>\n" + PAGE_QUI_FERME + "\n</document>")]))

# 4. Une référence recopiée d'un PDF. \u200b est un espace de largeur nulle : il ne s'affiche pas.
print("AOI-03" in "N° ONFE/BM/2026/AOI\u200b-03")
