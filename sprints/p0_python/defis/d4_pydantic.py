"""Défi 4 · Un avis en plusieurs lots, validé (après le cycle 4). 10 minutes.

Les tests :  uv run pytest sprints/p0_python/defis/verifier_d4.py

Un modèle vous rend ce JSON. Vos classes décident s'il est acceptable.
"""

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel


# Lot :
# - numero : entier, au moins 1 ;
# - intitule : texte, espaces autour retirés, non vide après ça ;
# - montant : Decimal, au moins 0, facultatif. Le modèle l'écrit parfois « 450 000 »
#   ou « 450 000,500 » : convertir ce texte avant la validation ;
# - devise : "TND", "EUR" ou "USD", "TND" par défaut.
class Lot(BaseModel):
    pass


# AvisLots :
# - reference : texte non vide ;
# - lots : au moins un Lot ;
# - deux lots ne portent jamais le même numéro (un model_validator) ;
# - total : une propriété calculée, la somme des montants connus (Decimal("0") si aucun) ;
# - aucun champ inconnu accepté, ni dans l'avis ni dans un lot.
class AvisLots(BaseModel):
    pass
