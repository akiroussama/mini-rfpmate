"""Exercice 2 · Décrire l'échéance d'un avis avec Pydantic.

Les tests :  uv run pytest sprints/p0_python/test_modeles.py
"""

from datetime import date

from pydantic import BaseModel

from .dates import lire_date  # votre fonction de l'exercice 1


# À compléter. Trois champs :
# - reference : un texte non vide ;
# - date_limite : une date. Si elle arrive en texte (« 17 décembre 2026 », « 2026-12-17 »),
#   la convertir avec lire_date avant la validation (un field_validator en mode "before") ;
# - heure : un entier de 0 à 23, facultatif (None par défaut).
# Aucun autre champ n'est accepté.
class Echeance(BaseModel):
    """L'échéance d'un avis d'appel d'offres."""
