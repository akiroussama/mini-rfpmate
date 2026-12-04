"""S1.3 · L'exercice : imposer une forme à la réponse du modèle, puis la valider.

Les tests :   uv run pytest sprints/s1_3_schema
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class ReponseInvalide(Exception):
    """La réponse du modèle ne peut pas être utilisée. Le message dit pourquoi."""


# À corriger : telle quelle, cette classe ne donne pas un schéma strict.
# - Aucun champ ne doit pouvoir manquer. En mode strict, « facultatif » se dit
#   « toujours présent, mais peut valoir null ».
# - Aucun champ inconnu ne doit être accepté.
class Releve(BaseModel):
    """Les champs relevés dans un avis d'appel d'offres."""

    reference: str | None = None
    date_limite: date | None = Field(
        default=None, description="La date limite de remise des offres, au format AAAA-MM-JJ"
    )
    garantie_usd: int | None = None
    bailleur: str | None = None


def format_de_reponse(forme: type[BaseModel]) -> dict:
    """La valeur du champ `response_format` d'une demande : le schéma de `forme`, en mode strict.

    Le schéma vient de `forme.model_json_schema()`, passé par la fonction fournie `alleger`.
    Son nom est celui de la classe.
    """
    raise NotImplementedError("À écrire")


def lire_objet(corps: dict, forme: type[BaseModel]) -> BaseModel:
    """L'objet validé que porte la réponse `corps` du fournisseur.

    Lève ReponseInvalide, avec un message qui dit pourquoi :
    - si `finish_reason` n'est pas "stop" : la réponse est coupée ou interrompue ;
    - si le modèle a refusé de répondre : le champ `refusal` du message est rempli ;
    - si le contenu est vide ;
    - si le contenu ne passe pas la validation de `forme`.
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
    """Le même schéma, réduit à sa structure.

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
