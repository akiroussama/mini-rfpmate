"""D4 · Fourni : un faux modèle déterministe.

Il répond comme un fournisseur compatible OpenAI, mais sans réseau, sans clé et
sans rien savoir : à la même question, il rend toujours la même réponse.
Les tests s'en servent. `parler.py` aussi, tant que le fichier .env est incomplet.
"""

import json

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "faux-modele-1"


def _repondre(requete: httpx.Request) -> httpx.Response:
    # Sans clé, pas de réponse : comme chez un vrai fournisseur.
    if requete.headers.get("authorization", "").removeprefix("Bearer").strip() == "":
        return httpx.Response(401, json={"error": {"message": "Clé absente ou refusée."}})

    chemin = requete.url.path
    if requete.method == "GET" and chemin.endswith("/models"):
        return httpx.Response(200, json={"object": "list", "data": [{"id": NOM, "object": "model"}]})
    if requete.method != "POST" or not chemin.endswith("/chat/completions"):
        return httpx.Response(404, json={"error": {"message": "Adresse inconnue."}})

    corps = json.loads(requete.content)
    messages = corps.get("messages", [])
    dernier = messages[-1]["content"] if messages else ""
    texte = (
        f"Faux modèle : j'ai reçu {len(messages)} message(s). "
        f"Le dernier fait {len(dernier)} caractères."
    )
    return httpx.Response(
        200,
        json={
            "id": "faux-0001",
            "object": "chat.completion",
            "model": corps.get("model", NOM),
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": texte},
                    "finish_reason": "stop",
                }
            ],
            # Un vrai fournisseur compte en tokens. Ici : quatre caractères par token, pour l'exemple.
            "usage": {
                "prompt_tokens": len(dernier) // 4,
                "completion_tokens": len(texte) // 4,
                "total_tokens": len(dernier) // 4 + len(texte) // 4,
            },
        },
    )


def transport() -> httpx.MockTransport:
    """À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
    return httpx.MockTransport(_repondre)
