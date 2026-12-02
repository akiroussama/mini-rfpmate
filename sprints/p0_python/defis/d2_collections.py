"""Défi 2 · Ranger une liste d'avis (après le cycle 2). 10 minutes.

Les tests :  uv run pytest sprints/p0_python/defis/verifier_d2.py

Règle commune : ne jamais modifier la liste reçue. L'appelant s'en sert encore.
"""


def par_organisme(avis: list[dict]) -> dict[str, list[str]]:
    """Regroupe les références par organisme : ce qui précède le premier « / ».

    Les références de chaque organisme sont triées. Les organismes aussi.
    [{"reference": "ORHA/AON/2027-05"}, {"reference": "ONFE/AOI/2026-07"}, {"reference": "ONFE/BM/2026/AOI-03"}]
    -> {"ONFE": ["ONFE/AOI/2026-07", "ONFE/BM/2026/AOI-03"], "ORHA": ["ORHA/AON/2027-05"]}
    """
    raise NotImplementedError


def doublons(references: list[str]) -> list[str]:
    """Rend les références présentes plus d'une fois, une seule fois chacune,
    dans l'ordre où le doublon apparaît. Un modèle recopie mal : on ignore la casse
    et les espaces autour, et on rend la forme en majuscules, sans espaces.

    ["aoi-03", "AON-12", " AOI-03 ", "aon-12", "AOI-03"] -> ["AOI-03", "AON-12"]
    """
    raise NotImplementedError


def plus_gros(avis: list[dict], n: int) -> list[str]:
    """Rend les références des n avis au plus gros budget, du plus gros au plus petit.
    Un avis sans clé "budget", ou avec None, est ignoré. À budget égal, l'ordre
    alphabétique des références. n plus grand que la liste : on rend ce qu'il y a.
    """
    raise NotImplementedError
