# Carte S1 · Un modèle sur votre poste, avec Ollama

**20 min · facultative · jamais évaluée**

Votre code parle à « un fournisseur compatible OpenAI ». Rien n'oblige ce fournisseur à être sur Internet. Avec Ollama, un modèle tourne sur votre poste et répond à la même adresse `/chat/completions`. Votre code ne change pas d'une ligne : seul le fichier de réglages change.

Ce qu'on y gagne : rien ne quitte le poste, et aucun appel ne se paie. Ce qu'on y perd : le modèle est bien plus petit, donc moins bon, et il va à la vitesse de votre machine.

## Avant de commencer

- Sur un poste d'entreprise, demandez d'abord si vous avez le droit d'installer un logiciel.
- Il faut de la place sur le disque : au moins 4 Go pour Ollama d'après sa documentation, plus 2 Go pour le modèle de cette carte.
- Sous Windows, la documentation d'Ollama demande Windows 10 22H2 ou plus récent, et dit que l'installation ne demande pas les droits d'administrateur.

## 1. Installer Ollama · 5 min

Téléchargez l'installateur depuis le site officiel, [ollama.com/download](https://ollama.com/download), puis lancez-le. Sous Windows, c'est le fichier `OllamaSetup.exe`.

Ouvrez un nouveau terminal et vérifiez :

```
ollama --version
```

## 2. Télécharger un modèle · 5 min

```
ollama pull llama3.2
```

Ce modèle pèse 2,0 Go. Si votre poste est juste, prenez la version plus petite, 1,3 Go : `ollama pull llama3.2:1b`, et écrivez `llama3.2:1b` à l'étape suivante.

## 3. Un second fichier de réglages · 2 min

Ne touchez pas à votre fichier `.env`. Créez à côté un fichier `ollama.env`, avec ces trois lignes :

```
MODELE_URL=http://localhost:11434/v1
MODELE_NOM=llama3.2
MODELE_CLE=ollama
```

Ollama demande qu'une clé soit envoyée, mais ne la lit pas : n'importe quel mot convient. Le fichier `ollama.env` n'entre pas dans Git : `.gitignore` écarte tous les fichiers finis par `.env`.

## 4. Le même code, un autre modèle · 8 min

Votre question du sprint D4, posée au modèle local :

```
uv run --env-file ollama.env python sprints/d4_appel/parler.py
```

Puis votre mission, si elle est écrite :

```
uv run --env-file ollama.env python -m mini_rfpmate
```

La première ligne affichée doit être `[vrai modèle : llama3.2]`. Notez trois choses dans votre journal :

- le temps de réponse, à côté de celui de votre modèle habituel ;
- la mission rend-elle un objet validé, ou une `ReponseInvalide` ? Avec quel motif ?
- les tokens comptés : ce fournisseur renvoie-t-il le champ `usage` ?

## Ce que cette carte ne garantit pas

- Qu'un petit modèle respecte votre schéma strict. La documentation d'Ollama dit que la sortie structurée passe par `response_format` sur son adresse compatible OpenAI, sans montrer la forme exacte attendue. Si votre code refuse la réponse, c'est un résultat : votre validation a fait son travail.
- Que la réponse soit juste. Un modèle de 2 Go se trompe plus souvent qu'un grand.
- Que tout un document tienne dans sa fenêtre : par cette adresse, on ne peut pas régler la taille du contexte. La documentation d'Ollama renvoie pour cela à un fichier `Modelfile`.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : le modèle de génération est « tout fournisseur compatible OpenAI », choisi par des variables d'environnement. Pour les plongements et le reranker, l'équipe a écarté le « tout en local », en notant une rédaction à 5 ou 6 mots par seconde sur processeur, et prévoit un modèle local en relais.

## Pour ranger

`ollama rm llama3.2` supprime le modèle et libère la place.
