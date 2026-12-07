"""S1.5 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

import json
import math

import httpx

URL_FACTICE = "http://faux-modele.invalid/v1"
NOM = "mon-faux-modele"
CARACTERES_PAR_TOKEN = 4


def compter(texte: str) -> int:
    """Fourni. Les tokens d'un texte, pour ce faux modèle : un pour quatre caractères, arrondi au-dessus."""
    return math.ceil(len(texte) / CARACTERES_PAR_TOKEN)


class FauxModele:
    """Un faux fournisseur. `regles` associe un mot-clé à la réponse à rendre."""

    def __init__(self, regles: dict[str, str] | None = None, par_defaut: str = "Je ne sais pas."):
        self.regles = dict(regles or {})
        self.par_defaut = par_defaut
        # Le corps de chaque demande acceptée, dans l'ordre d'arrivée.
        # Un test y lit ce que le code a vraiment envoyé.
        self.appels: list[dict] = []

    def choisir(self, messages: list[dict]) -> str:
        """Le texte à répondre à une liste de messages."""
        questions = [message["content"] for message in messages if message["role"] == "user"]
        if questions:
            # Un dictionnaire garde l'ordre d'écriture : la première règle qui convient l'emporte.
            for mot_cle, reponse in self.regles.items():
                if mot_cle in questions[-1]:
                    return reponse
        return self.par_defaut

    def repondre(self, requete: httpx.Request) -> httpx.Response:
        """La réponse HTTP à une requête, comme la rendrait un fournisseur."""
        # Sans clé, pas de réponse : comme chez un vrai fournisseur.
        if requete.headers.get("authorization", "").removeprefix("Bearer").strip() == "":
            return httpx.Response(401, json={"error": {"message": "Clé absente ou refusée."}})
        if requete.method != "POST" or not requete.url.path.endswith("/chat/completions"):
            return httpx.Response(404, json={"error": {"message": "Adresse inconnue."}})

        corps = json.loads(requete.content)
        self.appels.append(corps)
        messages = corps.get("messages", [])
        texte = self.choisir(messages)
        entree = sum(compter(message["content"]) for message in messages)
        sortie = compter(texte)
        # Rien ici ne dépend de l'heure, du hasard ou des appels passés :
        # la même demande donne la même réponse, à l'octet près.
        return httpx.Response(
            200,
            json={
                "object": "chat.completion",
                "model": corps.get("model", NOM),
                "choices": [
                    {"index": 0, "message": {"role": "assistant", "content": texte}, "finish_reason": "stop"}
                ],
                "usage": {"prompt_tokens": entree, "completion_tokens": sortie, "total_tokens": entree + sortie},
            },
        )

    def transport(self) -> httpx.MockTransport:
        """Fourni. À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
        return httpx.MockTransport(self.repondre)
