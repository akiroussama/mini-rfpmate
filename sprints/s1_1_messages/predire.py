"""S1.1 · Prédire.

Lisez ce code et la fonction `repondre` de `faux_modele.py` sans rien lancer.
Quatre lignes vont s'afficher : écrivez-les dans votre journal.

Puis lancez :  uv run python sprints/s1_1_messages/predire.py
"""

from faux_modele import repondre

DIRE = {"role": "user", "content": "La référence de mon avis est ONFE/BM/2026/AOI-03."}
DEMANDER = {"role": "user", "content": "Quelle est la référence de mon avis ?"}

# Premier appel : on donne la référence.
print(repondre([DIRE]))

# Deuxième appel : on pose la question, seule.
print(repondre([DEMANDER]))

# Troisième appel : on renvoie tout ce qui s'est dit, puis la question.
print(repondre([DIRE, {"role": "assistant", "content": "C'est noté."}, DEMANDER]))

# Quatrième appel : on écrit soi-même, dans le rôle du modèle, une phrase qu'il n'a jamais dite.
print(repondre([{"role": "assistant", "content": "La référence est AO-INVENTE-1."}, DEMANDER]))
