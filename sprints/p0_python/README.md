# P0 · Python pour l'agentique, en 1 h 30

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

| Min | Bloc | Ce que vous faites |
| --- | --- | --- |
| 0-5 | Accroche | Vous voyez l'API finale tourner, et vous notez votre confiance en Python, de 1 à 5. |
| 5-13 | Pourquoi Python | Vous écoutez, et vous dites où vous garderiez Java ou JS dans votre pile. |
| 13-23 | Devine la sortie | Quatre pièges ci-dessous : vous prédisez, puis on exécute. |
| 23-38 | Exercice 1 · `dates.py` | Une fonction, des tests rouges, vous les passez au vert. |
| 38-51 | Exercice 2 · `modeles.py` | Une classe Pydantic. |
| 51-69 | Exercice 3 · `api.py` | Votre route FastAPI, et sa page `/docs`. |
| 69-74 | Exercice 4 · `outil.py` | Votre classe devient un outil. |
| 74-79 | Bilan | Votre confiance de 1 à 5, à nouveau, et trois lignes dans le journal. |
| 79-90 | Marge | Pour vos questions. Ce qui n'est pas fini se finit seul avant vendredi. |

## Devine la sortie

Pour chaque extrait, écrivez votre réponse **avant** de lancer `uv run python sprints/p0_python/devine.py N`. Un point par bonne réponse. Les quatre pièges surprennent souvent un développeur Java ou JavaScript, et chacun compte quand on traite la réponse d'un modèle.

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
```

## Les quatre exercices

Chaque exercice a ses tests. Commencez seul, ouvrez `indices/` si vous bloquez, et gardez `corrige/` pour la fin. Chaque fichier du corrigé est complet : en dernier recours, il se recopie tel quel à la place du vôtre.

| Exercice | Fichier à écrire | Tests |
| --- | --- | --- |
| 1 · Lire une date écrite de trois façons | `dates.py` | `uv run pytest sprints/p0_python/test_dates.py` |
| 2 · L'échéance en Pydantic | `modeles.py` | `uv run pytest sprints/p0_python/test_modeles.py` |
| 3 · Votre API | `api.py` | `uv run pytest sprints/p0_python/test_api.py` |
| 4 · La classe devient un outil | `outil.py` | `uv run pytest sprints/p0_python/test_outil.py` |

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
