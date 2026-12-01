# D1 · Préparer son poste avec uv

**40 min · une notion · une commande :** `uv run pytest sprints/d1_poste`

Avant d'écrire une ligne d'IA, il faut un poste où le même code donne le même résultat chez vous, chez l'autre et chez le formateur. C'est la seule notion de ce sprint : un projet Python **reproductible**.

## Ce que vous saurez faire

- Installer `uv`, et le laisser installer Python 3.14 pour ce projet sans toucher au reste du poste.
- Dire à quoi servent `pyproject.toml`, `uv.lock` et `.venv`.
- Lancer une commande du projet avec `uv run`, et vérifier ce qui tourne vraiment.

## 1. Essayer d'abord · 4 min

Sans rien chercher, répondez en deux ou trois lignes dans votre journal, `journal/votre-prenom.md` :

> Deux projets, sur le même poste, demandent deux versions différentes de la même bibliothèque. Comment les faire cohabiter ? Et comment garantir que votre collègue obtient exactement les mêmes versions que vous ?

Si vous venez de Node ou de Java, pensez à ce que vous faites déjà là-bas. Une réponse incomplète est attendue : le cours qui suit y répond.

## 2. Petit cours · 5 min

Un projet Python reproductible tient en trois éléments et une commande.

| Élément | Son rôle | Dans Git ? |
| --- | --- | --- |
| `pyproject.toml` | Ce que le projet **demande** : la version de Python, les bibliothèques | Oui |
| `uv.lock` | Ce qui a été **obtenu** : la version exacte de chaque bibliothèque, avec son empreinte | Oui |
| `.venv/` | L'endroit où tout est **installé**, pour ce projet seulement | Non |
| `uv run ...` | Lance une commande **dans** cet environnement, après l'avoir remis d'accord avec le verrou | |

Si vous connaissez Node, ce sont `package.json`, `package-lock.json`, `node_modules` et `npx`. L'idée est la même : on écrit ce qu'on demande, l'outil écrit ce qu'il a obtenu, et tout le monde installe la même chose.

**Exemple résolu.** Si vous l'avez déjà fait en 1 to 1, relisez seulement.

1. Installez `uv` avec la commande du `README.md` à la racine, puis rouvrez le terminal.
2. Dans le dossier du dépôt, lancez `uv sync`. Vous verrez à peu près ceci :

   ```
   Using CPython 3.14.6
   Creating virtual environment at: .venv
   Resolved 18 packages in 43ms
   Installed 16 packages in 16ms
   ```

3. Lancez `uv run python --version`. La réponse commence par `Python 3.14`.

Ce que `uv sync` vient de faire : lire `pyproject.toml`, télécharger Python 3.14 s'il manquait, créer `.venv`, puis y installer les versions exactes écrites dans `uv.lock`.

**Second exemple résolu : lire ces fichiers en Python.** `pyproject.toml` et `uv.lock` sont écrits en TOML. La bibliothèque standard les lit avec `tomllib` :

```python
import tomllib

with open("pyproject.toml", "rb") as fichier:  # "rb" : tomllib lit des octets
    projet = tomllib.load(fichier)              # le résultat est un dictionnaire

print(projet["project"]["requires-python"])     # >=3.14,<3.15
```

Dans `uv.lock`, chaque bibliothèque est un bloc `[[package]]`, avec son `name` et sa `version`. `tomllib` en fait une liste de dictionnaires, rangée sous la clé `"package"`.

## 3. Prédire · 5 min

Ouvrez `predire.py` et lisez-le sans le lancer. Écrivez dans votre journal ce que chacune de ces deux commandes va afficher :

```
uv run python sprints/d1_poste/predire.py
python sprints/d1_poste/predire.py
```

Puis lancez-les. La seconde utilise le Python de votre poste, s'il y en a un. Si elle échoue, ou si elle ouvre le Microsoft Store, notez-le : c'est une réponse, et le projet n'en a pas besoin.

## 4. Coder · 20 min

Écrivez les quatre fonctions de `poste.py`. Elles répondent à quatre questions qu'on se pose dès que « ça marche chez moi » ne suffit plus : quel Python tourne, dans quel environnement, avec quelle version de chaque bibliothèque, et est-ce bien celle du verrou.

```
uv run pytest sprints/d1_poste
```

Les huit tests échouent au départ. Faites-les passer un par un, dans l'ordre du fichier.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/poste.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- la différence entre `pyproject.toml` et `uv.lock`, dite avec vos mots.

## 6. Vérifier · 2 min

```
uv run pytest sprints/d1_poste
uv run python sprints/d1_poste/poste.py
```

La première commande affiche `8 passed`. La seconde affiche le diagnostic de votre poste, sans le mot `ÉCART`. Gardez cette commande : en cas de blocage plus tard, joignez sa sortie à votre message.

## Points clés

- `pyproject.toml` dit ce qu'on demande, `uv.lock` dit ce qu'on a obtenu. Les deux vont dans Git.
- `.venv` se reconstruit à tout moment avec `uv sync`. Il ne va jamais dans Git.
- `uv run` devant chaque commande : c'est lui qui garantit le bon Python et les bonnes versions.
- Ne lancez jamais `pip install` dans ce projet. Une bibliothèque s'ajoute avec `uv add`, qui met à jour les deux fichiers.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : le serveur fixe Python 3.14 dans son `pyproject.toml`, comme ici, et gère ses dépendances avec `uv`. Une nouvelle version d'une bibliothèque n'y entre que sept jours après sa publication.

## Ce qui suit

D2 · Lire un test qui échoue. Vous venez de faire passer huit tests sans qu'on vous explique ce qu'est un test : c'est le sujet du prochain sprint.
