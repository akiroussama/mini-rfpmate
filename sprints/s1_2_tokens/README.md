# S1.2 · Les tokens, le contexte et le coût

**40 min · une notion · une commande :** `uv run pytest sprints/s1_2_tokens`

Au sprint précédent, chaque tour rallongeait la liste de messages. Cette liste a un prix et une taille maximale. La notion de ce sprint : un modèle se paie **au token**, à l'entrée comme à la sortie, et tout ce que vous envoyez se repaie à chaque appel.

## Ce que vous saurez faire

- Lire le champ `usage` d'une réponse, et calculer le coût d'un appel à partir des prix du modèle.
- Calculer ce qu'une conversation fait payer quand chaque appel renvoie tout le passé.
- Dire si un texte tient dans la fenêtre de contexte d'un modèle, avant de l'envoyer.

## 1. Essayer d'abord · 4 min

Une équipe pose des questions à un assistant sur un cahier des charges. Le cahier pèse 120 000 tokens. À chaque question, l'application envoie le cahier entier, puis la question, et le modèle rend 300 tokens. Les prix du modèle, inventés pour l'exercice : 2 € par million de tokens envoyés, 8 € par million de tokens rendus. L'équipe pose 40 questions par jour, 22 jours par mois.

Sans outil, estimez dans votre journal :

- le coût d'une question ;
- la facture du mois ;
- ce qui arrive le jour où le cahier pèse 300 000 tokens, si le modèle n'en accepte que 128 000 par appel.

## 2. Petit cours · 5 min

Un modèle ne lit ni des caractères ni des mots : il lit et écrit des **tokens**, des morceaux de mots. Ordre de grandeur : un token pour trois à quatre caractères. Le découpage dépend du modèle et de la langue, donc avant l'appel on ne peut qu'estimer. Après l'appel, le fournisseur donne le compte juste dans le champ `usage`, que vous avez vu en D4 :

| Champ de `usage` | Ce qu'il compte |
| --- | --- |
| `prompt_tokens` | Tout ce que vous avez envoyé : la consigne, le passé, le document, la question |
| `completion_tokens` | Tout ce que le modèle a écrit. Certains modèles « réfléchissent » avant de répondre : ces tokens sont comptés ici, sans apparaître dans la réponse |
| `total_tokens` | La somme des deux |

Le fournisseur facture au token, à deux prix : un pour l'entrée, un autre, plus élevé, pour la sortie. Ces prix s'affichent par million de tokens.

**Exemple résolu**, avec les prix de l'étape 1 :

```python
usage = {"prompt_tokens": 1200, "completion_tokens": 150, "total_tokens": 1350}

entree = usage["prompt_tokens"] * 2.00 / 1_000_000       # 0,0024 €
sortie = usage["completion_tokens"] * 8.00 / 1_000_000   # 0,0012 €
cout = entree + sortie                                   # 0,0036 €
```

Deux limites s'ajoutent au prix :

- **La fenêtre de contexte.** Un modèle traite un nombre maximal de tokens par appel, entrée et sortie comprises. Au-delà, le fournisseur refuse l'appel.
- **L'attention.** Plus le contexte est long, moins le modèle retrouve sûrement une information qui s'y trouve.

Enfin, tout ce que vous envoyez quitte votre poste. Envoyer moins, c'est donc payer moins, obtenir une réponse plus sûre et exposer moins de données.

## 3. Prédire · 5 min

Ouvrez `predire.py`, puis les fonctions `compter` et `tokens_d_entree` de `faux_modele.py`, et lisez-les sans rien lancer. Ce faux modèle compte un token pour quatre caractères. Quatre nombres vont s'afficher : écrivez-les dans votre journal. Puis lancez :

```
uv run python sprints/s1_2_tokens/predire.py
```

Comparez le quatrième nombre à la taille des trois questions réunies.

## 4. Coder · 20 min

Écrivez les quatre fonctions de `cout.py`. Les seize tests n'utilisent ni réseau ni clé.

```
uv run pytest sprints/s1_2_tokens
```

Quand ils passent, mesurez un vrai appel. Le script `essayer.py` se sert de vos fonctions `estimer_tokens` et `cout_appel`. D'abord sans réseau :

```
uv run python sprints/s1_2_tokens/essayer.py --fictif
```

Puis avec le vrai modèle :

```
uv run --env-file .env python sprints/s1_2_tokens/essayer.py
```

Le script fait deux appels : l'extrait de l'avis ONFE avec une question, puis l'extrait répété dix fois avec la même question. Pour chacun, il affiche votre estimation, le compte du fournisseur et le coût. Sans autre précision, il calcule avec des prix d'exemple. Pour les prix de votre modèle, lisez-les sur la page de tarifs de votre fournisseur, puis donnez-les dans l'ordre, l'entrée puis la sortie :

```
uv run --env-file .env python sprints/s1_2_tokens/essayer.py 2.00 8.00
```

Notez dans votre journal l'écart entre votre estimation et le compte du fournisseur.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/cout.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- refaites le calcul de l'étape 1 avec votre fonction `cout_appel` : de combien étiez-vous loin ?

Ajoutez une phrase : si l'application n'envoyait que les trois passages utiles du cahier, soit 1 500 tokens, que deviendrait la facture du mois ?

## 6. Vérifier · 2 min

```
uv run pytest sprints/s1_2_tokens
```

La commande affiche `16 passed`.

## Points clés

- Un modèle se paie au token, à deux prix : l'entrée, et la sortie, plus chère.
- Tout ce qui part se repaie à chaque appel : la consigne, le passé, le document. C'est le texte envoyé qui pèse, rarement la question.
- La fenêtre de contexte borne un appel, entrée et sortie comprises. Bien avant cette limite, un long contexte noie le passage utile.
- On estime avant, on mesure après : seul `usage` fait foi. Un plafond de dépense se pose avant le premier appel, pas après la facture.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : le relevé des champs envoie les pages par paquets de 30 000 caractères au plus, en 12 demandes au plus. La passerelle applique des plafonds par fournisseur, en appels, en tokens et en euros, par jour et par mois. Elle calcule le coût de chaque appel et le renvoie dans un en-tête de la réponse. Un piège noté par l'équipe : 36 € dépensés en une journée, par une clé utilisée hors du serveur.

## Ce qui suit

S1.3 · La sortie structurée. Vous savez ce qu'un appel coûte. Reste à obtenir une réponse que votre code peut utiliser : un objet, pas une phrase.
