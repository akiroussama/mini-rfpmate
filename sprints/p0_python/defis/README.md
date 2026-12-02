# Les défis de la séance P0

Un défi par cycle. Plus dur que l'exercice du cycle, exprès : les tests visent les endroits où un développeur Java ou JavaScript se trompe en Python, et où le code qui traite la réponse d'un modèle casse en production.

**Comment ça se joue.** Le formateur lance le défi juste après la notion, minuteur affiché. Pas d'IA, pas de corrigé : la documentation Python et `help()` sont permis. Quand le temps sonne, l'un de vous présente son écran, tests verts ou pas, et dit où il a bloqué. Celui qui n'a pas présenté au cycle d'avant présente à celui-ci.

Ils ne font pas partie de `uv run pytest` : chaque défi se lance par son chemin.

| Défi | Après | Minutes | Fichier à écrire | Tests | Le piège |
| --- | --- | --- | --- | --- | --- |
| 1 · Un montant en dinars | cycle 1 | 8 | `d1_montant.py` | `uv run pytest sprints/p0_python/defis/verifier_d1.py` | `0` n'est pas « absent », `True` est un `int`, les millimes |
| 2 · Ranger les avis | cycle 2 | 10 | `d2_collections.py` | `uv run pytest sprints/p0_python/defis/verifier_d2.py` | trier sans modifier la liste reçue, un tri sur deux critères |
| 3 · Des fonctions qui ne mentent pas | cycle 3 | 10 | `d3_fonctions.py` | `uv run pytest sprints/p0_python/defis/verifier_d3.py` | sa propre exception, `raise ... from`, un argument nommé obligatoire |
| 4 · Un avis en plusieurs lots | cycle 4 | 10 | `d4_pydantic.py` | `uv run pytest sprints/p0_python/defis/verifier_d4.py` | un montant écrit « 12 000,500 », une règle entre deux lots |
| 5 · Une petite API d'avis | cycle 5 | 12 | `d5_api.py` | `uv run pytest sprints/p0_python/defis/verifier_d5.py` | 201, 404, 409, et une référence qui contient des « / » |

Tous d'un coup : `uv run pytest sprints/p0_python/defis -o python_files="verifier_*.py"`

## Un indice par défi, si vous êtes bloqué plus de trois minutes

1. `isinstance(True, int)` vaut `True`. Et `f"{1234567:,}"` écrit déjà les milliers, à l'anglaise.
2. `sorted()` rend une nouvelle liste, `list.sort()` trie sur place. Une clé de tri peut être un tuple : `key=lambda a: (-a["budget"], a["reference"])`.
3. `super().__init__(message)` donne son message à l'exception. `enumerate(lignes, start=1)`. Une étoile seule dans la signature, `def f(a, *, b)`, oblige à nommer `b`.
4. `ConfigDict(extra="forbid", str_strip_whitespace=True)`, `Field(ge=1)`, `field_validator(..., mode="before")`, `model_validator(mode="after")`, `computed_field`.
5. `@app.post("/avis", status_code=201)`, `HTTPException(status_code=409, ...)`, et dans le chemin : `{reference:path}`.

Les corrigés sont dans `corrige/`, à ouvrir après la présentation. Chaque fichier se recopie tel quel à la place du vôtre.
