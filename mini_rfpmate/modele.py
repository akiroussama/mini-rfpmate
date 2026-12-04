"""Le seul module du Mini RFP Mate qui parle à un modèle.

Mission S1 : à vous de l'écrire. Le ticket est dans `missions/s1_modele/README.md`,
ses critères d'acceptation dans `missions/s1_modele/test_mission.py`.

Tout appel à un modèle passe par la fonction `relever`, et par elle seule. C'est ici
qu'on sépare la consigne des données, qu'on impose le schéma, qu'on valide la
réponse et qu'on compte ce que l'appel a consommé.
"""

import httpx
from pydantic import BaseModel

REMPLACANT = "[balise retirée]"


class ReponseInvalide(Exception):
    """Le fournisseur a répondu, mais sa réponse ne donne pas l'objet attendu. Le message dit pourquoi."""


class Demande:
    """Ce qu'on envoie à un modèle, en deux parties qui ne se mélangent pas.

    À compléter. Deux champs : `consigne`, écrite par l'équipe, et `donnees`, lues
    dans un document.
    """


class Compteur:
    """Ce que les appels ont consommé.

    À compléter. Trois champs, à zéro au départ : `appels`, `tokens_entree`,
    `tokens_sortie`.
    """

    def cout(self, prix_entree: float, prix_sortie: float) -> float:
        """Le coût de tout ce qui a été compté. Les deux prix sont donnés par million de tokens."""
        raise NotImplementedError("À écrire")


def relever(
    demande: Demande,
    forme: type[BaseModel],
    client: httpx.Client,
    *,
    url: str,
    modele: str,
    cle: str,
    compteur: Compteur | None = None,
) -> BaseModel:
    """Envoie `demande` au modèle, et rend un objet de la classe `forme`, validé.

    Un seul appel : un POST vers `{url}/chat/completions`, la clé dans l'en-tête
    `Authorization`. Le ticket de la mission dit ce qui part, ce qui revient, ce qui
    est refusé et ce qui se compte.
    """
    raise NotImplementedError("À écrire")


# ----------------------------------------------------------------------------
# Fourni : rien à modifier sous cette ligne.
# ----------------------------------------------------------------------------

MOTS_GARDES = {
    "type", "properties", "required", "additionalProperties", "anyOf",
    "items", "enum", "description", "$defs", "$ref",
}


def alleger(schema):
    """Le même schéma, réduit à sa structure. C'est la fonction du sprint S1.3.

    Chaque fournisseur ne comprend qu'une partie du vocabulaire des schémas JSON.
    On ne lui envoie donc que les mots que tous acceptent : les types, les champs,
    `required`. Le reste, comme le format exact d'une date, c'est votre validation
    qui le vérifie, à la réception.
    """
    if isinstance(schema, list):
        return [alleger(element) for element in schema]
    if not isinstance(schema, dict):
        return schema
    reduit = {}
    for mot, valeur in schema.items():
        if mot in ("properties", "$defs"):
            # Ici, les clés sont des noms de champs ou de classes, pas des mots du vocabulaire.
            reduit[mot] = {nom: alleger(sous_schema) for nom, sous_schema in valeur.items()}
        elif mot in MOTS_GARDES:
            reduit[mot] = alleger(valeur)
    return reduit
