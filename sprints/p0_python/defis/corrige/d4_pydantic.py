"""Corrigé du défi 4, à recopier à la place de d4_pydantic.py en dernier recours."""

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator, model_validator


class Lot(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    numero: int = Field(ge=1)
    intitule: str = Field(min_length=1)  # mesuré après le retrait des espaces
    montant: Decimal | None = Field(default=None, ge=0)
    devise: Literal["TND", "EUR", "USD"] = "TND"

    @field_validator("montant", mode="before")
    @classmethod
    def montant_a_la_francaise(cls, valeur):
        if isinstance(valeur, str):
            # « 12 000,500 » : on retire toutes les espaces, puis la virgule devient un point.
            return "".join(valeur.split()).replace(",", ".")
        return valeur


class AvisLots(BaseModel):
    model_config = ConfigDict(extra="forbid")

    reference: str = Field(min_length=1)
    lots: list[Lot] = Field(min_length=1)

    @model_validator(mode="after")
    def numeros_uniques(self):
        numeros = [lot.numero for lot in self.lots]
        if len(numeros) != len(set(numeros)):
            raise ValueError("deux lots portent le même numéro")
        return self

    @computed_field
    @property
    def total(self) -> Decimal:
        return sum((lot.montant for lot in self.lots if lot.montant is not None), Decimal("0"))
