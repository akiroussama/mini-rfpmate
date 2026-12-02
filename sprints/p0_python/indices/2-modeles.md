# Exercice 2 · indices

1. Un champ par ligne, avec son type : `reference: str`, `date_limite: date`, `heure: int | None = None`. Les contraintes viennent de `Field(...)`.
2. `Field(min_length=1)` pour un texte non vide, `Field(default=None, ge=0, le=23)` pour l'heure. `model_config = ConfigDict(extra="forbid")` refuse les champs en trop.
3. Le validateur :

```python
@field_validator("date_limite", mode="before")
@classmethod
def _texte_en_date(cls, valeur):
    return lire_date(valeur) if isinstance(valeur, str) else valeur
```
