"""Fourni : un faux « modèle » qui relève l'échéance d'un avis, sans réseau et sans clé.

Il ne comprend rien : trois expressions régulières. Il rend du texte brut, comme un vrai
modèle : à votre code de le valider.
"""

import re

_REFERENCE = re.compile(r"N° ?([A-Z0-9][A-Z0-9/-]+)")
_DATE = re.compile(r"(\d{1,2}(?:er)? [a-zéû]+ \d{4})")
_HEURE = re.compile(r"à (\d{1,2}) heures?")


def relever(texte: str) -> dict[str, str | None]:
    """Rend {"reference": ..., "date_limite": ..., "heure": ...}, chaque valeur en texte ou None."""
    def premier(motif: re.Pattern[str]) -> str | None:
        trouve = motif.search(texte)
        return trouve.group(1) if trouve else None

    return {"reference": premier(_REFERENCE), "date_limite": premier(_DATE), "heure": premier(_HEURE)}
