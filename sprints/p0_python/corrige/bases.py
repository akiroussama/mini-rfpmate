"""Corrigé des bases. Une version possible, pas la seule."""

AVIS = [
    {"reference": "ONFE/BM/2026/AOI-03", "type": "AOI", "statut": "ouvert", "budget": 450_000},
    {"reference": "ORHA/AON/2027-05", "type": "AON", "statut": "ouvert"},
    {"reference": "ORHA/AON/2026-11", "type": "AON", "statut": "clos", "budget": 80_000},
    {"reference": "ONFE/AOI/2026-07", "type": "AOI", "statut": "ouvert", "budget": 0},
]


def resume(reference: str, jours: int | None) -> str:
    if jours is None:  # pas « if not jours » : 0 est une vraie réponse
        return f"{reference} : date inconnue"
    if jours == 0:
        return f"{reference} : clôture aujourd'hui"
    s = "s" if jours > 1 else ""
    return f"{reference} : clôture dans {jours} jour{s}"


def ouverts(avis: list[dict]) -> list[str]:
    return [a["reference"] for a in avis if a["statut"] == "ouvert"]


def par_type(avis: list[dict]) -> dict[str, int]:
    compte: dict[str, int] = {}
    for a in avis:
        compte[a["type"]] = compte.get(a["type"], 0) + 1
    return compte


def budget_total(avis: list[dict]) -> int:
    return sum(a.get("budget", 0) for a in avis)
