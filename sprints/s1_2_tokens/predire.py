"""S1.2 · Prédire.

Lisez ce code et les fonctions `compter` et `tokens_d_entree` de `faux_modele.py`
sans rien lancer. Quatre nombres vont s'afficher : écrivez-les dans votre journal.

Puis lancez :  uv run python sprints/s1_2_tokens/predire.py
"""

from faux_modele import tokens_d_entree

# Chaque texte fait 400 caractères.
QUESTION = "mot " * 100
REPONSE = "oui " * 100


def user(texte: str) -> dict:
    return {"role": "user", "content": texte}


def assistant(texte: str) -> dict:
    return {"role": "assistant", "content": texte}


# Une conversation de trois tours. À chaque appel, tout le passé repart.
appel_1 = [user(QUESTION)]
appel_2 = appel_1 + [assistant(REPONSE), user(QUESTION)]
appel_3 = appel_2 + [assistant(REPONSE), user(QUESTION)]

print(tokens_d_entree(appel_1))
print(tokens_d_entree(appel_2))
print(tokens_d_entree(appel_3))

# Ce que les trois appels font payer en entrée, en tout.
print(tokens_d_entree(appel_1) + tokens_d_entree(appel_2) + tokens_d_entree(appel_3))
