# D4 · Appeler un modèle par HTTP

**40 min · une notion · une commande :** `uv run pytest sprints/d4_appel`

Derrière chaque assistant, chaque agent et chaque bibliothèque d'IA, il y a la même chose : une requête HTTP qui part, un JSON qui revient. La notion de ce sprint : un modèle est **une API HTTP comme une autre**. Vous allez écrire l'appel à la main, sans bibliothèque spécialisée.

## Ce que vous saurez faire

- Construire la requête qu'attend un fournisseur compatible OpenAI : l'adresse, la clé, le corps.
- Lire la réponse : où est le texte, où sont les tokens, que faire d'une erreur.
- Tester cet appel sans réseau et sans clé, puis le lancer pour de vrai.

## 1. Essayer d'abord · 4 min

Voici la réponse brute d'un modèle à la question « Quelle est la date limite de cet avis ? ».

```json
{
  "id": "chatcmpl-0001",
  "object": "chat.completion",
  "model": "petit-modele",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "La date limite est le jeudi 17 décembre 2026 à 11 heures, heure de Tunis."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {"prompt_tokens": 71, "completion_tokens": 22, "total_tokens": 93}
}
```

Sans documentation, répondez dans votre journal :

- Quel chemin mène au texte de la réponse ?
- Que comptent, à votre avis, les trois nombres de `usage` ?
- Que devrait faire votre code si la liste `choices` revenait vide ?

## 2. Petit cours · 5 min

Appeler un modèle, c'est envoyer une requête `POST` et lire du JSON.

| Partie de la requête | Contenu |
| --- | --- |
| L'adresse | L'adresse du fournisseur, suivie de `/chat/completions` |
| L'en-tête `Authorization` | Le mot `Bearer`, un espace, puis votre clé |
| Le corps, en JSON | `model` : le nom du modèle. `messages` : la conversation, une liste de messages qui ont chacun un `role` et un `content`. |

**Exemple résolu**, avec `httpx`, la bibliothèque HTTP du projet :

```python
import httpx

client = httpx.Client(timeout=60)
reponse = client.post(
    "https://api.openai.com/v1/chat/completions",
    headers={"Authorization": "Bearer VOTRE_CLE"},
    json={
        "model": "nom-du-modele",
        "messages": [{"role": "user", "content": "Bonjour"}],
    },
)
reponse.raise_for_status()
print(reponse.json()["choices"][0]["message"]["content"])
```

Le fournisseur répond par un code HTTP :

| Code | Sens | Quoi faire |
| --- | --- | --- |
| 200 | La réponse est là | La lire dans `choices` |
| 401 | Clé absente ou refusée | Vérifier `MODELE_CLE` |
| 404 | Adresse ou modèle inconnu | Vérifier `MODELE_URL` et `MODELE_NOM` |
| 429 | Trop de demandes, ou plafond de dépense atteint | Attendre, puis prévenir |
| 500 et plus | Panne chez le fournisseur | Réessayer plus tard |

Ce format, « chat completions », vient d'OpenAI, et la plupart des fournisseurs le parlent. C'est ce qu'on appelle une API « compatible OpenAI » : changer de fournisseur revient à changer l'adresse, le nom du modèle et la clé. Ces trois valeurs ne s'écrivent jamais dans le code : elles arrivent par l'environnement, depuis le fichier `.env`.

## 3. Prédire · 5 min

Ouvrez `predire.py`, puis `faux_modele.py`, et lisez-les sans rien lancer. Le faux modèle répond comme un fournisseur, mais aucune requête ne sort de votre poste. Quatre lignes vont s'afficher : écrivez-les dans votre journal. Puis lancez :

```
uv run python sprints/d4_appel/predire.py
```

## 4. Coder · 20 min

Écrivez les trois fonctions de `appel.py`. Les six tests n'utilisent ni réseau ni clé.

```
uv run pytest sprints/d4_appel
```

Quand ils passent, lancez votre premier appel. Le script `parler.py` se sert de votre fonction `demander`. D'abord sans réseau et sans clé :

```
uv run python sprints/d4_appel/parler.py --fictif
```

Le faux modèle répond. La première ligne affichée dit toujours qui répond : le faux modèle ou le vrai.

Passez au vrai modèle. Créez le fichier `.env`, une seule fois :

```
cp env.exemple .env
```

Dans l'invite de commandes classique de Windows, la commande est `copy env.exemple .env`. Si le fichier `.env` existe déjà, ne refaites pas cette copie : elle effacerait votre clé. Ouvrez `.env`, remplissez ses trois lignes avec ce qu'Oussama vous a donné, puis lancez :

```
uv run --env-file .env python sprints/d4_appel/parler.py
```

Un vrai modèle lit un extrait de l'avis ONFE et vous donne sa date limite. Deux pannes courantes : si `uv` répond `No environment file found`, le fichier `.env` n'existe pas encore ; si la première ligne annonce encore le faux modèle, une des trois lignes de `.env` est vide.

Posez ensuite deux questions sur le même extrait :

```
uv run --env-file .env python sprints/d4_appel/parler.py "Quel est le montant de la garantie ?"
uv run --env-file .env python sprints/d4_appel/parler.py "Quel est le budget de ce marché ?"
```

La réponse à la première est dans l'extrait. Celle de la seconde n'y est pas : notez mot pour mot ce que le modèle répond.

Si vous n'avez pas encore votre clé, arrêtez-vous au faux modèle et reprenez ici dès que vous l'avez.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/appel.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- relisez vos réponses de l'étape 1 : lesquelles étaient justes ?

Ajoutez les deux réponses du vrai modèle, mot pour mot : vous les montrerez vendredi. Celle sur le budget ouvre la semaine 2.

## 6. Vérifier · 2 min

```
uv run pytest sprints/d4_appel
uv run pytest sprints/d1_poste sprints/d2_test sprints/d3_pydantic sprints/d4_appel
```

La première commande affiche `6 passed`. La seconde lance les quatre sprints du démarrage : `34 passed`. Le démarrage est fini.

## Points clés

- Un appel à un modèle est une requête HTTP : une adresse, une clé, un JSON. Aucune bibliothèque spécialisée n'est nécessaire.
- Le modèle ne se souvient de rien. Chaque appel envoie toute la conversation dans `messages`.
- La clé ne s'écrit ni dans le code ni dans Git. Elle arrive par l'environnement.
- Les tests ne parlent jamais au vrai modèle. Ils reçoivent un faux, qui rend toujours la même réponse : ils sont rapides, gratuits et rejouables.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : le code métier ne connaît qu'un module, `modele.py`, qui appelle les modèles avec son propre client `httpx`. LangChain n'est pas utilisé dans le code. Les clés sont détenues par une passerelle maison, compatible OpenAI. L'adresse, le nom du modèle et la clé arrivent par trois variables d'environnement, comme ici. Quand rien n'est configuré, et dans tous les tests, un faux modèle déterministe répond.

## Ce qui suit

Vendredi, vous montrez votre appel. Lundi 7 décembre, la semaine 1 s'ouvre sur une question : pourquoi écrire cet appel à la main plutôt qu'avec une bibliothèque comme LangChain ? Puis viennent les rôles, les tokens, le coût et la sortie structurée.
