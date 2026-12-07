"""S1.3 · Fourni : un faux fournisseur qui sait imposer un schéma.

Sans `response_format`, il répond par une phrase. Avec un schéma strict, il répond
par un JSON qui suit ce schéma : il remplit les champs qu'il connaît et met null
aux autres. Comme un vrai fournisseur, il refuse un schéma strict mal formé.
Sans le mode strict, il fait « de son mieux » : il oublie les champs qu'il ne connaît pas.
"""

import json
import math

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "faux-modele-1"
PHRASE = "La date limite est le jeudi 17 décembre 2026 à 11 heures, heure de Tunis."
# Ce que ce faux modèle « lit » dans l'extrait de l'avis ONFE. L'extrait ne nomme pas le bailleur.
VALEURS = {"reference": "ONFE/BM/2026/AOI-03", "date_limite": "2026-12-17", "garantie_usd": 45000}


def defauts(schema: dict) -> list[str]:
    """Ce qui manque à un schéma pour être strict, dit comme le dirait un fournisseur."""
    manques = []
    if schema.get("additionalProperties") is not False:
        manques.append("'additionalProperties' doit être présent et valoir false")
    for nom in sorted(set(schema.get("properties", {})) - set(schema.get("required", []))):
        manques.append(f"'required' doit citer tous les champs : il manque '{nom}'")
    return manques


def _contenu(corps: dict) -> tuple[int, str]:
    """Le code HTTP et le texte de la réponse à la demande `corps`."""
    forme = corps.get("response_format")
    if not forme:
        return 200, PHRASE
    schema = forme["json_schema"]["schema"]
    champs = list(schema.get("properties", {}))
    if forme["json_schema"].get("strict") is True:
        manques = defauts(schema)
        if manques:
            return 400, f"Schéma refusé pour « {forme['json_schema'].get('name')} » : {' ; '.join(manques)}."
        objet = {nom: VALEURS.get(nom) for nom in champs}
    else:
        objet = {nom: VALEURS[nom] for nom in champs if nom in VALEURS}
    return 200, json.dumps(objet, ensure_ascii=False)


def _http(requete: httpx.Request) -> httpx.Response:
    # Sans clé, pas de réponse : comme chez un vrai fournisseur.
    if requete.headers.get("authorization", "").removeprefix("Bearer").strip() == "":
        return httpx.Response(401, json={"error": {"message": "Clé absente ou refusée."}})
    if requete.method != "POST" or not requete.url.path.endswith("/chat/completions"):
        return httpx.Response(404, json={"error": {"message": "Adresse inconnue."}})

    corps = json.loads(requete.content)
    code, texte = _contenu(corps)
    if code != 200:
        return httpx.Response(code, json={"error": {"message": texte}})
    entree = sum(math.ceil(len(m["content"]) / 4) for m in corps.get("messages", []))
    sortie = math.ceil(len(texte) / 4)
    return httpx.Response(
        200,
        json={
            "object": "chat.completion",
            "model": NOM,
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": texte, "refusal": None},
                    "finish_reason": "stop",
                }
            ],
            "usage": {"prompt_tokens": entree, "completion_tokens": sortie, "total_tokens": entree + sortie},
        },
    )


def transport() -> httpx.MockTransport:
    """À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
    return httpx.MockTransport(_http)
