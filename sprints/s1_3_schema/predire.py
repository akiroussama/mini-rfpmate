"""S1.3 · Prédire.

Voici la classe `Avis` du sprint D3. Pydantic sait en tirer un schéma JSON.
Lisez ce code sans le lancer. Quatre lignes vont s'afficher : écrivez dans votre
journal ce que vous attendez de chacune, sans chercher le détail exact.

Puis lancez :  uv run python sprints/s1_3_schema/predire.py
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class Avis(BaseModel):
    """La fiche minimale d'un avis d'appel d'offres."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    reference: str = Field(min_length=1)
    date_limite: date
    garantie_usd: int | None = Field(default=None, gt=0)
    bailleur: str | None = None


schema = Avis.model_json_schema()

# 1. Quels champs le schéma déclare-t-il obligatoires ?
print(sorted(schema["required"]))

# 2. Que dit le schéma d'un champ que la classe ne connaît pas ?
print(schema["additionalProperties"])

# 3. Comment le schéma décrit-il une date ?
print(schema["properties"]["date_limite"])

# 4. Comment décrit-il un entier facultatif ?
print(schema["properties"]["garantie_usd"])
