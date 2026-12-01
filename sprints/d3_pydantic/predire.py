"""D3 · Prédire.

Lisez ce code sans le lancer. Pour chacun des six dictionnaires, écrivez dans
votre journal : accepté ou refusé ? Et, s'il est refusé, sur quel champ ?

Puis lancez :  uv run python sprints/d3_pydantic/predire.py
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Piece(BaseModel):
    """Une pièce d'un dossier d'appel d'offres."""

    model_config = ConfigDict(extra="forbid")

    nom: str = Field(min_length=1)
    pages: int = Field(gt=0)
    recue_le: date | None = None


ESSAIS = [
    {"nom": "avis.pdf", "pages": 12},
    {"nom": "avis.pdf", "pages": "12", "recue_le": "2026-12-03"},
    {"nom": "avis.pdf", "pages": "douze"},
    {"nom": "", "pages": 0},
    {"nom": "avis.pdf", "pages": 12, "auteur": "ONFE"},
    {"nom": "avis.pdf", "pages": 12, "recue_le": "2099-01-01"},
]

for numero, brut in enumerate(ESSAIS, start=1):
    try:
        piece = Piece.model_validate(brut)
    except ValidationError as erreur:
        for e in erreur.errors():
            print(numero, "refusé :", e["loc"][0], "->", e["type"])
    else:
        print(numero, "accepté :", repr(piece))
