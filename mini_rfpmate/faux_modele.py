"""Fourni : le faux fournisseur du Mini RFP Mate.

Il répond comme un fournisseur compatible OpenAI, sans réseau et sans rien à payer.
Il ne comprend rien : il « lit » le dernier message `user` avec quelques expressions
régulières, puis remplit le schéma strict qu'on lui envoie. À la même demande, il
rend toujours la même réponse.

Les tests des missions s'en servent, et `python -m mini_rfpmate` aussi, tant que le
fichier .env est incomplet. Le paramètre `panne` lui fait jouer, sur commande, ce
qu'un vrai fournisseur ne fait que de temps en temps.
"""

import json
import math
import re

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "faux-modele-1"

# Ce que ce faux fournisseur sait jouer sur commande : FauxModele(panne="coupee").
PANNES = {
    "coupee": "la réponse s'arrête au milieu du JSON, et `finish_reason` vaut « length »",
    "filtre": "le JSON est complet, mais `finish_reason` vaut « content_filter »",
    "refus": "le modèle refuse : `content` est vide et `refusal` porte sa phrase",
    "vide": "`content` est une chaîne vide",
    "phrase": "une phrase à la place du JSON",
    "date_en_lettres": "un JSON bien formé, où la date est écrite « 17 décembre 2026 »",
    "garantie_negative": "un JSON bien formé, où la garantie est négative",
    "champ_en_trop": "un JSON bien formé, avec un champ que le schéma ne prévoit pas",
    "sans_usage": "une bonne réponse, sans le champ `usage`",
    "sans_detail": "une bonne réponse, où `usage` ne détaille pas les tokens de sortie",
    "429": "une erreur HTTP 429 : trop de demandes",
    "500": "une erreur HTTP 500 : le fournisseur est en panne",
}

_MOIS = {
    "janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6,
    "juillet": 7, "août": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12,
}
_REFERENCE = re.compile(r"N° ?([A-Z0-9][A-Z0-9/-]+)")
_DATE = re.compile(r"(\d{1,2})(?:er)? (" + "|".join(_MOIS) + r") (\d{4})")
_HEURE = re.compile(r"à (\d{1,2}) heures?(?: (\d{2}))?")
_GARANTIE = re.compile(r"\((\d[\d \u00a0\u202f]*) USD\)")  # 45 000, écrit avec une espace simple ou insécable
_BAILLEURS = ("Banque mondiale", "Banque africaine de développement", "Union européenne")


def compter(texte: str) -> int:
    """Les tokens d'un texte, pour ce faux fournisseur : un pour quatre caractères, arrondi au-dessus."""
    return math.ceil(len(texte) / 4)


def lire(texte: str) -> dict:
    """Ce que le faux modèle « lit » dans un texte : au plus cinq valeurs, sans rien comprendre.

    La référence suit « N° ». La date est la première écrite en toutes lettres, l'heure
    la première de la forme « à 11 heures ». La garantie est un montant entre
    parenthèses, en USD. Le bailleur est l'un des trois noms qu'il connaît.
    """
    valeurs = {}
    if trouve := _REFERENCE.search(texte):
        valeurs["reference"] = trouve.group(1)
    if trouve := _DATE.search(texte):
        jour, mois, annee = trouve.groups()
        valeurs["date_limite"] = f"{int(annee):04d}-{_MOIS[mois]:02d}-{int(jour):02d}"
    if trouve := _HEURE.search(texte):
        valeurs["heure_limite"] = f"{int(trouve.group(1)):02d}:{trouve.group(2) or '00'}"
    if trouve := _GARANTIE.search(texte):
        valeurs["garantie_usd"] = int(re.sub(r"\D", "", trouve.group(1)))
    for nom in _BAILLEURS:
        if nom in texte:
            valeurs["bailleur"] = nom
            break
    return valeurs


def defauts(schema: dict) -> list[str]:
    """Ce qui manque à un schéma pour être strict, dit comme le dirait un fournisseur."""
    manques = []
    if schema.get("additionalProperties") is not False:
        manques.append("'additionalProperties' doit être présent et valoir false")
    for nom in sorted(set(schema.get("properties", {})) - set(schema.get("required", []))):
        manques.append(f"'required' doit citer tous les champs : il manque '{nom}'")
    return manques


class FauxModele:
    """Un faux fournisseur. `appels` garde le corps de chaque demande arrivée jusqu'à lui."""

    def __init__(self, panne: str | None = None, reflexion: int = 0):
        if panne is not None and panne not in PANNES:
            raise ValueError(f"panne inconnue : {panne!r}. Celles qui existent : {', '.join(PANNES)}")
        self.panne = panne
        # Des tokens « de réflexion » : payés en sortie, absents de la réponse. Zéro par défaut.
        self.reflexion = reflexion
        self.appels: list[dict] = []

    def _objet(self, corps: dict) -> tuple[int, str]:
        """Le code HTTP et le texte de la réponse à une demande bien arrivée."""
        forme = corps.get("response_format")
        if not forme:
            return 200, "Aucun schéma n'accompagne cette demande : je réponds par une phrase."
        cadre = forme["json_schema"]
        schema = cadre["schema"]
        messages = [m["content"] for m in corps.get("messages", []) if m["role"] == "user"]
        lues = lire(messages[-1]) if messages else {}
        if cadre.get("strict") is True:
            manques = defauts(schema)
            if manques:
                return 400, f"Schéma refusé pour « {cadre.get('name')} » : {' ; '.join(manques)}."
            objet = {nom: lues.get(nom) for nom in schema.get("properties", {})}
        else:
            # Sans le mode strict, il fait « de son mieux » : il oublie les champs qu'il n'a pas lus.
            objet = {nom: lues[nom] for nom in schema.get("properties", {}) if nom in lues}
        if self.panne == "date_en_lettres" and "date_limite" in objet:
            objet["date_limite"] = "17 décembre 2026"
        if self.panne == "garantie_negative" and "garantie_usd" in objet:
            objet["garantie_usd"] = -45000
        if self.panne == "champ_en_trop":
            objet["commentaire"] = "Avis lu."
        return 200, json.dumps(objet, ensure_ascii=False)

    def repondre(self, requete: httpx.Request) -> httpx.Response:
        """La réponse HTTP à une requête."""
        # Sans clé, pas de réponse : comme chez un vrai fournisseur.
        if requete.headers.get("authorization", "").removeprefix("Bearer").strip() == "":
            return httpx.Response(401, json={"error": {"message": "Clé absente ou refusée."}})
        if requete.method != "POST" or not requete.url.path.endswith("/chat/completions"):
            return httpx.Response(404, json={"error": {"message": "Adresse inconnue."}})

        corps = json.loads(requete.content)
        self.appels.append(corps)
        if self.panne == "429":
            return httpx.Response(429, json={"error": {"message": "Trop de demandes : réessayez plus tard."}})
        if self.panne == "500":
            return httpx.Response(500, json={"error": {"message": "Erreur interne du fournisseur."}})

        code, texte = self._objet(corps)
        if code != 200:
            return httpx.Response(code, json={"error": {"message": texte}})

        message = {"role": "assistant", "content": texte, "refusal": None}
        fin = "stop"
        if self.panne == "coupee":
            message["content"], fin = texte[: len(texte) // 2], "length"
        elif self.panne == "filtre":
            fin = "content_filter"
        elif self.panne == "refus":
            message["content"], message["refusal"] = None, "Je ne peux pas traiter cette demande."
        elif self.panne == "vide":
            message["content"] = ""
        elif self.panne == "phrase":
            message["content"] = "La date limite est le 17 décembre 2026."

        reponse = {
            "object": "chat.completion",
            "model": corps.get("model", NOM),
            "choices": [{"index": 0, "message": message, "finish_reason": fin}],
        }
        if self.panne != "sans_usage":
            entree = sum(compter(m["content"]) for m in corps.get("messages", []))
            sortie = compter(message["content"] or "") + self.reflexion
            reponse["usage"] = {"prompt_tokens": entree, "completion_tokens": sortie, "total_tokens": entree + sortie}
            if self.panne != "sans_detail":
                reponse["usage"]["completion_tokens_details"] = {"reasoning_tokens": self.reflexion}
        return httpx.Response(200, json=reponse)

    def transport(self) -> httpx.MockTransport:
        """À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
        return httpx.MockTransport(self.repondre)
