"""S1.1 · Fourni : un faux modèle qui montre ce qu'un modèle sait d'une conversation.

Il ne garde rien d'un appel à l'autre : tout ce qu'il sait, il le lit dans la
liste `messages` qu'on lui envoie. À la même liste, il rend toujours la même réponse.
"""

import json
import re

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "faux-modele-1"

_REFERENCE = re.compile(r"[Rr]éférence(?: de mon avis)? est ([A-Z0-9/-]+)")


def repondre(messages: list[dict]) -> str:
    """La réponse du faux modèle à une liste de messages."""
    if not messages:
        return "Je n'ai reçu aucun message."
    dernier = messages[-1]["content"]
    if "Quelle est la référence" in dernier:
        # Il cherche dans ce qu'on lui a renvoyé, du plus récent au plus ancien, quel que soit le rôle.
        for passe in reversed(messages[:-1]):
            trouve = _REFERENCE.search(passe["content"])
            if trouve:
                return f"La référence est {trouve.group(1)}."
        return "Je ne connais pas cette référence."
    if _REFERENCE.search(dernier):
        return "C'est noté."
    return f"J'ai reçu {len(messages)} message(s)."


def _http(requete: httpx.Request) -> httpx.Response:
    messages = json.loads(requete.content).get("messages", [])
    texte = repondre(messages)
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
    """Le même faux modèle, derrière HTTP : à passer à `httpx.Client(transport=...)`."""
    return httpx.MockTransport(_http)
