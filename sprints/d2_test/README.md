# D2 · Lire un test qui échoue

**40 min · une notion · une commande :** `uv run pytest sprints/d2_test`

Dans ce parcours, tout se prouve par des tests : vos sprints, vos missions, et chaque validation en 1 to 1, où vous recevez un test jamais vu qui échoue. La notion de ce sprint : un test est une **exigence qui s'exécute**, et il ne vaut que s'il peut échouer.

## Ce que vous saurez faire

- Lancer des tests et lire leur rapport : quel test, quelle ligne, quelle valeur attendue, quelle valeur obtenue.
- Corriger un code à partir du seul rapport.
- Écrire un test sur le cas limite d'une règle, et vérifier qu'il attrape un vrai bogue.

## 1. Essayer d'abord · 4 min

Voici une règle :

> Un avis d'appel d'offres est ouvert jusqu'à sa date limite incluse.

Sans rien chercher, écrivez dans votre journal les cas qu'il faut vérifier pour être sûr qu'un code respecte cette règle. Une ligne par cas : la date du jour, la date limite, la réponse attendue.

## 2. Petit cours · 5 min

Avec `pytest`, un test est une fonction dont le nom commence par `test_`, rangée dans un fichier dont le nom commence par `test_`. Elle appelle votre code, puis affirme un résultat avec `assert`.

```python
def nombre_de_pages(debut: int, fin: int) -> int:
    """Le nombre de pages de la page `debut` à la page `fin`, les deux comprises."""
    return fin - debut


def test_de_la_page_3_a_la_page_5_il_y_a_trois_pages():
    assert nombre_de_pages(3, 5) == 3
```

Le nom du test dit l'exigence, en clair. Quand elle n'est pas tenue, le rapport se lit de bas en haut :

```
    def test_de_la_page_3_a_la_page_5_il_y_a_trois_pages():
>       assert nombre_de_pages(3, 5) == 3
E       assert 2 == 3
E        +  where 2 = nombre_de_pages(3, 5)

test_pages.py:7: AssertionError
```

| Dans le rapport | Ce que ça vous dit |
| --- | --- |
| `test_pages.py:7` | Le fichier et la ligne du test qui échoue |
| La ligne marquée `>` | L'affirmation qui n'est pas tenue |
| `assert 2 == 3` | Obtenu : 2. Attendu : 3. |
| `where 2 = nombre_de_pages(3, 5)` | L'appel qui a donné la mauvaise valeur |

Ici, le rapport suffit : de la page 3 à la page 5 « comprises », il y a trois pages, et le code en compte deux. Il manque `+ 1`.

Trois commandes à connaître :

| Commande | Effet |
| --- | --- |
| `uv run pytest sprints/d2_test` | Lance tous les tests du dossier |
| `uv run pytest sprints/d2_test -x` | S'arrête au premier échec |
| `uv run pytest sprints/d2_test -k quinze` | Lance seulement les tests dont le nom contient « quinze » |

Dans le résumé, un point est un test qui passe, un `F` un test qui échoue.

## 3. Prédire · 5 min

Ouvrez `predire.py` et lisez-le sans le lancer. Écrivez dans votre journal : combien de tests passent, lequel échoue, et les deux valeurs que le rapport va montrer. Puis lancez :

```
uv run pytest sprints/d2_test/predire.py
```

Comparez avec votre réponse de l'étape 1 : aviez-vous prévu le cas qui échoue ?

## 4. Coder · 20 min

L'avis fictif ONFE doit être remis le 17 décembre 2026. Deux fonctions de `echeance.py` travaillent sur cette date. Ce sprint vous fait écrire dans deux fichiers : `echeance.py`, puis `test_echeance.py`. Trois temps :

1. **Écrivez `jours_restants`.** Ses trois tests passent, et les deux tests de `delai_suffisant` aussi.

   ```
   uv run pytest sprints/d2_test
   ```

   Le résumé affiche `3 failed, 5 passed`. Ces trois rouges sont attendus : le test à écrire, et les deux tests de `test_votre_test.py`, qui dépendent de lui. Passez au temps 2.

2. **Écrivez le test qui manque.** `delai_suffisant` est déjà écrite et ses deux tests passent. Elle a pourtant un bogue. Dans `test_echeance.py`, remplacez le contenu de `test_quinze_jours_pile_suffisent` par votre `assert`. Relancez : votre test doit **échouer**. C'est le but, vous venez de montrer le bogue.

3. **Corrigez `delai_suffisant`.** Tout passe.

Le fichier `test_votre_test.py` teste votre test : il le lance contre une fonction correcte, puis contre la fonction avec son bogue. Votre test doit passer dans le premier cas et échouer dans le second. Lisez ce fichier, il est court.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis le dossier `corrige/`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- pourquoi deux tests verts ne prouvaient pas que `delai_suffisant` était juste.

## 6. Vérifier · 2 min

```
uv run pytest sprints/d2_test
```

La commande affiche `8 passed`.

## Points clés

- Un test dit une exigence dans son nom, et la vérifie par un `assert`.
- Le rapport d'un échec donne la ligne, la valeur obtenue et la valeur attendue. Lisez-le avant d'ouvrir le code.
- Les bogues vivent aux limites : « au moins », « jusqu'à », « inclus ». Testez toujours la borne elle-même.
- Un test qui ne peut pas échouer ne prouve rien. Voyez-le rouge au moins une fois.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : le serveur compte 413 fichiers de tests, lancés par `pytest`. Sa chaîne d'intégration y ajoute des tests de mutation : elle abîme le code exprès, et vérifie qu'un test s'en aperçoit. C'est ce que `test_votre_test.py` fait ici, pour une seule ligne. Le délai de quinze jours n'est pas inventé : c'est l'un des faits que le pré-score de RFP Mate calcule par le code, sans modèle.

## Ce qui suit

D3 · Valider un objet avec Pydantic. Vos fonctions reçoivent ici de vraies dates. Un modèle, lui, rend du texte : avant de calculer quoi que ce soit, il faudra vérifier ce qu'il rend.
