# Guide pas à pas · Python vu de Java

À faire seul, à votre rythme, avant le call de demain. Environ 2 h 30, en 8 étapes courtes. Chaque étape a un objectif, ce qui change par rapport à Java, une commande, et un signe clair que c'est fini.

**La règle.** Pas d'IA pour écrire le code : c'est vous qui tapez. La doc Python et `help()` sont permis. Si vous bloquez plus de 10 minutes : ouvrez l'indice. Toujours bloqué 10 minutes après : le corrigé, puis refaites l'étape sans le regarder.

**Demain**, chacun présente un exercice de son choix, à l'écran, et dit où il a bloqué. Un exercice inachevé se présente aussi : c'est le plus utile.

Toutes les commandes se tapent à la racine du dépôt `mini-rfpmate`.

---

## Étape 0 · Préparer (5 min)

**Objectif :** voir les tests en rouge. C'est votre point de départ.

```
git pull
uv sync
uv run pytest sprints/p0_python
```

**C'est fini quand** la dernière ligne dit `34 failed, 1 passed`. Rouge, c'est normal : rien n'est encore écrit.

Si `uv` est inconnu : remplacez `uv` par `python -m uv` dans toutes les commandes.

---

## Étape 1 · Devinez la sortie (10 min)

**Objectif :** trouver les pièges qui surprennent un développeur Java.

Ouvrez le `README.md` de ce dossier, section « Devine la sortie ». Pour chaque extrait, de 1 à 8 :

1. écrivez votre réponse sur papier ;
2. lancez `uv run python sprints/p0_python/devine.py 1` (puis 2, 3… 8) ;
3. comptez un point par bonne réponse.

**C'est fini quand** vous avez votre score sur 8. Gardez-le pour demain, avec le piège qui vous a le plus surpris.

---

## Étape 2 · Votre première fonction : `resume()` (15 min)

**Objectif :** 4 tests verts.

**Ce qui change par rapport à Java**

| Java | Python |
| --- | --- |
| `String resume(String ref, Integer jours) {` | `def resume(reference: str, jours: int \| None) -> str:` |
| des accolades `{ }` | l'indentation : 4 espaces |
| `null` | `None` |
| `if (jours == null)` | `if jours is None:` |
| `String.format("%s : %d", ref, j)` | `f"{ref} : {j}"` |
| `j > 1 ? "s" : ""` | `"s" if j > 1 else ""` |

**Attention :** en Python, `0`, `""`, `[]` et `None` sont tous « faux ». Donc `if not jours` est vrai aussi pour 0. Pour tester l'absence, écrivez `is None`.

**Fais :** ouvrez `bases.py`, lisez la docstring de `resume` (les 4 exemples), et remplacez `raise NotImplementedError`.

**Teste :**
```
uv run pytest sprints/p0_python/test_bases.py -k resume
```

**C'est fini quand** vous voyez `4 passed`.

**Si tu bloques :** `indices/0-bases.md`, puis `corrige/bases.py`.

---

## Étape 3 · Listes et dictionnaires (20 min)

**Objectif :** les 5 autres tests de `bases.py` au vert.

**Ce qui change par rapport à Java**

| Java | Python |
| --- | --- |
| `List<String> l = new ArrayList<>();` | `l = []` |
| `Map<String, Object> m = new HashMap<>();` | `m = {}` |
| `m.get("k")` qui rend `null` | `m.get("k")` rend `None`, `m.get("k", 0)` rend `0` |
| `m.get("k")` | `m["k"]` **plante** si la clé manque (`KeyError`) |
| `for (Map a : avis) { ... }` | `for a in avis:` |
| `avis.stream().filter(...).map(...).toList()` | `[a["reference"] for a in avis if a["statut"] == "ouvert"]` |

**Fais**, dans `bases.py`, dans cet ordre :
1. `ouverts()` : une ligne, avec une compréhension de liste.
2. `par_type()` : un dictionnaire vide, une boucle, `compte.get(cle, 0) + 1`.
3. `budget_total()` (bonus) : `sum(...)` et `.get("budget", 0)`.

**Teste :**
```
uv run pytest sprints/p0_python/test_bases.py
```

**C'est fini quand** vous voyez `9 passed`.

**Si tu bloques :** `indices/0-bases.md`, puis `corrige/bases.py`.

---

## Étape 4 · Une fonction qui refuse : `lire_date()` (25 min)

**Objectif :** lire une date écrite de deux façons, et refuser tout le reste.

**Ce qui change par rapport à Java**

| Java | Python |
| --- | --- |
| `throw new IllegalArgumentException("...")` | `raise ValueError("...")` |
| `try { } catch (Exception e) { }` | `try:` … `except ValueError as e:` |
| `LocalDate.parse("2027-03-15")` | `date.fromisoformat("2027-03-15")` |
| `LocalDate.of(2027, 3, 15)` | `date(2027, 3, 15)` |
| `s.trim()` | `s.strip()` |
| `s.split(" ")` | `s.split()` (coupe sur tous les espaces) |

**Fais :** ouvrez `dates.py`, lisez la docstring. Avancez en deux temps :
1. d'abord le format ISO seul (`2027-03-15`), relancez les tests ;
2. puis « 17 décembre 2026 » et « 1er mars 2027 » avec le dictionnaire `MOIS` déjà fourni.

Bon à savoir : `date(2027, 2, 31)` lève déjà `ValueError` tout seul. Rien à faire pour le 31 février.

**Teste :**
```
uv run pytest sprints/p0_python/test_dates.py
```

**C'est fini quand** vous voyez `10 passed`.

**Si tu bloques :** `indices/1-dates.md`, puis `corrige/dates.py`.

---

## Étape 5 · Décrire une donnée avec Pydantic (25 min)

**Objectif :** une classe `Echeance` qui refuse les données invalides toute seule.

**Ce qui change par rapport à Java**

| Java | Python avec Pydantic |
| --- | --- |
| un `record` + Bean Validation (`@NotBlank`, `@Min`, `@Max`) | `class Echeance(BaseModel):` |
| `@NotBlank String reference;` | `reference: str = Field(min_length=1)` |
| `@Min(0) @Max(23) Integer heure;` | `heure: int \| None = Field(default=None, ge=0, le=23)` |
| Jackson `@JsonIgnoreProperties(ignoreUnknown = false)` | `model_config = ConfigDict(extra="forbid")` |
| un convertisseur Jackson | `@field_validator("date_limite", mode="before")` |

Pourquoi c'est important : un modèle d'IA rend du texte. Les annotations de type ne vérifient rien en Python. C'est Pydantic qui vérifie.

**Fais :** ouvrez `modeles.py`. Le commentaire liste les trois champs. Écrivez-les un par un, et relancez les tests après chacun.

**Teste :**
```
uv run pytest sprints/p0_python/test_modeles.py
```

**C'est fini quand** vous voyez `8 passed`. Puis provoquez une erreur exprès, avec une heure à 24, et lisez le message : demain, on le lira ensemble.

```
uv run python -c "from sprints.p0_python.modeles import Echeance; Echeance(reference='A', date_limite='2027-03-15', heure=24)"
```

**Si tu bloques :** `indices/2-modeles.md`, puis `corrige/modeles.py`.

---

## Étape 6 · Votre API avec FastAPI (20 min)

**Objectif :** une route `POST /echeance` qui reçoit un texte d'avis et rend son échéance validée.

**Ce qui change par rapport à Java**

| Spring Boot | FastAPI |
| --- | --- |
| `@RestController` | `app = FastAPI()` |
| `@PostMapping("/echeance")` | `@app.post("/echeance")` |
| `@RequestBody @Valid Demande d` | `def echeance(demande: Demande)` |
| `ResponseStatusException(UNPROCESSABLE_ENTITY, "...")` | `raise HTTPException(status_code=422, detail="...")` |
| Swagger à configurer | `/docs`, généré tout seul |

**Fais :** ouvrez `api.py`. Le commentaire en bas donne les trois étapes de la route.

**Teste :**
```
uv run pytest sprints/p0_python/test_api.py
```

Puis voyez-la dans le navigateur :
```
uv run uvicorn sprints.p0_python.api:app --reload
```
Ouvrez http://127.0.0.1:8000/docs, cliquez sur `POST /echeance`, puis « Try it out ». Envoyez ce texte :

`Avis d'appel d'offres national N° ORHA/AON/2027-05 (fictif). Date limite : le 1er mars 2027 à 10 heures.`

Essayez aussi un corps vide `{}`, puis un texte sans date. Vous obtenez deux refus 422. Notez pourquoi ils sont différents : on en parle demain.

**C'est fini quand** vous voyez `6 passed` et que `/docs` vous rend `2027-03-01`.

**Si tu bloques :** `indices/3-api.md`, puis `corrige/api.py`.

---

## Étape 7 · Votre classe devient un outil pour un modèle (10 min)

**Objectif :** comprendre qu'un outil d'agent, c'est une fonction plus un schéma JSON.

**Fais :** ouvrez `outil.py`. Le schéma se demande à la classe : `Echeance.model_json_schema()`. Vous n'avez qu'à l'emballer dans le dictionnaire décrit dans la docstring.

**Teste :**
```
uv run pytest sprints/p0_python/test_outil.py
```

**C'est fini quand** vous voyez `2 passed`. Lancez ensuite tout le dossier :
```
uv run pytest sprints/p0_python
```
L'objectif est `35 passed`.

**Si tu bloques :** `indices/4-outil.md`, puis `corrige/outil.py`.

---

## Bonus · Les défis (si vous avez fini)

Cinq défis plus durs, faits pour coincer : voir [`defis/README.md`](defis/README.md). Commencez par le défi 1 (8 minutes, un montant en dinars).

Pour réviser une notion, la page https://academy.shirokko.net/python reprend les bases vues de Java, avec des exercices dans le navigateur.

---

## Avant de fermer · pour demain (5 min)

Écrivez trois lignes dans votre journal :
1. ce que je sais faire maintenant ;
2. ce qui reste flou ;
3. l'exercice que je présente demain, et l'endroit où j'ai bloqué.

Puis notez votre aisance en Python, de 1 à 5. On la compare à celle de ce matin.

## Rendre votre travail (2 min)

Poussez votre code sur une branche à votre prénom, même s'il n'est pas fini. Remplacez `prenom` par le vôtre, en minuscules :

```
git checkout -b prenom
git add sprints
git commit -m "P0 : mes exercices"
git push -u origin prenom
```

**C'est fini quand** votre branche apparaît sur GitHub, dans la liste des branches du dépôt.

## Ce que vous apportez demain

1. Des tests verts : au minimum `bases.py` (`9 passed`), l'objectif est `35 passed`.
2. Votre code poussé sur votre branche.
3. Votre score à « Devinez la sortie », sur 8.
4. Vos trois lignes de journal et votre aisance de 1 à 5.
