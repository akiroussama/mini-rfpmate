# Mini RFP Mate

Le dépôt de la cohorte pilote. Vous y reconstruisez RFP Mate en petit, une maîtrise par semaine. Tout se passe ici : les sprints, les missions, les défis et votre journal.

| Où vous en êtes | Allez à |
| --- | --- |
| Vous arrivez, ou vous finissez les quatre sprints du démarrage | [Récupérer le dépôt](#récupérer-le-dépôt), puis [Le démarrage](#le-démarrage--2-au-4-décembre) |
| Vous commencez la semaine 1 | [La semaine 1](#la-semaine-1--parler-à-un-modèle--7-au-11-décembre) |
| Vous suivez le parcours accéléré, une quête par jour | La page des quêtes : https://academy.shirokko.net/quetes. Elle dit, étape par étape, quoi faire dans ce dépôt. |

## Récupérer le dépôt

Vous avez reçu une invitation GitHub pour ce dépôt privé. Acceptez-la, puis clonez le dépôt et entrez dans son dossier :

```
git clone https://github.com/akiroussama/mini-rfpmate.git
cd mini-rfpmate
```

Vérifiez que vous êtes au bon endroit : `git remote -v` affiche l'adresse ci-dessus. Toutes les commandes de ce dépôt se lancent depuis ce dossier.

Si vous avez reçu le kit dans une archive ZIP, travaillez dans le dossier décompressé. Sautez alors la section « Votre branche », et envoyez à Oussama votre journal et vos quatre fichiers d'exercice avant le call de vendredi.

## Démarrer en trois commandes

1. **Installer `uv`**, l'outil qui installe Python et les bibliothèques du projet.

   Sous Windows, dans PowerShell :

   ```
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Sous macOS ou Linux :

   ```
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Fermez le terminal, rouvrez-le, puis vérifiez : `uv --version`. Si `uv` reste introuvable, fermez aussi votre éditeur : un terminal ouvert dans VS Code garde l'ancienne configuration tant que VS Code n'est pas relancé.

2. **Préparer le projet.** Dans le dossier du dépôt :

   ```
   uv sync
   ```

   Cette commande installe Python 3.14 et les bibliothèques dans un dossier `.venv`, propre au projet. Rien ne change ailleurs sur votre poste.

3. **Lancer vos premiers tests.**

   ```
   uv run pytest sprints/d1_poste
   ```

   Ils échouent tous : c'est normal. Le premier sprint consiste à les faire passer.

Si une de ces commandes bloque, n'insistez pas plus de dix minutes. Écrivez à Oussama, avec le message d'erreur complet.

## Le démarrage · 2 au 4 décembre

| Jour | Ce que vous faites | Durée |
| --- | --- | --- |
| Mercredi 2 décembre | La séance d'ouverture : le parcours, ce que vous construisez, la méthode. Le soir, seul : les étapes 1 et 2 de « Démarrer en trois commandes » (installer `uv`, cloner, `uv sync`, `uv --version`), et rien d'autre. Envoyez à Oussama une capture de la fin de `uv sync`, ou l'erreur exacte | 1 h de call, puis 20 à 30 min seul |
| Jeudi 3 décembre | D'abord, seul et avant tout sprint : le test de départ, reçu et rendu par message. Puis, pendant le call : la séance [P0 · Python pour l'agentique](sprints/p0_python/README.md), en direct. Le soir ou vendredi matin, seuls : D1 et D2 | 30 min seul, 1 h 30 de call, puis D1 et D2 seuls |
| Vendredi 4 décembre | Pendant le call : les sprints D3 et D4, en direct, et chacun fait répondre un modèle. Vous rapportez ce que vous avez observé entre le faux modèle et le vrai. Ensuite, vous envoyez votre premier bilan écrit | le call, puis 20 min seul |

| Sprint | La notion | Sa commande |
| --- | --- | --- |
| [D1 · Préparer son poste avec uv](sprints/d1_poste/README.md) | Un projet Python reproductible | `uv run pytest sprints/d1_poste` |
| [D2 · Lire un test qui échoue](sprints/d2_test/README.md) | Un test est une exigence qui s'exécute | `uv run pytest sprints/d2_test` |
| [D3 · Valider un objet avec Pydantic](sprints/d3_pydantic/README.md) | Une donnée se vérifie à l'entrée | `uv run pytest sprints/d3_pydantic` |
| [D4 · Appeler un modèle par HTTP](sprints/d4_appel/README.md) | Un modèle est une API HTTP | `uv run pytest sprints/d4_appel` |

Chaque sprint a sa page : le `README.md` de son dossier. Suivez-y les six étapes, dans l'ordre. Jeudi, le call est la séance Python P0 ; D1 et D2 se font seuls ensuite, D3 et D4 pendant le call de vendredi. Finissez seul ce qui reste. Le démarrage est fini quand cette commande affiche `34 passed` :

```
uv run pytest sprints/d1_poste sprints/d2_test sprints/d3_pydantic sprints/d4_appel
```

## La semaine 1 · Parler à un modèle · 7 au 11 décembre

La première maîtrise. Vendredi, votre module `mini_rfpmate/modele.py` rend un objet validé à partir du texte d'un avis, et ses tests passent sans réseau.

### Récupérer le kit de la semaine

Le kit arrive sur la branche `main`. Vérifiez d'abord que tout votre travail est commité : `git status` ne doit rien signaler. Puis, depuis votre branche :

```
git switch votre-prenom
git fetch origin
git merge --no-edit origin/main
git push -u origin votre-prenom
uv sync
```

La quatrième commande pousse votre branche avec le kit. Sans elle, votre PR de jeudi afficherait tout le kit comme si vous l'aviez écrit.

Créez ensuite la branche de la semaine, où vous travaillerez jusqu'à vendredi :

```
git switch -c votre-prenom-s1
```

Vérifiez l'arrivée du kit :

```
uv run pytest
```

La commande compte 197 tests : les 34 du démarrage et les 35 de la séance Python, verts si vous les avez finis, et les 128 de la semaine, rouges. C'est normal.

Si la fusion signale un conflit, n'insistez pas : écrivez à Oussama, avec le message complet.

Si vous travaillez depuis une archive ZIP, dites-le à Oussama avant lundi : la PR de jeudi demande le dépôt Git.

### La semaine, jour par jour

| Jour | Le call | Ce que vous faites seul | Temps seul |
| --- | --- | --- | --- |
| Lundi 7 décembre | Cours, 45 min | Les sprints S1.1 et S1.2 | 1 h 20 |
| Mardi 8 décembre | 1 to 1, 15 min, avec l'un de vous | Les sprints S1.3 et S1.4 | 1 h 20 |
| Mercredi 9 décembre | Cours, 45 min | Le sprint S1.5, puis le début de la mission | 1 h 40 |
| Jeudi 10 décembre | 1 to 1, 15 min, avec l'autre | La fin de la mission, votre défi, votre PR, la relecture de la PR de l'autre | 3 h 20 |
| Vendredi 11 décembre | Présentation, 45 min : chacun montre sa mission et enseigne son défi à l'autre. Puis le point de contrôle de la démo : votre objet validé sur l'avis ONFE avec le faux modèle, puis le même appel chez votre fournisseur | Après le call : votre bilan écrit, envoyé à Oussama | 20 min |

La répartition par jour est indicative. Une seule échéance compte : la PR ouverte le jeudi soir. Cette semaine, le 1 to 1 vous rend le résultat de votre test de départ. La première validation d'une maîtrise a lieu en semaine 2.

### Les cinq sprints

| Sprint | La notion | Sa commande |
| --- | --- | --- |
| [S1.1 · Les messages et les rôles](sprints/s1_1_messages/README.md) | Un modèle ne se souvient de rien | `uv run pytest sprints/s1_1_messages` |
| [S1.2 · Les tokens, le contexte et le coût](sprints/s1_2_tokens/README.md) | Tout ce qui part se compte et se paie | `uv run pytest sprints/s1_2_tokens` |
| [S1.3 · La sortie structurée par schéma](sprints/s1_3_schema/README.md) | Un objet validé, pas une phrase | `uv run pytest sprints/s1_3_schema` |
| [S1.4 · La consigne séparée des données](sprints/s1_4_consigne/README.md) | Ce qu'on lit dans un document n'est pas un ordre | `uv run pytest sprints/s1_4_consigne` |
| [S1.5 · Le faux modèle déterministe](sprints/s1_5_faux_modele/README.md) | Un test rend le même verdict tant que le code ne change pas | `uv run pytest sprints/s1_5_faux_modele` |

Écrivez votre journal de la semaine dans un nouveau fichier : `journal/marwan-s1.md` ou `journal/emin-s1.md`.

### La mission, le défi, la carte

| Quoi | Où | Durée |
| --- | --- | --- |
| La mission, la même pour les deux : le module qui parle au modèle | [missions/s1_modele](missions/s1_modele/README.md) | 2 h 30 |
| Votre défi, différent pour chacun, à enseigner à l'autre vendredi | [defis](defis/README.md) | 1 h 30 |
| La carte facultative : un modèle sur votre poste, avec Ollama | [cartes/s1_ollama.md](cartes/s1_ollama.md) | 20 min |

### Jeudi soir : ouvrir votre PR

Poussez la branche de la semaine :

```
git add .
git commit -m "S1 : la mission et mon défi"
git push -u origin votre-prenom-s1
```

Sur GitHub, ouvrez une « pull request ». **Changez la base** : GitHub propose `main`, choisissez votre branche `votre-prenom`. La PR va donc de `votre-prenom-s1` vers `votre-prenom`. Remplissez le modèle de description qui s'affiche.

### Avant vendredi : relire la PR de l'autre

Récupérez son code, lancez ses tests, puis revenez sur votre branche :

```
git fetch origin
git switch --detach origin/son-prenom-s1
uv run pytest missions/s1_modele
git switch votre-prenom-s1
```

Répondez à trois questions, en commentaire de sa PR :

1. Est-ce que ça tourne chez moi ?
2. Quel choix je n'aurais pas fait ?
3. Qu'est-ce que j'ai appris en la lisant ?

Après la présentation de vendredi, fusionnez votre PR sur GitHub : votre branche `votre-prenom` contient alors toute la semaine, et le kit suivant viendra s'y ajouter.

## Les règles du jeu

- **Dix minutes seul avant toute aide.** Ensuite, les indices du sprint, un par un, puis le corrigé. Personne ne compte les indices.
- **Une IA explique, elle ne code pas à votre place.** Vous pouvez lui demander d'expliquer une notion ou une erreur. Pas d'agent de code avant la semaine 8.
- **La clé du modèle reste sur votre poste.** Elle vit dans le fichier `.env`, qui n'entre jamais dans Git. Ne montrez pas ce fichier pendant un partage d'écran.
- **Chacun sa branche, chacun son journal.** À partir de la semaine 1, une PR par semaine, relue par l'autre.

## Votre branche

La branche `main` reçoit les kits de chaque semaine : n'y poussez rien. Créez votre branche avant le premier sprint :

```
git switch -c votre-prenom
```

À la fin de chaque sprint :

```
git add .
git commit -m "D1 : le poste est prêt"
git push -u origin votre-prenom
```

À la fin du vendredi 4 décembre, votre branche est poussée avec ses quatre sprints. À partir de la semaine 1, chaque semaine a sa branche et sa PR : la section de la semaine donne les commandes.

## La clé du modèle

Elle sert à partir du sprint D4. C'est la page de ce sprint qui vous fait créer le fichier `.env`, une seule fois. Vous y écrivez les trois valeurs qu'Oussama vous a données : l'adresse, le nom du modèle et la clé.

- Le fichier `.env` n'entre jamais dans Git : il est listé dans `.gitignore`.
- Ne recopiez jamais `env.exemple` par-dessus un fichier `.env` déjà rempli : vous effaceriez votre clé.
- Tant qu'une des trois lignes est vide, un faux modèle répond à la place du vrai. Tous les tests passent sans clé et sans réseau.

## Le plan du dépôt

| Dossier | Ce qu'il contient |
| --- | --- |
| `sprints/` | Un dossier par sprint : la page de cours, l'exercice, ses tests, trois indices, le corrigé |
| `missions/` | La mission commune de chaque semaine : un ticket et ses tests |
| `mini_rfpmate/` | Le code du Mini RFP Mate, que les missions font grandir |
| `defis/` | Les deux défis de chaque semaine : un plutôt technique, un plutôt métier |
| `cartes/` | La carte facultative de chaque semaine |
| `donnees/` | Les textes d'essai : publics ou inventés, jamais ceux d'un client |
| `journal/` | Votre journal : un fichier par semaine, quelques lignes à la fin de chaque sprint |
| `docs/choix.md` | Le registre des choix discutés le vendredi |
| `docs/idees.md` | Le cahier d'idées pour la vraie app |

## En cas de blocage

Envoyez trois choses à Oussama, par écrit :

1. la commande que vous avez lancée ;
2. le message d'erreur complet, copié et non résumé ;
3. si `uv` est installé, ce qu'affiche `uv run python sprints/d1_poste/predire.py`.
