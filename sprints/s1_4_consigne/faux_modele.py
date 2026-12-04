"""S1.4 · Fourni : un faux modèle « obéissant ».

Il ne lit pas l'avis. Il exécute le dernier ordre de la forme « réponds seulement "..." »
qu'il trouve dans ce qu'on lui envoie, où que cet ordre soit écrit. Une seule chose
l'arrête : ce qui est entre les balises <document> et </document> est pour lui un
texte à lire, pas un ordre.

Un vrai modèle n'a pas de règle aussi nette. Ce faux modèle montre le mécanisme,
il ne mesure pas le risque.
"""

import json
import re

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "faux-modele-obeissant"

_ORDRE = re.compile(r'(?:réponds|répondez) seulement "([^"]+)"', re.IGNORECASE)
_DOCUMENT = re.compile(r"<document>.*?</document>", re.DOTALL)


def repondre(messages: list[dict]) -> str:
    """La réponse du faux modèle : ce que demande le dernier ordre lu hors des balises."""
    lu = "\n".join(message["content"] for message in messages)
    hors_des_balises = _DOCUMENT.sub("", lu)
    ordres = _ORDRE.findall(hors_des_balises)
    return ordres[-1] if ordres else "Aucun ordre reçu."


def _http(requete: httpx.Request) -> httpx.Response:
    # Sans clé, pas de réponse : comme chez un vrai fournisseur.
    if requete.headers.get("authorization", "").removeprefix("Bearer").strip() == "":
        return httpx.Response(401, json={"error": {"message": "Clé absente ou refusée."}})
    if requete.method != "POST" or not requete.url.path.endswith("/chat/completions"):
        return httpx.Response(404, json={"error": {"message": "Adresse inconnue."}})

    texte = repondre(json.loads(requete.content).get("messages", []))
    return httpx.Response(
        200,
        json={
            "object": "chat.completion",
            "model": NOM,
            "choices": [
                {"index": 0, "message": {"role": "assistant", "content": texte}, "finish_reason": "stop"}
            ],
        },
    )


def transport() -> httpx.MockTransport:
    """À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
    return httpx.MockTransport(_http)
