"""S1.5 · À vous : un faux modèle déterministe.

Depuis D4, vos tests passent sans réseau grâce à des faux modèles fournis. Celui-ci
est le vôtre. Il répond comme un fournisseur compatible OpenAI, sans réseau et sans
rien à payer : à la même demande, toujours la même réponse.

Le constructeur, `compter` et `transport` sont fournis. Il reste deux méthodes à
écrire : `choisir`, puis `repondre`.
"""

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
        """Le texte à répondre à une liste de messages.

        C'est la réponse de la première règle dont le mot-clé est dans le dernier
        message de rôle `user`. Sans message `user`, ou si aucune règle ne convient,
        c'est `self.par_defaut`.
        """
        raise NotImplementedError("À écrire")

    def repondre(self, requete: httpx.Request) -> httpx.Response:
        """La réponse HTTP à une requête, comme la rendrait un fournisseur.

        Dans cet ordre :
        1. sans clé dans l'en-tête `Authorization`, une réponse 401 ;
        2. pour autre chose qu'un POST vers une adresse finie par `/chat/completions`,
           une réponse 404 ;
        3. sinon, le corps de la demande est ajouté à `self.appels`, et la réponse est
           un 200 dont la page du sprint donne la forme exacte.
        """
        raise NotImplementedError("À écrire")

    def transport(self) -> httpx.MockTransport:
        """Fourni. À passer à `httpx.Client(transport=...)` : aucune requête ne sort du poste."""
        return httpx.MockTransport(self.repondre)
