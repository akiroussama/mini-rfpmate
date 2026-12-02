"""Corrigé de l'exercice 2. Une version possible, pas la seule."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator

from .dates import lire_date


class Echeance(BaseModel):
    """L'échéance d'un avis d'appel d'offres."""

    model_config = ConfigDict(extra="forbid")

    reference: str = Field(min_length=1)
    date_limite: date
    heure: int | None = Field(default=None, ge=0, le=23)

    @field_validator("date_limite", mode="before")
    @classmethod
    def _texte_en_date(cls, valeur: object) -> object:
        return lire_date(valeur) if isinstance(valeur, str) else valeur
