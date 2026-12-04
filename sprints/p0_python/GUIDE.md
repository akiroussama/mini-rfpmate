# Guide pas à pas · Python vu de Java

À faire seul, **à votre rythme**. Il n'y a pas de course : chacun avance à sa vitesse, et personne n'est obligé de tout finir aujourd'hui. Comptez entre 3 et 4 heures pour tout le guide, en plusieurs fois si vous voulez.

Le guide est découpé en **30 petits pas**. Chaque pas fait une seule chose, prend 5 à 10 minutes, et se termine par un résultat que vous pouvez voir : un test qui passe au vert, ou un affichage précis.

Chaque pas suit le même modèle :

- **Ce que vous allez apprendre** : la notion, en une phrase.
- **L'explication** : ce qui change par rapport à Java.
- **À faire** : le code à écrire. Tapez-le vous-même, ne le collez pas : c'est en tapant qu'on retient.
- **Lancez** : la commande.
- **Vous devez voir** : le résultat exact. S'il est là, le pas est fini.
- **Si ça ne marche pas** : les erreurs les plus fréquentes.

**La règle.** Pas d'IA pour écrire le code. La doc Python et `help()` sont permis. Si vous bloquez plus de 10 minutes sur un pas : ouvrez l'indice dans `indices/`. Toujours bloqué 10 minutes après : ouvrez le corrigé dans `corrige/`, lisez-le, fermez-le, et réécrivez le pas sans le regarder.

**Demain**, chacun présente un exercice de son choix, à l'écran, et dit où il a bloqué. Un exercice inachevé se présente aussi : c'est souvent le plus utile.

Toutes les commandes se tapent dans un terminal, à la racine du dépôt `mini-rfpmate`.

---

# Partie A · Préparer son poste (15 min)

## Pas 1 · Récupérer la dernière version

**Ce que vous allez apprendre :** mettre votre dépôt à jour.

**À faire :**
```
git pull
```

**Vous devez voir** soit `Already up to date.`, soit une liste de fichiers mis à jour. Vérifiez que le fichier `sprints/p0_python/GUIDE.md` existe : c'est celui que vous lisez.

**Si ça ne marche pas :** si git parle d'un conflit, c'est que vous aviez modifié un fichier. Tapez `git stash`, puis `git pull` à nouveau.

## Pas 2 · Installer les dépendances

**Ce que vous allez apprendre :** `uv`, l'outil qui gère Python et les bibliothèques du projet.

**L'explication :** `uv` joue le rôle de Maven ou Gradle. Le fichier `pyproject.toml` est l'équivalent du `pom.xml` : il liste les dépendances (FastAPI, Pydantic, pytest). Le fichier `uv.lock` fige les versions exactes, pour que votre poste soit identique à celui de votre collègue. `uv` installe même Python lui-même : vous n'avez rien d'autre à installer.

**À faire :**
```
uv sync
```

**Vous devez voir** une liste de paquets installés, sans erreur. La première fois, ça peut prendre une minute.

**Si ça ne marche pas :** si `uv` est une commande inconnue, essayez `python -m uv sync`. Dans ce cas, remplacez `uv` par `python -m uv` dans toutes les commandes du guide.

## Pas 3 · Voir les tests échouer

**Ce que vous allez apprendre :** lancer les tests avec `pytest`, l'équivalent de JUnit.

**L'explication :** en Java, un test est une méthode annotée `@Test`. En Python avec pytest, c'est une simple fonction dont le nom commence par `test_`, dans un fichier dont le nom commence par `test_`. Pas de classe, pas d'annotation. On vérifie avec `assert`, tout simplement : `assert resume("A", 1) == "A : clôture dans 1 jour"`.

**À faire :**
```
uv run pytest sprints/p0_python
```

**Vous devez voir**, sur la dernière ligne : `34 failed, 1 passed`.

C'est normal et c'est voulu : rien n'est encore écrit. Votre travail aujourd'hui, c'est de faire passer ces 34 tests au vert, un par un.

## Pas 4 · Ouvrir la console Python

**Ce que vous allez apprendre :** la console interactive, pour essayer une ligne de Python sans écrire de fichier.

**L'explication :** Java a `jshell`, Python a sa console, et on s'en sert tout le temps. On tape une ligne, Python l'exécute et affiche le résultat.

**À faire :**
```
uv run python
```
Une invite `>>>` apparaît. Tapez ces lignes une par une, avec Entrée après chacune :
```python
2 + 3
"15" * 2
type(15)
type("15")
exit()
```

**Vous devez voir** `5`, puis `'1515'`, puis `<class 'int'>`, puis `<class 'str'>`. Puis vous revenez au terminal.

Retenez le deuxième : multiplier un texte par 2 le répète. Python ne vous arrête pas. On y revient au pas 6.

---

# Partie B · Devinez la sortie (15 min)

## Pas 5 · Le jeu des huit pièges

**Ce que vous allez apprendre :** les huit surprises de Python les plus fréquentes pour un développeur Java.

**À faire :** ouvrez `sprints/p0_python/README.md`, section « Devine la sortie ». Pour chaque extrait, de 1 à 8 :

1. lisez le code ;
2. écrivez votre réponse sur papier, **avant** de lancer ;
3. lancez `uv run python sprints/p0_python/devine.py 1` (puis 2, 3, jusqu'à 8) ;
4. comptez un point par bonne réponse.

**Vous devez avoir** un score sur 8. Gardez-le pour demain, avec le piège qui vous a le plus surpris.

## Pas 6 · Comprendre les pièges

Lisez l'explication de chaque piège **après** avoir lancé le code :

| Piège | Ce qui s'affiche | Pourquoi |
| --- | --- | --- |
| 1 | `1515` | `n: int` est une indication, Python ne la vérifie pas. `"15" * 2` répète le texte. |
| 2 | `['avis AOI-03', 'avis AON-12']` | La liste vide par défaut est créée **une seule fois**. Tous les appels la partagent. |
| 3 | `absente`, puis `renseignée` | `0` compte comme « faux » dans un `if`. `is not None` teste seulement l'existence. |
| 4 | `absent`, puis `KeyError: 'usage'` | `.get(cle, defaut)` tolère une clé absente, les crochets `[cle]` non. |
| 5 | `3.5 3 -4` | `/` rend toujours un réel. `//` arrondit vers le bas : -3,5 devient -4 (Java donne -3). |
| 6 | la liste avec AOI-04, puis `True True` | `b = a` ne copie pas : les deux noms désignent la même liste. |
| 7 | `[2, 2, 2]` | Chaque fonction lit `i` au moment où on l'appelle. La boucle est déjà finie. |
| 8 | `False`, puis `2 4` | Les réels sont approchés. `round` arrondit au nombre pair le plus proche. |

**Pourquoi ça compte pour l'IA :** un modèle rend du texte. Il peut écrire « 15 » au lieu de 15, oublier un champ, ou mettre 0. Les pièges 1, 3 et 4 sont exactement ce qui casse du code qui lit la réponse d'un modèle.

---

# Partie C · Votre première fonction (30 min)

Fichier : `sprints/p0_python/bases.py`. Ouvrez-le dans votre éditeur et gardez-le ouvert.

## Pas 7 · Lire le fichier avant d'écrire

**Ce que vous allez apprendre :** à quoi ressemble un fichier Python.

**L'explication :** regardez le haut du fichier.

- `AVIS = [ ... ]` est une **liste** (comme `List<Map<String, Object>>` en Java) de **dictionnaires** (comme des `Map`). Les crochets `[ ]` font une liste, les accolades `{ }` font un dictionnaire.
- `450_000` s'écrit avec un tiret bas pour se lire facilement. C'est le nombre 450000, comme en Java.
- `def resume(reference: str, jours: int | None) -> str:` déclare une fonction. `int | None` veut dire « un entier, ou rien ». C'est l'équivalent de `Integer` qui peut être `null`.
- Le texte entre `"""` sous la fonction est la **docstring** : c'est la Javadoc. Elle donne les quatre exemples attendus.
- `raise NotImplementedError` est l'équivalent de `throw new UnsupportedOperationException()`. C'est la ligne que vous allez remplacer.
- Pas d'accolades : c'est **l'indentation** (4 espaces) qui dit ce qui est dans la fonction.

**À faire :** lancez seulement les tests de `resume` :
```
uv run pytest sprints/p0_python/test_bases.py -k resume
```

**Vous devez voir** `4 failed`. Lisez le message d'une des erreurs : `NotImplementedError`. Le test vous dit exactement ce qui manque.

## Pas 8 · Le cas « date inconnue »

**Ce que vous allez apprendre :** `None`, et comment le tester.

**L'explication :** `null` s'appelle `None` en Python. Pour savoir si une valeur est absente, on écrit `jours is None`. Le mot `is` compare l'identité, comme `==` sur des objets en Java. On l'utilise toujours avec `None`.

**À faire :** dans `resume`, remplacez la ligne `raise NotImplementedError` par :
```python
    if jours is None:
        return f"{reference} : date inconnue"
    raise NotImplementedError
```

Le `f` devant les guillemets fait une **f-string** : tout ce qui est entre `{ }` est remplacé par sa valeur. C'est `String.format("%s : date inconnue", reference)`, en plus court.

On garde le `raise NotImplementedError` à la fin pour l'instant : les autres cas ne sont pas encore écrits.

**Lancez :**
```
uv run pytest sprints/p0_python/test_bases.py -k none
```

**Vous devez voir** `1 passed`.

**Si ça ne marche pas :**
- `IndentationError` : vérifiez que chaque ligne commence par 4 espaces, et 8 pour le `return`.
- Le test attend `"AOI-03 : date inconnue"` exactement. Vérifiez les espaces autour du deux-points.

## Pas 9 · Le cas « aujourd'hui »

**Ce que vous allez apprendre :** pourquoi `0` n'est pas « absent ».

**L'explication :** en Python, `0`, `""` (texte vide), `[]` (liste vide) et `None` comptent tous comme « faux » dans un `if`. Si vous aviez écrit `if not jours:` au pas 8, le jour 0 serait traité comme « date inconnue ». C'est le piège 3. Voilà pourquoi on teste `is None` d'abord, puis `== 0` à part.

**À faire :** ajoutez ces deux lignes juste après le premier `return`, avant le `raise` :
```python
    if jours == 0:
        return f"{reference} : clôture aujourd'hui"
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_bases.py -k zero
```

**Vous devez voir** `1 passed`.

## Pas 10 · Le pluriel

**Ce que vous allez apprendre :** le ternaire à la Python.

**L'explication :** en Java, on écrit `jours > 1 ? "s" : ""`. En Python, on écrit la même chose dans un autre ordre : `"s" if jours > 1 else ""`. On lit : « s si jours est plus grand que 1, sinon rien ».

**À faire :** remplacez la ligne `raise NotImplementedError` par :
```python
    s = "s" if jours > 1 else ""
    return f"{reference} : clôture dans {jours} jour{s}"
```

Remarquez : pas de type devant `s`. En Python, c'est la valeur qui porte le type, pas la variable.

**Lancez :**
```
uv run pytest sprints/p0_python/test_bases.py -k resume
```

**Vous devez voir** `4 passed`. Votre première fonction Python est finie.

---

# Partie D · Listes et dictionnaires (40 min)

Toujours dans `bases.py`.

## Pas 11 · Explorer la liste dans la console

**Ce que vous allez apprendre :** lire une liste et un dictionnaire.

**À faire :**
```
uv run python
```
puis tapez, ligne par ligne :
```python
from sprints.p0_python.bases import AVIS
len(AVIS)
AVIS[0]
AVIS[0]["reference"]
AVIS[1].get("budget")
AVIS[1].get("budget", 0)
AVIS[1]["budget"]
exit()
```

**Vous devez voir :**
- `4` (la longueur, comme `size()`) ;
- le premier avis entier ;
- `'ONFE/BM/2026/AOI-03'` ;
- rien du tout pour `.get("budget")` : il rend `None`, et la console n'affiche pas `None` ;
- `0` pour `.get("budget", 0)` : la valeur par défaut ;
- une erreur `KeyError: 'budget'` pour les crochets : le deuxième avis n'a pas de budget.

**À retenir :** crochets quand la clé doit exister, `.get` quand elle peut manquer.

## Pas 12 · `ouverts()`, avec une boucle comme en Java

**Ce que vous allez apprendre :** la boucle `for` et l'ajout dans une liste.

**L'explication :**

| Java | Python |
| --- | --- |
| `List<String> refs = new ArrayList<>();` | `refs = []` |
| `for (Map<String, Object> a : avis) {` | `for a in avis:` |
| `if ("ouvert".equals(a.get("statut"))) {` | `if a["statut"] == "ouvert":` |
| `refs.add((String) a.get("reference"));` | `refs.append(a["reference"])` |

En Python, `==` compare les valeurs des textes. Pas besoin de `.equals()`.

**À faire :** remplacez le `raise NotImplementedError` de `ouverts` par :
```python
    refs = []
    for a in avis:
        if a["statut"] == "ouvert":
            refs.append(a["reference"])
    return refs
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_bases.py -k ouverts
```

**Vous devez voir** `2 passed`.

## Pas 13 · `ouverts()`, en une ligne

**Ce que vous allez apprendre :** la compréhension de liste, la tournure la plus utilisée en Python.

**L'explication :** en Java, vous écririez `avis.stream().filter(a -> ...).map(a -> ...).toList()`. Python a une syntaxe dédiée, qu'on lit presque comme une phrase :

```python
[a["reference"] for a in avis if a["statut"] == "ouvert"]
```
« la référence de a, pour chaque a dans avis, si son statut est ouvert ».

**À faire :** remplacez les 5 lignes du pas 12 par une seule :
```python
    return [a["reference"] for a in avis if a["statut"] == "ouvert"]
```

**Lancez** la même commande qu'au pas 12.

**Vous devez voir** encore `2 passed`. Même résultat, quatre lignes de moins. Les deux versions sont justes : choisissez celle que vous lisez le mieux.

## Pas 14 · `par_type()`, compter avec un dictionnaire

**Ce que vous allez apprendre :** remplir un dictionnaire dans une boucle.

**L'explication :** on veut `{"AOI": 2, "AON": 2}`. En Java, vous écririez `compte.merge(type, 1, Integer::sum)`. En Python, on part d'un dictionnaire vide, et pour chaque avis on écrit : « l'ancien compte, ou 0 s'il n'existe pas encore, plus 1 ».

**À faire :** remplacez le `raise NotImplementedError` de `par_type` par :
```python
    compte = {}
    for a in avis:
        compte[a["type"]] = compte.get(a["type"], 0) + 1
    return compte
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_bases.py -k par_type
```

**Vous devez voir** `2 passed`.

**Si ça ne marche pas :** si vous avez écrit `compte[a["type"]] + 1` sans `.get`, vous avez une `KeyError` au premier avis : la clé n'existe pas encore. C'est le piège 4.

## Pas 15 · `budget_total()`, la somme

**Ce que vous allez apprendre :** `sum()` et `.get` avec une valeur par défaut.

**L'explication :** `sum(...)` additionne tout ce qu'on lui donne. On peut lui donner une expression comme celle d'une compréhension, sans les crochets. Un avis sans budget doit compter pour 0 : c'est le rôle de `.get("budget", 0)`.

**À faire :** remplacez le `raise NotImplementedError` de `budget_total` par :
```python
    return sum(a.get("budget", 0) for a in avis)
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_bases.py
```

**Vous devez voir** `9 passed`. Tout `bases.py` est au vert.

**Petite pause.** Faites un commit maintenant, pour garder ce travail :
```
git checkout -b prenom
git add sprints
git commit -m "P0 : bases.py"
```
Remplacez `prenom` par le vôtre, en minuscules. La branche est créée une seule fois : aux commits suivants, ne tapez que `git add` et `git commit`.

---

# Partie E · Une fonction qui sait dire non (45 min)

Fichier : `sprints/p0_python/dates.py`. Ouvrez-le et lisez la docstring de `lire_date`.

L'objectif : lire une date écrite de deux façons, « 2027-03-15 » ou « 17 décembre 2026 », et **refuser tout le reste** en levant une erreur. Pourquoi refuser « 15/03/2027 » ? Parce qu'un modèle peut écrire le mois en premier, à l'américaine. Refuser ce qui est ambigu coûte moins cher qu'une échéance ratée.

## Pas 16 · Les dates en Python, dans la console

**Ce que vous allez apprendre :** le module `datetime`, l'équivalent de `java.time`.

**À faire :**
```
uv run python
```
puis :
```python
from datetime import date
date(2027, 3, 15)
date.fromisoformat("2027-03-15")
"  2027-03-15 ".strip()
"17 décembre 2026".split()
"1er".removesuffix("er")
int("17")
date(2027, 2, 31)
exit()
```

**Vous devez voir :**
- `datetime.date(2027, 3, 15)` deux fois : `date(...)` est `LocalDate.of(...)`, `fromisoformat` est `LocalDate.parse(...)` ;
- `'2027-03-15'` : `strip()` est le `trim()` de Java ;
- `['17', 'décembre', '2026']` : `split()` sans argument coupe sur les espaces ;
- `'1'` ;
- `17`, l'entier : `int("17")` est `Integer.parseInt("17")` ;
- une erreur `ValueError: day is out of range for month`. Python refuse déjà le 31 février tout seul.

## Pas 17 · La forme ISO

**Ce que vous allez apprendre :** commencer par le cas le plus simple.

**À faire :** remplacez le `raise NotImplementedError(...)` de `lire_date` par :
```python
    texte = texte.strip()
    if "-" in texte:
        return date.fromisoformat(texte)
    raise ValueError(f"date illisible : {texte!r}")
```

L'explication :
- `"-" in texte` veut dire « le texte contient un tiret ». C'est `texte.contains("-")`.
- `raise ValueError(...)` est `throw new IllegalArgumentException(...)`.
- `{texte!r}` affiche le texte entre guillemets dans le message. C'est pratique pour voir les espaces.

**Lancez :**
```
uv run pytest sprints/p0_python/test_dates.py -k "iso or espaces"
```

**Vous devez voir** `2 passed`.

## Pas 18 · Le mois en lettres

**Ce que vous allez apprendre :** découper un texte, et déballer une liste en trois variables.

**L'explication :** `jour, mois, annee = morceaux` range les trois éléments de la liste dans trois variables d'un coup. Java n'a pas d'équivalent direct. Le dictionnaire `MOIS`, en haut du fichier, est déjà fourni : `MOIS["décembre"]` vaut `12`.

**À faire :** remplacez la dernière ligne, le `raise ValueError(...)`, par :
```python
    morceaux = texte.split()
    if len(morceaux) != 3:
        raise ValueError(f"date illisible : {texte!r}")
    jour, mois, annee = morceaux
    return date(int(annee), MOIS[mois], int(jour))
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_dates.py -k lettres
```

**Vous devez voir** `1 passed`.

## Pas 19 · Le « 1er » du mois

**Ce que vous allez apprendre :** nettoyer un texte avant de le convertir.

**L'explication :** un avis écrit « 1er mars 2027 ». `int("1er")` lève une erreur. Il faut enlever le « er » d'abord.

**À faire :** juste avant le `return`, ajoutez :
```python
    jour = jour.removesuffix("er")
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_dates.py -k premier
```

**Vous devez voir** `1 passed`.

## Pas 20 · Refuser le reste

**Ce que vous allez apprendre :** vérifier qu'une fonction lève bien une erreur.

**L'explication :** il reste les cas à refuser : « 15/03/2027 », « 31 février 2027 », « 2027-02-31 », « mars 2027 », un texte vide, et « 15 brumaire 2027 ». Lancez d'abord les tests pour voir lesquels passent déjà :
```
uv run pytest sprints/p0_python/test_dates.py -k reste
```

Un seul échoue : « 15 brumaire 2027 ». Il lève une `KeyError`, parce que « brumaire » n'est pas dans `MOIS`. Or le test attend une `ValueError`.

**À faire :** juste avant le `return`, ajoutez :
```python
    if mois not in MOIS:
        raise ValueError(f"mois inconnu : {mois!r}")
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_dates.py
```

**Vous devez voir** `10 passed`.

Regardez comme les autres refus marchent « gratuitement » : `split()` donne un seul morceau pour « 15/03/2027 », `fromisoformat` refuse le 2027-02-31, `date()` refuse le 31 février. Une bonne fonction s'appuie sur ce qui existe déjà.

Commit :
```
git add sprints
git commit -m "P0 : dates.py"
```

---

# Partie F · Pydantic, décrire une donnée (45 min)

Fichier : `sprints/p0_python/modeles.py`.

**Pourquoi Pydantic.** Les annotations de type ne vérifient rien en Python (piège 1). Quand un modèle d'IA vous rend du texte, il faut un gardien qui refuse ce qui est faux. C'est Pydantic. C'est l'équivalent d'un `record` Java avec Bean Validation (`@NotBlank`, `@Min`, `@Max`) et Jackson, en une seule classe. C'est aussi la bibliothèque la plus utilisée de l'écosystème IA : les SDK d'OpenAI et d'Anthropic, FastAPI et LangChain s'en servent tous.

## Pas 21 · Une première classe Pydantic

**Ce que vous allez apprendre :** déclarer des champs typés.

**L'explication :** une classe qui hérite de `BaseModel` déclare ses champs comme des annotations. Pydantic les lit et vérifie les données à la création. `int | None = None` veut dire « un entier, facultatif, rien par défaut ».

**À faire :** remplacez le corps de `class Echeance(BaseModel):` (la docstring peut rester) par :
```python
    reference: str
    date_limite: date
    heure: int | None = None
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_modeles.py -k "complete or facultative"
```

**Vous devez voir** `2 passed`.

Remarquez le premier test : il donne `"heure": "11"` en **texte**, et Pydantic le convertit en entier 11 tout seul. Il donne aussi la date en texte ISO, et Pydantic la convertit en `date`.

## Pas 22 · Voir Pydantic refuser, dans la console

**Ce que vous allez apprendre :** lire une erreur de validation.

**À faire :**
```
uv run python
```
puis :
```python
from sprints.p0_python.modeles import Echeance
Echeance(reference="A", date_limite="2027-03-15", heure="onze")
exit()
```

**Vous devez voir** une `ValidationError` qui dit quel champ est faux (`heure`) et pourquoi : ce n'est pas un entier. Ce message est précieux : demain, on verra qu'on peut le renvoyer au modèle pour qu'il se corrige.

## Pas 23 · Ajouter des règles

**Ce que vous allez apprendre :** `Field` pour les contraintes, et `extra="forbid"` pour refuser les champs inventés.

**L'explication :**

| Java | Pydantic |
| --- | --- |
| `@NotBlank String reference` | `reference: str = Field(min_length=1)` |
| `@Min(0) @Max(23) Integer heure` | `heure: int \| None = Field(default=None, ge=0, le=23)` |
| `@JsonIgnoreProperties(ignoreUnknown = false)` | `model_config = ConfigDict(extra="forbid")` |

`ge` veut dire « plus grand ou égal », `le` « plus petit ou égal ».

**À faire :**
1. En haut du fichier, changez la ligne d'import de Pydantic en :
   ```python
   from pydantic import BaseModel, ConfigDict, Field, field_validator
   ```
2. Remplacez les trois champs par :
   ```python
       model_config = ConfigDict(extra="forbid")

       reference: str = Field(min_length=1)
       date_limite: date
       heure: int | None = Field(default=None, ge=0, le=23)
   ```

**Lancez :**
```
uv run pytest sprints/p0_python/test_modeles.py -k refuse
```

**Vous devez voir** `5 passed` : une référence vide, une heure à 24, un champ inventé (`devise`), une référence absente et une date « 15/03/2027 » sont tous refusés.

Lancez maintenant tout le fichier :
```
uv run pytest sprints/p0_python/test_modeles.py
```

**Vous devez voir** `1 failed, 7 passed`. Le test qui échoue est celui de la date en lettres, « 17 décembre 2026 » : Pydantic ne sait lire que la forme ISO. Il faut que la date passe par votre `lire_date`. C'est le pas suivant.

## Pas 24 · Brancher votre `lire_date`

**Ce que vous allez apprendre :** un validateur qui transforme la donnée **avant** la vérification.

**L'explication :** un modèle d'IA écrit « 17 décembre 2026 ». Pydantic ne sait pas lire ça. On lui dit : « si la date arrive en texte, passe-la d'abord à `lire_date` ». C'est un `field_validator` en mode `"before"`. En Java, ce serait un convertisseur Jackson.

`lire_date` est déjà importée en haut du fichier : c'est votre fonction de la partie E.

**À faire :** sous les champs, ajoutez, avec 4 espaces devant `@field_validator` :
```python
    @field_validator("date_limite", mode="before")
    @classmethod
    def texte_en_date(cls, valeur):
        if isinstance(valeur, str):
            return lire_date(valeur)
        return valeur
```

- `@field_validator` et `@classmethod` sont des **décorateurs**, comme des annotations Java, mais qui exécutent du code.
- `isinstance(valeur, str)` est `valeur instanceof String`.
- Si `lire_date` lève une `ValueError`, Pydantic la transforme en `ValidationError`, avec le bon nom de champ.

**Lancez :**
```
uv run pytest sprints/p0_python/test_modeles.py
```

**Vous devez voir** `8 passed`.

Commit :
```
git add sprints
git commit -m "P0 : modeles.py"
```

---

# Partie G · FastAPI, votre API (40 min)

Fichier : `sprints/p0_python/api.py`.

**Pourquoi FastAPI.** C'est le Spring Boot de l'écosystème IA, en beaucoup plus court. Il lit vos classes Pydantic pour valider ce qui entre et ce qui sort, et il génère la documentation Swagger tout seul.

## Pas 25 · Lancer le serveur avant d'écrire

**Ce que vous allez apprendre :** démarrer une API et voir sa page `/docs`.

**L'explication :** regardez le fichier. `app = FastAPI(...)` crée l'application. La route `/sante` existe déjà :
```python
@app.get("/sante")
def sante() -> dict[str, str]:
    return {"statut": "ok"}
```
`@app.get("/sante")` est `@GetMapping("/sante")`. Le dictionnaire rendu devient du JSON tout seul.

**À faire :**
```
uv run uvicorn sprints.p0_python.api:app --reload
```
Ouvrez http://127.0.0.1:8000/docs dans votre navigateur. Cliquez sur `GET /sante`, puis « Try it out », puis « Execute ».

**Vous devez voir** la réponse `{"statut": "ok"}`.

Laissez le serveur tourner. Grâce à `--reload`, il redémarre tout seul à chaque fois que vous enregistrez le fichier. Ouvrez un **deuxième terminal** pour les commandes suivantes.

**Si ça ne marche pas :** si le port 8000 est pris, ajoutez `--port 8001` à la commande, et ouvrez http://127.0.0.1:8001/docs.

## Pas 26 · La route `POST /echeance`

**Ce que vous allez apprendre :** une route qui reçoit du JSON et rend une classe Pydantic.

**L'explication :**

| Spring Boot | FastAPI |
| --- | --- |
| `@PostMapping("/echeance")` | `@app.post("/echeance")` |
| `public Echeance echeance(@RequestBody @Valid Demande d)` | `def echeance(demande: Demande) -> Echeance:` |

La classe `Demande` existe déjà dans le fichier : un seul champ, `texte`, non vide. La fonction `relever(texte)`, dans `faux.py`, joue le rôle du modèle d'IA : elle rend un dictionnaire de textes, comme le ferait un vrai modèle. Votre classe `Echeance` le valide.

**À faire :** en bas du fichier, sous les commentaires, ajoutez :
```python
@app.post("/echeance")
def echeance(demande: Demande) -> Echeance:
    return Echeance.model_validate(relever(demande.texte))
```

**Lancez :**
```
uv run pytest sprints/p0_python/test_api.py -k "not sans_date"
```

**Vous devez voir** `5 passed`.

## Pas 27 · Refuser proprement une sortie invalide

**Ce que vous allez apprendre :** `try` / `except`, et renvoyer une erreur HTTP propre.

**L'explication :** si l'avis n'a pas de date, `relever` rend `None` pour la date, et Pydantic lève une `ValidationError`. Sans rien faire, votre API répond **500**, une erreur serveur. Or ce n'est pas une panne : c'est une donnée invalide. On veut une **422** avec un message clair.

| Java | Python |
| --- | --- |
| `try { ... } catch (ConstraintViolationException e) {` | `try:` … `except ValidationError:` |
| `throw new ResponseStatusException(UNPROCESSABLE_ENTITY, "...")` | `raise HTTPException(status_code=422, detail="...")` |

**À faire :**
1. En haut du fichier, changez les deux imports en :
   ```python
   from fastapi import FastAPI, HTTPException
   from pydantic import BaseModel, Field, ValidationError
   ```
2. Remplacez le corps de votre route par :
   ```python
       try:
           return Echeance.model_validate(relever(demande.texte))
       except ValidationError:
           raise HTTPException(status_code=422, detail="échéance introuvable")
   ```

**Lancez :**
```
uv run pytest sprints/p0_python/test_api.py
```

**Vous devez voir** `6 passed`.

## Pas 28 · Jouer avec votre API dans le navigateur

**Ce que vous allez apprendre :** tester une API à la main, et comprendre deux erreurs 422 différentes.

**À faire :** dans http://127.0.0.1:8000/docs (rechargez la page), cliquez sur `POST /echeance`, puis « Try it out ». Envoyez ces trois corps, l'un après l'autre :

1. Un vrai avis :
   ```json
   {"texte": "Avis d'appel d'offres national N° ORHA/AON/2027-05 (fictif). Date limite : le 1er mars 2027 à 10 heures."}
   ```
   **Vous devez voir** `"date_limite": "2027-03-01"` et `"heure": 10`.

2. Un corps vide : `{}`
   **Vous devez voir** une 422, avec un long détail écrit par FastAPI : le champ `texte` manque.

3. Un avis sans date : `{"texte": "Avis N° AON-12, date à venir."}`
   **Vous devez voir** une 422, avec `"échéance introuvable"`.

**Notez pour demain :** pourquoi deux 422 différentes ? La première vient de FastAPI : **l'entrée** est invalide. La seconde vient de votre `try` : **la sortie du modèle** est invalide. Un modèle rend du texte, et c'est votre code qui le valide. C'est la phrase la plus importante de la journée.

Commit :
```
git add sprints
git commit -m "P0 : api.py"
```

---

# Partie H · Le pont vers les agents (20 min)

Fichier : `sprints/p0_python/outil.py`.

**L'idée.** Un agent, c'est un modèle qui peut appeler des fonctions. Pour qu'il sache comment appeler une fonction, on lui envoie sa description : un nom, une phrase, et le schéma JSON de ses paramètres. Ce schéma, Pydantic le génère depuis votre classe. Votre `Echeance` devient un outil.

## Pas 29 · Voir le schéma de votre classe

**À faire :**
```
uv run python
```
puis :
```python
from sprints.p0_python.modeles import Echeance
import json
print(json.dumps(Echeance.model_json_schema(), indent=2, ensure_ascii=False))
exit()
```

**Vous devez voir** un schéma JSON avec `"properties"` (vos trois champs), `"required"` (`reference` et `date_limite`) et `"format": "date"`. Vous n'avez écrit aucune ligne de ce schéma : il vient de votre classe.

## Pas 30 · La définition de l'outil

**À faire :** dans `outil.py`, remplacez le `raise NotImplementedError(...)` par :
```python
    return {
        "type": "function",
        "function": {
            "name": "enregistrer_echeance",
            "description": "Enregistre l'échéance relevée dans un avis d'appel d'offres.",
            "parameters": Echeance.model_json_schema(),
        },
    }
```

C'est le format exact qu'attendent les API compatibles OpenAI. Une semaine plus tard, vous enverrez ce dictionnaire à un vrai modèle.

**Lancez :**
```
uv run pytest sprints/p0_python/test_outil.py
```

**Vous devez voir** `2 passed`. Puis lancez tout :
```
uv run pytest sprints/p0_python
```

**Vous devez voir** `35 passed`. Bravo : vous avez écrit une API d'IA validée, et l'outil qu'un agent peut appeler.

---

# Rendre votre travail (5 min)

Poussez votre branche, même si tout n'est pas fini :
```
git add sprints
git commit -m "P0 : mes exercices"
git push -u origin prenom
```
(Si vous n'avez pas créé la branche au pas 15, tapez d'abord `git checkout -b prenom`.)

**C'est fini quand** votre branche apparaît sur GitHub, dans la liste des branches du dépôt.

# Ce que vous apportez demain

1. **Des tests verts** : au minimum `bases.py` (`9 passed`), l'objectif est `35 passed`.
2. **Votre code poussé** sur votre branche.
3. **Votre score à « Devinez la sortie »**, sur 8, et le piège qui vous a le plus surpris.
4. **Trois lignes de journal** :
   - ce que je sais faire maintenant ;
   - ce qui reste flou ;
   - l'exercice que je présente demain, et l'endroit où j'ai bloqué.
5. **Votre aisance en Python**, de 1 à 5. On la compare à celle de ce matin.

# Si vous avez du temps en plus

- **Les défis** : cinq exercices plus durs, faits pour coincer. Voir [`defis/README.md`](defis/README.md). Commencez par le défi 1 (8 minutes, un montant en dinars).
- **Réviser une notion** : la page https://academy.shirokko.net/python reprend les bases vues de Java, avec des exercices dans le navigateur.
