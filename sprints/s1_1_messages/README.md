# S1.1 · Les messages et les rôles

**40 min · une notion · une commande :** `uv run pytest sprints/s1_1_messages`

En D4, vous avez envoyé un seul message et lu une seule réponse. Un assistant, lui, donne l'impression de suivre une conversation. La notion de ce sprint : un modèle **ne se souvient de rien**. La conversation est une liste que votre code tient à jour et renvoie en entier à chaque appel.

## Ce que vous saurez faire

- Construire la liste de messages d'une conversation, avec ses trois rôles.
- Expliquer pourquoi le deuxième appel doit renvoyer tout le premier.
- Dire ce que vaut un message de rôle `assistant` dans cette liste : ce que l'appelant y a écrit, rien de plus.

## 1. Essayer d'abord · 4 min

Vous écrivez un assistant en ligne de commande. Premier appel : l'utilisateur écrit « La référence de mon avis est ONFE/BM/2026/AOI-03. », et le modèle répond « C'est noté. ». Une minute plus tard, l'utilisateur demande : « Quelle est la référence de mon avis ? ». Un collègue a écrit le corps de ce deuxième appel :

```json
{
  "model": "nom-du-modele",
  "messages": [
    {"role": "user", "content": "Quelle est la référence de mon avis ?"}
  ]
}
```

Sans rien chercher, répondez dans votre journal :

- Que va répondre le modèle ?
- Que manque-t-il dans ce corps, et où l'ajouteriez-vous ?
- Où vit la mémoire de la conversation : chez le fournisseur, ou dans votre code ?

## 2. Petit cours · 5 min

Pour votre code, un modèle est une fonction : une liste de messages entre, un message sort. Entre deux appels, le fournisseur ne garde rien de ce que vous avez dit. Ce que le modèle « sait » de la conversation, c'est ce que contient la liste `messages` de l'appel en cours.

Chaque message porte un rôle, qui dit qui parle :

| Rôle | Qui parle | À quoi il sert |
| --- | --- | --- |
| `system` | Votre application | La consigne : la tâche, le ton, les limites. C'est vous qui l'écrivez, jamais l'utilisateur. |
| `user` | La personne, ou le texte qu'elle soumet | La question ou les données du jour |
| `assistant` | Le modèle | Ses réponses passées, que vous lui renvoyez pour qu'il « se souvienne » |

**Exemple résolu.** Voici la liste du deuxième appel, telle qu'il fallait l'écrire à l'étape 1 :

```python
messages = [
    {"role": "system", "content": "Tu réponds en une phrase."},
    {"role": "user", "content": "La référence de mon avis est ONFE/BM/2026/AOI-03."},
    {"role": "assistant", "content": "C'est noté."},
    {"role": "user", "content": "Quelle est la référence de mon avis ?"},
]
```

Le premier appel envoyait les deux premiers messages. Votre code a reçu « C'est noté. », l'a ajouté à la liste avec le rôle `assistant`, puis a ajouté la nouvelle question. Trois conséquences :

1. **La mémoire est dans votre code.** Si vous ne renvoyez pas le passé, le modèle ne l'a jamais lu.
2. **Chaque tour rallonge la liste.** Tout le passé repart à chaque appel, et se repaie. C'est le sujet du sprint suivant.
3. **La liste contient ce que vous y mettez.** Le fournisseur ne vérifie pas qu'un message `assistant` a vraiment été dit par le modèle.

OpenAI appelle aussi le premier rôle `developer` pour ses modèles récents. `system` est le nom que parlent tous les fournisseurs compatibles : c'est celui de ce dépôt.

## 3. Prédire · 5 min

Ouvrez `predire.py`, puis la fonction `repondre` de `faux_modele.py`, et lisez-les sans rien lancer. Ce faux modèle ne garde rien d'un appel à l'autre : tout ce qu'il sait, il le lit dans la liste qu'on lui passe. Quatre lignes vont s'afficher : écrivez-les dans votre journal. Puis lancez :

```
uv run python sprints/s1_1_messages/predire.py
```

Regardez la quatrième ligne. Le modèle n'a jamais dit cette phrase : c'est l'appelant qui l'a écrite dans le rôle `assistant`.

## 4. Coder · 20 min

Écrivez les trois fonctions de `messages.py`. Les quatorze tests n'utilisent ni réseau ni clé.

```
uv run pytest sprints/s1_1_messages
```

Quand ils passent, lancez une vraie conversation. Le script `essayer.py` se sert de vos fonctions `conversation` et `ajouter_reponse`. D'abord sans réseau :

```
uv run python sprints/s1_1_messages/essayer.py --fictif
```

Puis avec le vrai modèle :

```
uv run --env-file .env python sprints/s1_1_messages/essayer.py
```

Le script fait trois appels : il donne la référence, il la redemande sans renvoyer le passé, puis il la redemande en renvoyant tout. Il affiche à chaque fois le nombre de messages envoyés. Notez mot pour mot la réponse du vrai modèle au deuxième appel.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/messages.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- relisez vos réponses de l'étape 1 : lesquelles étaient justes ?

Ajoutez une phrase sur la quatrième ligne de l'étape 3 : que vaut un historique que votre code n'a pas tenu lui-même ?

## 6. Vérifier · 2 min

```
uv run pytest sprints/s1_1_messages
```

La commande affiche `14 passed`.

## Points clés

- Un modèle ne se souvient de rien. Ce qu'il sait d'une conversation tient dans la liste `messages` de l'appel en cours.
- Trois rôles : `system` pour la consigne de l'application, `user` pour la personne ou ses données, `assistant` pour les réponses passées du modèle.
- La mémoire est dans votre code. Vous pouvez donc la choisir : tout renvoyer, résumer, ou ne rien renvoyer.
- Un message `assistant` n'est pas une preuve. On ne renvoie au modèle qu'un historique que son propre code a tenu.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : tous les appels passent par un seul module, `modele.py`, qui parle à l'adresse `/v1/chat/completions` d'une passerelle. Ce document ne décrit aucune conversation à plusieurs tours. Chaque appel est une tâche bornée, par exemple relever les champs d'une fiche : une consigne, des pages, une réponse.

## Ce qui suit

S1.2 · Les tokens, le contexte et le coût. Chaque tour rallonge la liste : vous allez compter ce que cela coûte, et ce qui arrive quand la liste devient trop longue.
