# S1.3 · La sortie structurée

**40 min · une notion · une commande :** `uv run pytest sprints/s1_3_schema`

En D4, le modèle vous a rendu une phrase. Votre code ne sait rien faire d'une phrase : il lui faut une date, un nombre, un champ qui existe. La notion de ce sprint : on **impose une forme** à la réponse, par un schéma joint à la demande, puis on **valide** ce qui revient.

## Ce que vous saurez faire

- Joindre à une demande un schéma JSON strict, tiré d'une classe Pydantic.
- Dire les deux règles qu'un schéma strict doit respecter.
- Lire la réponse : la valider, ou la refuser avec son motif quand elle est coupée, refusée ou hors forme.

## 1. Essayer d'abord · 4 min

Vous posez trois fois la même question à un modèle : « Quel est le montant de la garantie de l'offre ? ». Il répond :

1. « La garantie de l'offre est de 45 000 USD. »
2. « Quarante-cinq mille dollars des États-Unis, ou leur équivalent. »
3. « Le montant demandé s'élève à 45 000 dollars. »

Votre code doit comparer ce montant à un seuil de 50 000 USD. Sans rien chercher, écrivez dans votre journal :

- ce que votre code devrait faire pour tirer un nombre de chacune de ces trois réponses ;
- la réponse idéale, celle que votre code lirait sans effort ;
- comment vous l'obtiendriez du modèle à chaque fois.

## 2. Petit cours · 5 min

Écrire « réponds en JSON » dans la consigne ne garantit rien : le modèle peut ajouter une phrase, oublier un champ, écrire une date à sa façon. La plupart des fournisseurs proposent mieux. Vous joignez un **schéma JSON** à la demande, dans le champ `response_format`, et le fournisseur contraint la réponse à le suivre.

**Exemple résolu.** Une classe Pydantic, puis la demande qui impose sa forme :

```python
class Piece(BaseModel):
    model_config = ConfigDict(extra="forbid")   # aucun champ inconnu

    nom: str
    pages: int | None                           # obligatoire, mais peut valoir null


demande = {
    "model": "nom-du-modele",
    "messages": [{"role": "user", "content": "Le texte à lire"}],
    "response_format": {
        "type": "json_schema",
        "json_schema": {
            "name": "Piece",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "nom": {"type": "string"},
                    "pages": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
                },
                "required": ["nom", "pages"],
                "additionalProperties": False,
            },
        },
    },
}
```

Pydantic écrit ce schéma à votre place : `Piece.model_json_schema()`. Le mode strict lui impose deux règles.

| Règle | Dans le schéma | Dans la classe |
| --- | --- | --- |
| Tous les champs sont obligatoires | Chaque champ figure dans `required` | Aucun champ n'a de valeur par défaut. Un champ que le texte peut ne pas donner se déclare `int \| None` : toujours présent, parfois `null` |
| Aucun champ inconnu | `additionalProperties` vaut `false` | `extra="forbid"` |

La réponse revient toujours sous forme de texte, dans `message.content`. `Piece.model_validate_json(texte)` en fait un objet, ou lève `ValidationError`. Avant de valider, regardez deux champs de la réponse.

| Champ | Ce qu'il dit | Quoi faire |
| --- | --- | --- |
| `finish_reason` | `stop` : la réponse est complète. `length` : elle a été coupée, le JSON est incomplet | Refuser tout ce qui n'est pas `stop` |
| `message.refusal` | Il est rempli quand le modèle refuse de répondre | Refuser, en gardant ses mots |

Deux précisions. Chaque fournisseur ne comprend qu'une partie du vocabulaire des schémas : la fonction fournie `alleger` n'en garde donc que la structure, et c'est votre validation qui vérifie le reste, comme le format exact d'une date. Et les textes `description` partent avec le schéma : le modèle les lit.

## 3. Prédire · 5 min

Ouvrez `predire.py` et lisez-le sans le lancer. Il reprend la classe `Avis` du sprint D3 et affiche quatre morceaux du schéma que Pydantic en tire. Quatre questions y sont posées en commentaire : écrivez vos réponses dans votre journal. Puis lancez :

```
uv run python sprints/s1_3_schema/predire.py
```

Regardez la première ligne : deux champs sur quatre sont obligatoires. En mode strict, un fournisseur refuserait ce schéma.

## 4. Coder · 20 min

Tout se passe dans `releve.py`, en deux temps.

1. **Écrivez `format_de_reponse` et `lire_objet`.**

   ```
   uv run pytest sprints/s1_3_schema
   ```

   Le résumé affiche `5 failed, 12 passed`. Ces cinq rouges sont attendus, et ils parlent tous de la classe : lisez leurs noms, puis passez au temps 2.

2. **Rendez la classe `Releve` stricte.** Deux retouches, annoncées en commentaire au-dessus de la classe. Tout passe.

Quand les dix-sept tests passent, comparez les deux façons de demander. Le script `essayer.py` se sert de votre classe et de vos deux fonctions. D'abord sans réseau :

```
uv run python sprints/s1_3_schema/essayer.py --fictif
```

Puis avec le vrai modèle :

```
uv run --env-file .env python sprints/s1_3_schema/essayer.py
```

Le premier appel pose une question sur l'extrait de l'avis ONFE, sans schéma. Le second envoie le même extrait avec le schéma de votre classe. Regardez le champ `bailleur` : l'extrait ne le nomme pas. Notez ce que le vrai modèle a rendu pour ce champ.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/releve.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- relisez votre réponse idéale de l'étape 1 : ressemble-t-elle à ce que le modèle vous a rendu ?

Ajoutez une phrase : que garantit le schéma, et que ne garantit-il pas ?

## 6. Vérifier · 2 min

```
uv run pytest sprints/s1_3_schema
```

La commande affiche `17 passed`.

## Points clés

- La forme s'impose dans la demande, par un schéma strict : tous les champs obligatoires, aucun champ inconnu. « Facultatif » se dit « peut valoir null ».
- La réponse se valide à la réception, toujours. Coupée, refusée ou hors forme, elle se refuse, avec son motif.
- Le schéma envoyé reste simple. Les contrôles fins vivent dans la classe et s'appliquent à la réception.
- Un objet valide n'est pas un objet vrai. Le schéma garantit la forme : rien ne dit encore que la date vient bien de l'avis.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : `modele.py` demande une sortie structurée par `response_format`, de type `json_schema`, en mode strict. Pour le relevé d'une fiche, le schéma décrit pour chaque champ un objet, ou `null` : la valeur, la pièce, la page et le passage qui la dit. Tous les champs sont dans `required`, et `additionalProperties` vaut `false`. La valeur y est une simple chaîne : c'est le code qui vérifie ensuite sa forme, une date, une heure ou un choix.

## Ce qui suit

S1.4 · La consigne séparée des données. Votre demande mêle encore deux textes : ce que vous demandez, et l'avis, que vous n'avez pas écrit.
