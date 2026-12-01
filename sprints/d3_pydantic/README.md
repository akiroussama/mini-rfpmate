# D3 · Valider un objet avec Pydantic

**40 min · une notion · une commande :** `uv run pytest sprints/d3_pydantic`

Un modèle de langage rend du texte. Votre code, lui, a besoin d'une date, d'un nombre, d'un champ qui existe. La notion de ce sprint : une donnée venue de l'extérieur **se vérifie à l'entrée**, une fois, et le reste du code travaille sur un objet sûr.

## Ce que vous saurez faire

- Décrire une donnée attendue par une classe Pydantic : ses champs, leurs types, leurs contraintes.
- Valider un dictionnaire, et dire ce que Pydantic convertit et ce qu'il refuse.
- Transformer une erreur de validation en motifs lisibles, un par champ fautif.

## 1. Essayer d'abord · 4 min

Vous demandez à un modèle de relever quatre champs de l'avis fictif ONFE. Il vous rend ce dictionnaire :

```python
{
    "reference": "ONFE/BM/2026/AOI-03 ",
    "date_limite": "17/12/2026",
    "garantie_usd": "45 000",
    "confiance": "élevée",
}
```

Votre code doit calculer les jours restants avec la fonction du sprint D2. Sans rien chercher, listez dans votre journal tout ce qui peut mal tourner si vous utilisez ce dictionnaire tel quel.

## 2. Petit cours · 5 min

Pydantic est la bibliothèque de validation la plus utilisée en Python. On décrit la donnée attendue par une classe, puis on lui présente un dictionnaire.

```python
from datetime import date
from pydantic import BaseModel, Field, ValidationError

class Piece(BaseModel):
    nom: str = Field(min_length=1)      # un texte non vide
    pages: int = Field(gt=0)            # un entier strictement positif
    recue_le: date | None = None        # une date, facultative

piece = Piece.model_validate({"nom": "avis.pdf", "pages": "12", "recue_le": "2026-12-03"})
piece.pages      # 12, un entier
piece.recue_le   # datetime.date(2026, 12, 3), une vraie date
```

Trois choses se passent à la validation :

| Cas | Ce que fait Pydantic | Exemple |
| --- | --- | --- |
| La valeur a déjà le bon type | Il la garde | `12` pour un `int` |
| La valeur se convertit sans ambiguïté | Il la convertit | `"12"` devient `12`, `"2026-12-03"` devient une date |
| La valeur est ambiguë, absente ou hors contrainte | Il lève `ValidationError` | `"douze"`, `"03/12/2026"`, `0` pour `gt=0` |

L'erreur dit où et pourquoi. `erreur.errors()` rend une liste, avec une entrée par problème :

```python
try:
    Piece.model_validate({"nom": "", "pages": 0})
except ValidationError as erreur:
    for e in erreur.errors():
        print(e["loc"][0], "->", e["msg"])
# nom -> String should have at least 1 character
# pages -> Input should be greater than 0
```

Deux réglages utiles se déclarent dans la classe, avec `model_config = ConfigDict(...)` : `extra="forbid"` refuse un champ que la classe ne connaît pas, et `str_strip_whitespace=True` retire les espaces autour des textes. Les messages de Pydantic sont en anglais ; en semaine 2, vous écrirez vos propres motifs.

## 3. Prédire · 5 min

Ouvrez `predire.py` et lisez-le sans le lancer. Pour chacun des six dictionnaires, écrivez dans votre journal : accepté ou refusé ? Et, s'il est refusé, sur quel champ ? Puis lancez :

```
uv run python sprints/d3_pydantic/predire.py
```

Regardez le sixième essai : une pièce reçue en 2099. Sa forme est bonne, et Pydantic ne peut pas savoir qu'elle est fausse. Gardez ce cas pour l'étape 5.

## 4. Coder · 20 min

Dans `avis.py`, écrivez la classe `Avis` et les deux fonctions `lire_avis` et `motifs`. Les douze tests de `test_avis.py` disent exactement ce qui est attendu : lisez leurs noms avant d'écrire.

```
uv run pytest sprints/d3_pydantic
```

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/avis.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- relisez votre liste de l'étape 1 : quels problèmes votre classe `Avis` attrape-t-elle, et lequel lui échappe encore ?

## 6. Vérifier · 2 min

```
uv run pytest sprints/d3_pydantic
```

La commande affiche `12 passed`.

## Points clés

- On valide à l'entrée, une fois. Après `model_validate`, le reste du code travaille sur des types sûrs.
- Pydantic convertit ce qui est sans ambiguïté et refuse le reste. `"17/12/2026"` est refusé : est-ce le 17 décembre, ou une faute de frappe ?
- Une erreur de validation nomme le champ et la raison. On peut donc refuser une donnée en disant pourquoi.
- Un objet valide n'est pas un objet vrai. Pydantic vérifie la forme : rien ne dit encore que la date vient bien de l'avis.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : le modèle doit répondre dans un JSON imposé par un schéma strict, puis le code vérifie chaque valeur avant qu'elle compte. Une proposition qui ne passe pas la vérification n'est pas jetée : elle est gardée « écartée, avec son motif ».

## Ce qui suit

D4 · Appeler un modèle par HTTP. Puis, en semaine 1, une classe comme `Avis` deviendra le schéma que vous imposerez au modèle. En semaine 2, vous vérifierez que chaque valeur est bien écrite dans le document.
