# Indice · les bases

- **resume** : testez `jours is None` en premier. `if not jours` serait vrai aussi pour 0, et 0 veut dire « aujourd'hui ».
- **Une f-string** : `f"{reference} : clôture dans {jours} jours"`. Comme `String.format`, en plus court.
- **ouverts** : une compréhension de liste, `[a["reference"] for a in avis if ...]`. C'est `stream().filter().map().toList()` en une ligne.
- **par_type** : partez d'un dictionnaire vide `{}`, et pour chaque avis, `compte.get(cle, 0) + 1`.
- **budget_total** : `sum(...)` sur une expression, avec `a.get("budget", 0)` pour l'avis qui n'a pas de budget.
