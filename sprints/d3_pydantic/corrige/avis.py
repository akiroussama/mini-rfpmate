"""D3 · Le corrigé. À ouvrir après dix minutes seul et les trois indices."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Avis(BaseModel):
    """La fiche minimale d'un avis d'appel d'offres."""

    # Un champ inconnu est refusé, et les espaces autour des textes sont retirés.
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    reference: str = Field(min_length=1)
    date_limite: date
    garantie_usd: int | None = Field(default=None, gt=0)
    bailleur: str | None = None


def lire_avis(brut: dict) -> Avis:
    """Rend un Avis validé. Laisse passer la ValidationError si `brut` est refusé."""
    return Avis.model_validate(brut)


def motifs(brut: dict) -> list[str]:
    """Rend [] si `brut` est valide. Sinon, une ligne par erreur : « champ : message »."""
    try:
        lire_avis(brut)
    except ValidationError as erreur:
        return [f"{e['loc'][0]} : {e['msg']}" for e in erreur.errors()]
    return []
