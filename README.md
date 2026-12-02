# Mini RFP Mate

Le dépôt de la cohorte pilote. Vous y reconstruisez RFP Mate en petit, une maîtrise par semaine. Tout se passe ici : les sprints, les missions, les défis et votre journal.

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

## Les trois jours de démarrage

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

Chaque sprint a sa page : le `README.md` de son dossier. Suivez-y les six étapes, dans l'ordre. Jeudi, le call est la séance Python P0 ; D1 et D2 se font seuls ensuite, D3 et D4 pendant le call de vendredi. Finissez seul ce qui reste : le démarrage est fini quand les 34 tests de D1 à D4 sont verts (`uv run pytest sprints/d1_poste sprints/d2_test sprints/d3_pydantic sprints/d4_appel`).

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

À la fin du vendredi 4 décembre, votre branche est poussée avec ses quatre sprints. Les PR relues par l'autre commencent en semaine 1.

## La clé du modèle

Elle sert à partir du sprint D4. C'est la page de ce sprint qui vous fait créer le fichier `.env`, une seule fois. Vous y écrivez les trois valeurs qu'Oussama vous a données : l'adresse, le nom du modèle et la clé.

- Le fichier `.env` n'entre jamais dans Git : il est listé dans `.gitignore`.
- Ne recopiez jamais `env.exemple` par-dessus un fichier `.env` déjà rempli : vous effaceriez votre clé.
- Tant qu'une des trois lignes est vide, un faux modèle répond à la place du vrai. Tous les tests passent sans clé et sans réseau.

## Le plan du dépôt

| Dossier | Ce qu'il contient |
| --- | --- |
| `sprints/` | Un dossier par sprint : la page de cours, l'exercice, ses tests, trois indices, le corrigé |
| `missions/` | La mission commune de chaque semaine, à partir de la semaine 1 |
| `defis/` | Votre défi de la semaine, à partir de la semaine 1 |
| `journal/` | Votre journal : trois lignes à la fin de chaque sprint |
| `docs/choix.md` | Le registre des choix discutés le vendredi |
| `docs/idees.md` | Le cahier d'idées pour la vraie app |

## En cas de blocage

Envoyez trois choses à Oussama, par écrit :

1. la commande que vous avez lancée ;
2. le message d'erreur complet, copié et non résumé ;
3. si `uv` est installé, ce qu'affiche `uv run python sprints/d1_poste/predire.py`.
