# Défi S1 métier · Dix fois la même demande

**1 h 30 · un sujet à vous · une commande :** `uv run python -m defis.s1_metier_dix_fois.dix_fois --fictif`

## Contexte

Votre fonction `relever` rend un objet validé. Un utilisateur, lui, croit ce qu'il lit à l'écran. Avant de lui montrer une réponse, il faut savoir une chose : si on repose dix fois la même question, obtient-on dix fois la même réponse ?

## Objectif

Vous mesurez ce qui change d'une réponse à l'autre, avec deux réglages : le texte libre et la sortie structurée. Vous en tirez une règle sur ce qu'on peut montrer à un utilisateur.

## Ce que vous faites

1. **Répéter sans réseau.** Le faux modèle de la répétition change de phrase à chaque appel :

   ```
   uv run python -m defis.s1_metier_dix_fois.dix_fois --fictif
   ```

   La commande écrit `feuille-fictif.md` dans ce dossier. Trois de ses dix réponses libres ont un défaut placé exprès : une erreur, un oubli, un ajout. Trouvez-les en comparant chaque réponse à `donnees/onfe-extrait.txt`. Les nombres de cette répétition ne disent rien d'un vrai modèle : elle sert à apprendre l'outil.

2. **Mesurer avec le vrai modèle.** Vingt appels courts :

   ```
   uv run --env-file .env python -m defis.s1_metier_dix_fois.dix_fois
   ```

   La commande écrit `feuille-vrai.md`. Elle ne la remplace jamais : pour refaire une mesure, renommez d'abord la feuille.

3. **Annoter la feuille.** Pour chaque réponse libre : la date est-elle juste, l'heure est-elle juste, la réponse ajoute-t-elle quelque chose que l'extrait ne dit pas ? Seul l'extrait fait foi, pas ce que vous savez par ailleurs.

4. **Compter, conclure, préparer vendredi** : les trois dernières sections de la feuille.

5. **Facultatif : un troisième réglage.** La même question en texte libre, avec une température de 0 :

   ```
   uv run --env-file .env python -m defis.s1_metier_dix_fois.dix_fois --temperature 0
   ```

   Certains modèles refusent ce réglage. La commande le note, et ce refus est un résultat.

## Contraintes

- Vous annotez à la main. Ne demandez pas à une IA de juger les réponses à votre place : ce jugement est le défi.
- Seul l'extrait de l'avis fictif ONFE part vers le modèle.
- La mission passe avant : ce défi se sert de votre fonction `relever`.

## Hors périmètre

- Écrire du code. La commande est fournie.
- Expliquer pourquoi un modèle varie : vous mesurez d'abord. Les raisons viennent au cours.
- Comparer plusieurs modèles. Un seul suffit.

## Preuve à rendre

Dans la même PR que la mission : `feuille-vrai.md`, annotée et conclue.

## Ce que vous enseignez vendredi

Dix minutes, à l'autre, sans diapositive : votre feuille suffit.

- Votre constat, en une phrase.
- Un nombre : sur dix réponses libres, combien un code peut-il lire sans rien deviner ?
- La réponse la plus trompeuse que vous avez trouvée : celle qu'un lecteur pressé aurait crue.

La semaine prochaine, le 1 to 1 de l'autre contient une question sur votre défi.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : la sortie structurée est demandée par `response_format: json_schema, strict: true`, et chaque sortie du modèle est vérifiée par du code avant de compter. Même vérifiée, elle reste une proposition : une personne la reprend ou non.

Votre feuille annotée est un premier jeu d'essai : des réponses réelles, avec un jugement humain en face de chacune. La maîtrise 4 en fera une mesure.
