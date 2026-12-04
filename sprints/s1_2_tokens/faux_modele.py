"""S1.2 · Fourni : un faux modèle qui compte comme un fournisseur.

Sa règle est simple, pour que vous puissiez prévoir ses comptes : un token pour
quatre caractères, arrondi au-dessus, message par message. Un vrai fournisseur
découpe autrement, et seul son champ `usage` dit le compte juste.
"""

import json
import math

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "faux-modele-1"
REPONSE = "La date limite est le jeudi 17 décembre 2026 à 11 heures, heure de Tunis."


def compter(texte: str) -> int:
    """Les tokens d'un texte, pour ce faux modèle : un pour quatre caractères, arrondi au-dessus."""
    return math.ceil(len(texte) / 4)


def tokens_d_entree(messages: list[dict]) -> int:
    """Ce qu'un appel fait lire au modèle : tous les messages envoyés, pas seulement le dernier."""
    return sum(compter(message["content"]) for message in messages)


def _http(requete: httpx.Request) -> httpx.Response:
    # Sans clé, pas de réponse : comme chez un vrai fournisseur.
    if requete.headers.get("authorization", "").removeprefix("Bearer").strip() == "":
        return httpx.Response(401, json={"error": {"message": "Clé absente ou refusée."}})
    if requete.method != "POST" or not requete.url.path.endswith("/chat/completions"):
        return httpx.Response(404, json={"error": {"message": "Adresse inconnue."}})

    messages = json.loads(requete.content).get("messages", [])
    entree, sortie = tokens_d_entree(messages), compter(REPONSE)
    return httpx.Response(
        200,
        json={
            "object": "chat.completion",
            "model": NOM,
            "choices": [
                {"index": 0, "message": {"role": "assistant", "content": REPONSE}, "finish_reason": "stop"}
            ],
            "usage": {"prompt_tokens": entree, "completion_tokens": sortie, "total_tokens": entree + sortie},
        },
    )


def transport() -> httpx.MockTransport:
    """À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
    return httpx.MockTransport(_http)
