# Les sprints

Un sprint dure quarante minutes et vise une seule notion. Il se lance en une commande et ne dépend d'aucun autre.

## Les six étapes

| Étape | Durée | Ce que vous faites |
| --- | --- | --- |
| 1. Essayer d'abord | 4 min | Une question que vous ne savez pas encore résoudre. Vous tentez, sans aide. |
| 2. Petit cours | 5 min | La notion et un exemple résolu pas à pas. |
| 3. Prédire | 5 min | Vous lisez un code, vous écrivez ce qu'il va afficher, puis vous le lancez. |
| 4. Coder | 20 min | Un exercice court, avec ses tests. Dix minutes seul, puis trois indices, puis le corrigé. |
| 5. Expliquer | 4 min | Trois lignes dans votre journal : ce que j'ai compris, ce qui reste flou. |
| 6. Vérifier | 2 min | Une commande lance les tests. Tout est vert. |

Se tromper à l'étape 1 est prévu : on retient mieux une réponse qu'on a d'abord cherchée.

## Ce qu'il y a dans un dossier de sprint

| Fichier | Rôle |
| --- | --- |
| `README.md` | La page du sprint : suivez-la de haut en bas |
| `predire.py` | Le code de l'étape 3 |
| Un fichier d'exercice, par exemple `poste.py` | Le fichier à écrire à l'étape 4. En D2, vous écrivez aussi un test, dans `test_echeance.py`. |
| `test_*.py` | Les tests de l'exercice. Un test qui échoue dit ce qui manque et où regarder. |
| `faux_modele.py`, quand le sprint appelle un modèle | Fourni : un faux modèle, pour que les tests passent sans réseau et sans clé. En S1.5, c'est vous qui l'écrivez. |
| `essayer.py`, à partir de la semaine 1 | Fourni : le même exercice, joué avec un vrai modèle. Il affiche d'abord quel modèle répond. |
| `indices/1.md`, `2.md`, `3.md` | Trois indices, du plus léger au plus direct. Ouvrez-les un par un. |
| `corrige/` | Le corrigé. À ouvrir en dernier, puis à refermer avant de réécrire vous-même. |

## Les sprints, semaine par semaine

| Semaine | Sprints |
| --- | --- |
| Démarrage | [D1](d1_poste/README.md) · [D2](d2_test/README.md) · [D3](d3_pydantic/README.md) · [D4](d4_appel/README.md) |
| S1 · Parler à un modèle | [S1.1](s1_1_messages/README.md) · [S1.2](s1_2_tokens/README.md) · [S1.3](s1_3_schema/README.md) · [S1.4](s1_4_consigne/README.md) · [S1.5](s1_5_faux_modele/README.md) |

## Trois habitudes

- **Notez votre temps réel** à la fin de chaque sprint, dans votre journal. Il sert au bilan du vendredi et à régler la charge de la semaine suivante.
- **Un indice n'est pas un échec.** Rester bloqué trente minutes en est un.
- **Rouge au départ, c'est normal.** Les tests d'un sprint échouent tous tant que l'exercice n'est pas écrit.
