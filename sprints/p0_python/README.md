# P0 · Python pour l'agentique, en 1 h 30

**Pour travailler seul, pas à pas : [`GUIDE.md`](GUIDE.md).**

**Séance en direct, jeudi 3 décembre · 90 min · une commande :** `uv run pytest sprints/p0_python`

Vous savez déjà programmer. Cette séance ne vous apprend pas à coder : elle traduit ce que vous savez en Python, et montre les quatre outils qui reviendront chaque semaine : `uv`, `pytest`, Pydantic et FastAPI. Après la séance, D1 et D2 se font seuls, avant vendredi.

**Le fil de la séance.** À la fin, chacun a **sa propre petite API** : elle reçoit le texte d'un avis d'appel d'offres et rend son échéance, validée. Puis la même classe devient un outil qu'un modèle peut appeler.

Avant de commencer, une fois : `uv sync` (la séance ajoute FastAPI au projet).

## Ce que vous saurez faire

- Dire pourquoi Python domine l'IA, et quand ne pas le choisir.
- Lire et écrire du Python idiomatique quand on vient de Java ou de JavaScript.
- Faire passer au vert un test qui échoue, avec `uv run pytest`.
- Décrire une donnée avec Pydantic, et lire une erreur de validation.
- Exposer une fonction en API avec FastAPI, et la tester.
- Transformer une classe Pydantic en schéma d'outil pour un modèle.

## Le déroulé

Avant le call, seuls : le test de 18 questions (30 min, « je ne sais pas » est une réponse acceptée). Il ne contient aucune ligne de Python.

La séance alterne : une notion en slides, un exercice, puis on présente. Un cycle sur deux, le formateur code en direct et vous l'interrompez ; le suivant, c'est à vous, minuté, et l'un de vous présente son code à l'écran, même inachevé.

| Min | Bloc | Qui code | Fichier |
| --- | --- | --- | --- |
| 0-12 | Pourquoi Python, pourquoi maintenant | personne : on écoute et on discute | |
| 12-22 | Cycle 1 · types, None, f-strings | le formateur | `bases.py` : `resume()` |
| 22-36 | Cycle 2 · listes, dictionnaires, boucles | vous, 8 min, puis une présentation | `bases.py` : `ouverts()`, `par_type()`, `budget_total()` |
| 36-46 | Cycle 3 · fonctions et erreurs | le formateur, vous tapez avec lui | `dates.py` |
| 46-60 | Cycle 4 · classes et Pydantic | vous, 9 min, puis une présentation | `modeles.py` |
| 60-75 | Cycle 5 · FastAPI | le formateur écrit la route, vous la testez dans `/docs` | `api.py` |
| 75-82 | Le pont, le bilan | votre confiance de 1 à 5, à nouveau, et trois lignes dans le journal | `outil.py` se finit seul |
| 82-90 | Marge | vos questions | |

Les huit pièges de « Devine la sortie » arrivent pendant les cycles, chacun avec sa notion. Après chaque cycle, un défi plus dur vous attend, minuté, sans IA : voir [`defis/`](defis/README.md).

## Devine la sortie

Pour chaque extrait, écrivez votre réponse **avant** de lancer `uv run python sprints/p0_python/devine.py N`. Un point par bonne réponse. Ces pièges surprennent souvent un développeur Java ou JavaScript, et chacun compte quand on traite la réponse d'un modèle.

```python
# 1 · une annotation de type
def jours(n: int) -> int:
    return n * 2

print(jours("15"))

# 2 · une valeur par défaut
def ajouter(message: str, historique: list[str] = []) -> list[str]:
    historique.append(message)
    return historique

ajouter("avis AOI-03")
print(ajouter("avis AON-12"))

# 3 · zéro ou absent ?
garantie = 0
print("renseignée" if garantie else "absente")
print("renseignée" if garantie is not None else "absente")

# 4 · une clé qui manque
reponse = {"choices": [], "model": "faux-modele-1"}
print(reponse.get("usage", "absent"))
print(reponse["usage"])

# 5 · diviser
print(7 / 2, 7 // 2, -7 // 2)

# 6 · une deuxième variable
a = ["AOI-03", "AON-12"]
b = a
b.append("AOI-04")
print(a)
print(a is b, a == ["AOI-03", "AON-12", "AOI-04"])

# 7 · trois fonctions
fonctions = [lambda: i for i in range(3)]
print([f() for f in fonctions])

# 8 · des nombres à virgule
print(0.1 + 0.2 == 0.3)
print(round(2.5), round(3.5))
```

## Les exercices

Chaque exercice a ses tests. Commencez seul, ouvrez `indices/` si vous bloquez, et gardez `corrige/` pour la fin. Chaque fichier du corrigé est complet : en dernier recours, il se recopie tel quel à la place du vôtre.

| Exercice | Fichier à écrire | Tests |
| --- | --- | --- |
| 0 · Les bases (cycles 1 et 2) | `bases.py` | `uv run pytest sprints/p0_python/test_bases.py` |
| 1 · Lire une date écrite de deux façons | `dates.py` | `uv run pytest sprints/p0_python/test_dates.py` |
| 2 · L'échéance en Pydantic | `modeles.py` | `uv run pytest sprints/p0_python/test_modeles.py` |
| 3 · Votre API | `api.py` | `uv run pytest sprints/p0_python/test_api.py` |
| 4 · La classe devient un outil | `outil.py` | `uv run pytest sprints/p0_python/test_outil.py` |
| Défis 1 à 5, un par cycle | `defis/d1_montant.py` … `defis/d5_api.py` | voir [`defis/README.md`](defis/README.md) |

Pour voir votre API dans le navigateur :

```
uv run uvicorn sprints.p0_python.api:app --reload
```

puis ouvrez http://127.0.0.1:8000/docs, cliquez sur `POST /echeance`, « Try it out ». Chacun envoie un avis différent, et vous comparez vos réponses :

- l'un colle l'extrait de `donnees/onfe-extrait.txt` ;
- l'autre colle : `Avis d'appel d'offres national N° ORHA/AON/2027-05 (fictif). Date limite : le 1er mars 2027 à 10 heures.`

Essayez aussi un corps vide `{}`, puis un texte sans date : deux refus 422, pour deux raisons différentes. Le premier vient de FastAPI, qui valide l'entrée tout seul. Le second vient de votre code : une sortie invalide du modèle ne devient pas une erreur toute seule.

`faux.py` est fourni : il joue le rôle du modèle avec trois expressions régulières. Il rend du texte brut, comme un vrai modèle, et c'est votre code qui le valide.

## Après la séance

Écrivez trois lignes dans votre journal : ce que vous savez faire maintenant, ce qui reste flou, et ce que vous voulez revoir. Avant vendredi : finissez les exercices commencés, puis faites D1 et D2 seuls (une partie de leur contenu, uv et pytest, a été vue en séance). Vendredi, D3 et D4 en direct : D3 reprend Pydantic sur l'avis complet, D4 fait parler un modèle.
