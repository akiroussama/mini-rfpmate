# S1.5 · Le faux modèle déterministe

**40 min · une notion · une commande :** `uv run pytest sprints/s1_5_faux_modele`

Depuis D4, vos tests passent sans réseau et sans clé : un faux modèle, fourni, répond à la place du fournisseur. Vous allez écrire le vôtre. La notion de ce sprint : **un test doit rendre le même verdict tant que le code n'a pas changé**. Un vrai modèle ne le permet pas.

## Ce que vous saurez faire

- Dire pourquoi un test qui appelle un vrai modèle ne prouve rien sur votre code.
- Écrire un faux fournisseur à la frontière HTTP, avec `httpx.MockTransport`.
- Lire dans le faux modèle ce que votre code a vraiment envoyé.

## 1. Essayer d'abord · 4 min

Un collègue a écrit ce test. Sa fonction `demander` appelle le vrai modèle.

```python
def test_la_date_limite():
    reponse = demander("Quelle est la date limite de l'avis ONFE ?")
    assert reponse == "La date limite est le 17 décembre 2026."
```

Hier soir, le test passait. Ce matin, il échoue sur le poste d'une collègue, et passe encore sur le vôtre. Personne n'a touché au code.

Sans rien chercher, répondez dans votre journal :

- Citez trois causes possibles de cet échec qui ne sont pas un bug.
- Ce test vérifie-t-il le code de l'équipe, ou le modèle ?
- Que mettriez-vous à la place du modèle, pour que le test ne parle que du code ?

## 2. Petit cours · 5 min

Un test automatique sert à une chose : dire si le code a cassé. Il doit donc rendre le même verdict tant que le code ne change pas. Appeler un vrai modèle dans un test casse cette règle de quatre façons.

| Ce qui se passe | Ce que cela fait au test |
| --- | --- |
| La réponse change d'un appel à l'autre, et le fournisseur change son modèle sans prévenir | Le test échoue sans que le code ait bougé |
| Chaque appel se paie | Lancer les tests cent fois par jour coûte cent fois |
| Chaque appel prend une à plusieurs secondes | On lance les tests moins souvent, donc on voit les erreurs plus tard |
| Il faut un réseau et une clé | Le test ne tourne ni dans un train, ni sur un poste sans clé |

La réponse : remplacer le fournisseur **à la frontière HTTP**. Votre code fait toujours un `POST` vers `/chat/completions`. C'est le client HTTP qui change : au lieu de sortir sur le réseau, il passe la requête à une fonction à vous, qui rend la réponse. Le code testé ne change pas d'une ligne.

**Exemple résolu.** Le plus petit faux fournisseur possible :

```python
import httpx

def faux(requete: httpx.Request) -> httpx.Response:
    message = {"role": "assistant", "content": "2026-12-17"}
    return httpx.Response(200, json={"choices": [{"message": message, "finish_reason": "stop"}]})

client = httpx.Client(transport=httpx.MockTransport(faux))
reponse = client.post("http://faux-modele.invalid/v1/chat/completions", json={"messages": []})
reponse.json()["choices"][0]["message"]["content"]     # "2026-12-17", à chaque fois, sans réseau
```

Un bon faux modèle tient trois promesses :

1. **La même demande donne la même réponse.** Rien ne dépend de l'heure, du hasard ou des appels passés.
2. **Il a la forme du fournisseur.** Les mêmes champs dans la réponse, les mêmes codes d'erreur : 401 sans clé, 404 pour une mauvaise adresse. Sinon votre code passe les tests et casse en vrai.
3. **Il garde ce qu'il a reçu.** Un test peut alors vérifier ce que votre code a envoyé, et pas seulement ce qu'il a fait de la réponse.

Sa limite : il prouve que votre code est juste, et ne dit rien de la qualité du vrai modèle. Celle-ci se mesure à part, sur des cas notés, par un lancement voulu. C'est la maîtrise 4.

## 3. Prédire · 5 min

Ouvrez `predire.py`, puis `modele_capricieux.py`, et lisez-les sans rien lancer. Ce modèle « capricieux » donne toujours la bonne date, mais change de phrase à chaque appel. Quatre lignes vont s'afficher : écrivez-les dans votre journal. Puis lancez :

```
uv run python sprints/s1_5_faux_modele/predire.py
```

Regardez la deuxième ligne. Assouplir le test ne suffit pas : la troisième phrase donne la même date, écrite autrement.

## 4. Coder · 20 min

Cette fois, `faux_modele.py` est à vous. Écrivez ses deux méthodes. Les vingt tests n'utilisent ni réseau ni clé.

```
uv run pytest sprints/s1_5_faux_modele
```

Commencez par `choisir`. Quand elle est écrite, la commande affiche `14 failed, 6 passed`. Puis écrivez `repondre`. Pour une demande acceptée, elle rend un code 200 et exactement ce corps, sans champ en plus :

```json
{
  "object": "chat.completion",
  "model": "le nom de modèle reçu dans la demande",
  "choices": [
    {
      "index": 0,
      "message": {"role": "assistant", "content": "le texte rendu par choisir"},
      "finish_reason": "stop"
    }
  ],
  "usage": {"prompt_tokens": 16, "completion_tokens": 3, "total_tokens": 19}
}
```

Dans `usage`, `prompt_tokens` est la somme de `compter(...)` sur le contenu de chaque message reçu, et `completion_tokens` vaut `compter(...)` du texte rendu. Pour un refus, le code est 401 ou 404, et le corps est `{"error": {"message": "..."}}`, avec le message de votre choix.

Quand les tests passent, posez cinq fois la même question. D'abord à votre faux modèle seul :

```
uv run python sprints/s1_5_faux_modele/essayer.py --fictif
```

Puis à votre faux modèle et au vrai :

```
uv run --env-file .env python sprints/s1_5_faux_modele/essayer.py
```

Notez, pour chacun des deux, le nombre de formulations différentes et la durée des cinq appels. Si le vrai modèle donne cinq fois la même phrase, relancez : rien ne lui interdit de changer à la sixième.

Dix minutes seul, puis `indices/1.md`, `indices/2.md`, `indices/3.md`, puis `corrige/faux_modele.py`.

## 5. Expliquer · 4 min

Trois lignes dans votre journal :

- ce que j'ai compris ;
- ce qui reste flou ;
- relisez vos réponses de l'étape 1 : quelles causes aviez-vous trouvées, et lesquelles manquaient ?

Ajoutez une phrase : vos vingt tests sont verts. Que savez-vous maintenant du vrai modèle ?

## 6. Vérifier · 2 min

```
uv run pytest sprints/s1_5_faux_modele
```

La commande affiche `20 passed`.

## Points clés

- Un test doit rendre le même verdict tant que le code ne change pas. Un vrai modèle varie, se paie, prend du temps, et demande un réseau et une clé.
- On remplace le fournisseur à la frontière HTTP. Le code testé reste le même, à la ligne près.
- Un bon faux modèle : la même demande donne la même réponse, il a la forme du fournisseur, et il garde ce qu'il a reçu.
- Des tests verts contre un faux modèle prouvent le code. La qualité du vrai modèle se mesure à part.

## Dans la vraie app

D'après le document d'explication de l'équipe RFP Mate : un faux modèle déterministe répond quand aucun fournisseur n'est configuré, et dans tous les tests. Le dossier des tests contient des faux fournisseurs et des enregistrements anonymisés. Dans la version réduite que ce document propose de reconstruire, tout l'outillage de contrôle se ramène à « pytest + un faux modèle déterministe », avec ce commentaire : « Le faux modèle est l'idée à garder ».

## Ce qui suit

La mission de la semaine, dans `missions/s1_modele/`. Vous y assemblez les cinq sprints en un seul module : `mini_rfpmate/modele.py`, le seul endroit du Mini RFP Mate qui parle à un modèle.
