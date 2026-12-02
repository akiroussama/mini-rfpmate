# Mission S1 · Le module qui parle au modèle

**2 h 30 · un ticket · une commande :** `uv run pytest missions/s1_modele`

## Contexte

Vos cinq sprints tiennent chacun dans son dossier : les messages, le coût, le schéma, la consigne séparée des données, le faux modèle. Le Mini RFP Mate, lui, n'a encore aucun code qui marche : rien dans `mini_rfpmate/` ne sait appeler un modèle.

## Objectif

Une fonction `relever`, dans `mini_rfpmate/modele.py`, envoie le texte d'un avis à un modèle compatible OpenAI et rend un objet validé.

## Critères d'acceptation

Ce sont des tests : les 44 de `test_mission.py`, et un 45e que vous écrivez dans `test_a_vous.py`. La mission est finie quand ces deux commandes donnent ceci :

1. `uv run pytest missions/s1_modele` affiche `45 passed` ;
2. `uv run --env-file .env python -m mini_rfpmate` affiche, avec votre vrai modèle, la ligne `date_limite   2026-12-17, un jeudi`.

Les tests sont rangés en quatre groupes. Chacun reprend un sprint.

| Groupe de tests | Ce qui est demandé | Préparé par |
| --- | --- | --- |
| 1. La forme d'un avis relevé | Dans `mini_rfpmate/avis.py`, la classe `AvisReleve` : quatre champs obligatoires, qui peuvent chacun valoir null ; aucun autre champ ; une garantie strictement positive | D3, S1.3 |
| 2. Ce qui part vers le fournisseur | Un seul `POST`. Trois champs dans le corps, pas un de plus : `model`, `messages`, `response_format`. La consigne en `system`, les données nettoyées et encadrées en `user`. Le schéma strict de la forme, passé par la fonction fournie `alleger`. Une chaîne seule est refusée par une `TypeError`, une forme non stricte par une `ValueError`, avant tout appel | S1.1, S1.3, S1.4 |
| 3. Ce qui revient | Un objet de la forme demandée. Une réponse coupée, interrompue, refusée, vide, ou qui ne passe pas la validation, lève `ReponseInvalide` avec son motif. Une erreur HTTP remonte telle quelle. Jamais de second essai | S1.3 |
| 4. Ce qui se compte | Un `Compteur` reçoit chaque appel auquel le fournisseur a répondu, avec ses tokens, même quand la réponse est inutilisable. Une erreur HTTP ne compte pas. `cout` prend des prix par million de tokens | S1.2 |

Le faux fournisseur des tests est fourni : `mini_rfpmate/faux_modele.py`. Il garde chaque demande reçue dans `appels`, comme le vôtre en S1.5 : c'est là que les tests lisent ce que votre code a envoyé. Son paramètre `panne` lui fait jouer une réponse coupée, un refus ou une erreur HTTP.

Un ordre qui marche :

1. `AvisReleve`. Quand elle est écrite, la commande affiche `37 failed, 8 passed`.
2. Les classes `Demande` et `Compteur`.
3. `relever`, d'abord pour le cas où tout va bien : ce qui part, puis ce qui revient.
4. Les refus, puis le compteur.
5. Votre test, dans `test_a_vous.py`.
6. L'appel au vrai modèle.

## Contraintes

- **Aucune bibliothèque d'appel de modèle.** Ni `openai`, ni `langchain`. `httpx` et `pydantic` suffisent, et `pyproject.toml` ne change pas.
- **Un seul point d'appel.** Rien d'autre que `relever` ne parle au fournisseur. Les missions suivantes passeront toutes par elle.
- **La signature de `relever` ne change pas**, ni les noms que les tests importent.
- **Votre code des sprints est à vous : reprenez-le.** Vous pouvez ajouter dans `modele.py` les fonctions que vous voulez.
- **Pas d'agent de code.** Une IA peut expliquer une erreur ou relire votre code. Elle ne l'écrit pas.

## Hors périmètre

- Relancer un appel qui a échoué, ou changer de modèle après une panne.
- Lire un PDF. Cette semaine, l'avis est un fichier texte : le PDF arrive en semaine 2.
- Vérifier que la valeur relevée est vraie. C'est toute la semaine 2.
- Découper une longue pièce en paquets. C'est le défi technique.
- Régler la température, ou tout autre paramètre du modèle.

## Preuve à rendre

Une PR, ouverte jeudi soir, de votre branche `votre-prenom-s1` vers votre branche `votre-prenom`. La page d'accueil du dépôt donne les commandes. La description de la PR suit le modèle proposé par GitHub et contient :

1. cinq lignes, avec vos mots : ce que fait `relever`, dans l'ordre ;
2. la sortie de `uv run --env-file .env python -m mini_rfpmate`, copiée telle quelle ;
3. votre test, et pourquoi ce cas compte ;
4. ce qui reste flou ;
5. votre temps réel.

## Temps cible

2 h 30. Si vous dépassez 3 h 30, arrêtez-vous et écrivez à Oussama : dites où vous êtes bloqué, et joignez la sortie complète des tests.

## Essayer avec un autre texte

La commande accepte le chemin d'un fichier texte :

```
uv run --env-file .env python -m mini_rfpmate donnees/onfe-extrait.txt
```

Vous pouvez déposer vos propres textes dans `donnees/`. Seul un texte public ou inventé part vers un modèle hébergé : aucun document d'un client.

Pour voir le coût de l'appel, ajoutez à la main deux lignes à votre fichier `.env`, avec les prix de votre modèle par million de tokens :

```
MODELE_PRIX_ENTREE=
MODELE_PRIX_SORTIE=
```

Ne recopiez pas `env.exemple` par-dessus votre `.env` : vous effaceriez votre clé.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : tous les appels à un modèle passent par l'unique module `modele.py`, écrit avec `httpx`, sans bibliothèque d'appel. Il demande la sortie structurée par `response_format: json_schema, strict: true`. La classe `modele.Demande` garde la consigne et les données à part, et `modele.relever` refuse une chaîne simple par une `TypeError`. Dans la version réduite que ce document propose de reconstruire, la passerelle séparée devient « un module `modele.py` avec un budget simple », et ce commentaire l'accompagne : l'idée « un seul point d'appel » est gardée.
