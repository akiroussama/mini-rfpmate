# Défi S1 technique · Les paquets

**1 h 30 · un sujet à vous · une commande :** `uv run pytest defis/s1_technique_paquets`

## Contexte

Votre fonction `relever` envoie un texte en une seule demande. L'extrait de l'avis ONFE fait trois lignes. Un vrai dossier fait des centaines de pages : il ne tient pas dans une demande, et tout ce qui part se paie.

## Objectif

Un document de 40 pages part en plusieurs demandes, par paquets de 30 000 caractères au plus. Vous savez dire, avant l'envoi puis après, ce que chaque appel consomme et ce qu'il coûte.

## Ce que vous faites

1. **Écrire `decouper` et `estimer`**, dans `paquets.py`. Les règles sont dans la documentation de `decouper`, et les 18 tests les vérifient :

   ```
   uv run pytest defis/s1_technique_paquets
   ```

2. **Répéter sans réseau.** La commande découpe le document d'essai de `document.py`, puis fait un appel par paquet avec votre fonction `relever` :

   ```
   uv run python -m defis.s1_technique_paquets.mesurer --fictif
   ```

3. **Mesurer avec le vrai modèle.** Sept appels, environ 39 000 tokens en entrée au total :

   ```
   uv run --env-file .env python -m defis.s1_technique_paquets.mesurer
   ```

4. **Remplir `resultats.md`** : le tableau, puis vos réponses aux quatre questions.

## Contraintes

- Le seuil est celui de la vraie app : 30 000 caractères par paquet.
- `decouper` ne perd rien, n'ajoute rien et garde l'ordre des pages. Les tests le vérifient sur le document entier.
- Pas d'agent de code. Une IA peut expliquer une erreur ou relire votre code.
- La mission passe avant : ce défi se sert de votre fonction `relever`.

## Hors périmètre

- Fusionner les sept relevés en un seul. Vous pouvez y réfléchir : c'est la quatrième question de `resultats.md`.
- Découper par le sens, en passages. C'est la semaine 3.

## Preuve à rendre

Dans la même PR que la mission : `paquets.py`, ses tests verts, et `resultats.md` rempli.

## Ce que vous enseignez vendredi

Dix minutes, à l'autre, sans diapositive : votre écran suffit.

- La règle de découpage, sur un exemple de trois pages.
- Un nombre : ce que coûte la lecture de ce document, et ce que cela donnerait pour cent dossiers.
- Un piège que vous avez trouvé. Par exemple : que devient une phrase quand la coupe tombe au milieu ?

La semaine prochaine, le 1 to 1 de l'autre contient une question sur votre défi.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : l'étape qui relève les champs envoie les pages lues « par paquets de 30 000 caractères au plus, 12 demandes au plus, 480 s au plus pour l'étape ». Ce document ne dit pas comment une page plus longue que le seuil est coupée : la règle de ce défi est un choix du kit.
