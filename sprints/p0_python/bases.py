"""Les bases de Python, vues de Java. Deux cycles, deux temps.

Cycle 1 · le formateur code en direct : resume().
Cycle 2 · à vous, 8 minutes : ouverts(), par_type(), puis budget_total() si vous avez le temps.

Les tests :  uv run pytest sprints/p0_python/test_bases.py
"""

# Une liste d'avis, comme un modèle ou une base de données pourrait la rendre.
# Chaque avis est un dictionnaire : l'équivalent d'une Map<String, Object> en Java.
AVIS = [
    {"reference": "ONFE/BM/2026/AOI-03", "type": "AOI", "statut": "ouvert", "budget": 450_000},
    {"reference": "ORHA/AON/2027-05", "type": "AON", "statut": "ouvert"},
    {"reference": "ORHA/AON/2026-11", "type": "AON", "statut": "clos", "budget": 80_000},
    {"reference": "ONFE/AOI/2026-07", "type": "AOI", "statut": "ouvert", "budget": 0},
]


# ---------------------------------------------------------------- cycle 1
def resume(reference: str, jours: int | None) -> str:
    """Rend une phrase sur l'échéance d'un avis.

    resume("AOI-03", 15)   -> "AOI-03 : clôture dans 15 jours"
    resume("AOI-03", 1)    -> "AOI-03 : clôture dans 1 jour"
    resume("AOI-03", 0)    -> "AOI-03 : clôture aujourd'hui"
    resume("AOI-03", None) -> "AOI-03 : date inconnue"
    """
    raise NotImplementedError


# ---------------------------------------------------------------- cycle 2
def ouverts(avis: list[dict]) -> list[str]:
    """Rend les références des avis dont le statut est « ouvert », dans l'ordre."""
    raise NotImplementedError


def par_type(avis: list[dict]) -> dict[str, int]:
    """Compte les avis par type : {"AOI": 2, "AON": 2} pour AVIS."""
    raise NotImplementedError


def budget_total(avis: list[dict]) -> int:
    """Bonus. Additionne les budgets ; un avis sans budget compte pour 0."""
    raise NotImplementedError
